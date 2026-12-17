"""Enqueue stale or missing memory embeddings in bounded database batches."""

import argparse
import sys
from collections.abc import Callable
from dataclasses import dataclass, field
from uuid import UUID

from sqlalchemy import func, select, text
from sqlalchemy.orm import Session, sessionmaker

from app.core.config import settings
from app.core.database import SessionLocal
from app.models.memory import Memory
from app.repositories.memory_embedding_repository import MemoryEmbeddingRepository

DEFAULT_BATCH_SIZE = 100
MAX_BATCH_SIZE = 1000


@dataclass(frozen=True)
class BackfillOptions:
    dry_run: bool = False
    batch_size: int = DEFAULT_BATCH_SIZE
    after_id: str | None = None
    retry_failed: bool = False


@dataclass
class BackfillSummary:
    high_water_id: str | None = None
    total_scanned: int = 0
    candidates: int = 0
    would_enqueue: int = 0
    newly_queued: int = 0
    already_current: int = 0
    already_queued: int = 0
    metadata_refreshed: int = 0
    terminal_failures: int = 0
    retried_failures: int = 0
    errors: list[str] = field(default_factory=list)
    last_processed_id: str | None = None
    resume_after_id: str | None = None


def _parse_batch_size(value: str) -> int:
    try:
        batch_size = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError("batch size must be an integer") from None
    if not 1 <= batch_size <= MAX_BATCH_SIZE:
        raise argparse.ArgumentTypeError(
            f"batch size must be between 1 and {MAX_BATCH_SIZE}"
        )
    return batch_size


def _parse_memory_id(value: str) -> str:
    try:
        return str(UUID(value))
    except ValueError:
        raise argparse.ArgumentTypeError(
            "after-id must be a valid memory UUID"
        ) from None


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Enqueue missing or outdated memory embeddings."
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Count candidates without changing the database or calling a provider.",
    )
    parser.add_argument(
        "--batch-size",
        type=_parse_batch_size,
        default=DEFAULT_BATCH_SIZE,
        help=(
            f"Memories per transaction (1-{MAX_BATCH_SIZE}; "
            f"default {DEFAULT_BATCH_SIZE})."
        ),
    )
    parser.add_argument(
        "--after-id",
        type=_parse_memory_id,
        help="Resume after this memory UUID (exclusive).",
    )
    parser.add_argument(
        "--retry-failed",
        action="store_true",
        help="Explicitly requeue terminal failures for the configured strategy.",
    )
    return parser


def _set_read_only_if_supported(session: Session) -> None:
    if session.get_bind().dialect.name == "postgresql":
        session.execute(text("SET TRANSACTION READ ONLY"))


def _record_error(
    summary: BackfillSummary,
    memory_id: str,
    error: Exception,
    output: Callable[[str], None],
) -> None:
    message = f"memory_id={memory_id} error={type(error).__name__}: {error}"
    summary.errors.append(message)
    output(f"ERROR {message}")


def _process_memory(
    repository: MemoryEmbeddingRepository,
    memory_id: str,
    options: BackfillOptions,
    summary: BackfillSummary,
) -> None:
    state = repository.backfill_state(memory_id)
    if state is None:
        raise RuntimeError("memory no longer exists")

    if state.terminal_failure:
        summary.terminal_failures += 1

    if not state.source_matches:
        summary.candidates += 1
        if options.dry_run:
            summary.would_enqueue += 1
            return
        if repository.enqueue_for_memory(memory_id):
            summary.newly_queued += 1
        else:
            summary.already_queued += 1
        return

    if state.terminal_failure:
        if options.retry_failed:
            summary.candidates += 1
            if options.dry_run:
                summary.would_enqueue += 1
            elif repository.retry_terminal_failure(memory_id):
                summary.newly_queued += 1
                summary.retried_failures += 1
            else:
                summary.already_queued += 1
        return

    if state.vector_is_current:
        if state.metadata_is_current:
            summary.already_current += 1
            return
        if options.dry_run:
            summary.metadata_refreshed += 1
        elif repository.enqueue_for_memory(memory_id):
            summary.metadata_refreshed += 1
        else:
            summary.already_current += 1
        return

    summary.candidates += 1
    if options.dry_run:
        summary.would_enqueue += 1
    elif state.status in {"pending", "processing", "failed"}:
        # A matching pending, leased, or scheduled retry already has durable work.
        summary.already_queued += 1
    elif repository.enqueue_for_memory(memory_id):
        summary.newly_queued += 1
    else:
        summary.already_queued += 1


def run_backfill(
    options: BackfillOptions,
    session_factory: sessionmaker[Session] | None = None,
    output: Callable[[str], None] = print,
) -> BackfillSummary:
    """Run an enqueue-only scan, committing each page independently."""
    if not 1 <= options.batch_size <= MAX_BATCH_SIZE:
        raise ValueError(f"batch_size must be between 1 and {MAX_BATCH_SIZE}")
    session_factory = session_factory or SessionLocal
    summary = BackfillSummary()
    cursor = options.after_id

    with session_factory() as session:
        if options.dry_run:
            _set_read_only_if_supported(session)
        summary.high_water_id = session.scalar(select(func.max(Memory.id)))
        session.rollback()

    model = (
        settings.openai_embedding_model
        if settings.embedding_provider == "openai"
        else settings.sentence_transformers_model
    )
    dimensions = (
        settings.openai_embedding_dimensions
        if settings.embedding_provider == "openai"
        else settings.sentence_transformers_dimensions
    )
    output(f"Target strategy: {settings.embedding_provider}/{model}/{dimensions}")
    output(f"High-water ID: {summary.high_water_id or 'none'}")

    if summary.high_water_id is None or (
        cursor is not None and cursor >= summary.high_water_id
    ):
        summary.resume_after_id = cursor
        _print_summary(summary, options, output)
        return summary

    while True:
        batch_start_cursor = cursor
        with session_factory() as session:
            if options.dry_run:
                _set_read_only_if_supported(session)
            statement = select(Memory.id).where(Memory.id <= summary.high_water_id)
            if cursor is not None:
                statement = statement.where(Memory.id > cursor)
            memory_ids = list(
                session.scalars(statement.order_by(Memory.id).limit(options.batch_size))
            )
            if not memory_ids:
                session.rollback()
                break

            batch_error_count = len(summary.errors)
            repository = MemoryEmbeddingRepository(session)
            for memory_id in memory_ids:
                summary.total_scanned += 1
                try:
                    if options.dry_run:
                        _process_memory(repository, memory_id, options, summary)
                    else:
                        with session.begin_nested():
                            _process_memory(repository, memory_id, options, summary)
                except Exception as exc:
                    _record_error(summary, memory_id, exc, output)

            if options.dry_run:
                session.rollback()
            else:
                session.commit()

        cursor = memory_ids[-1]
        summary.last_processed_id = cursor
        if len(summary.errors) > batch_error_count:
            # Resume the whole batch so errored records are retried; earlier
            # successes are safe to revisit because enqueueing is idempotent.
            if batch_error_count == 0:
                summary.resume_after_id = batch_start_cursor
        elif not summary.errors:
            summary.resume_after_id = cursor

        output(
            "Batch progress: "
            f"scanned={summary.total_scanned} candidates={summary.candidates} "
            f"newly_queued={summary.newly_queued} "
            f"would_enqueue={summary.would_enqueue} "
            f"already_current={summary.already_current} "
            f"already_queued={summary.already_queued} "
            f"terminal_failures={summary.terminal_failures} "
            f"errors={len(summary.errors)} last_processed_id={cursor} "
            f"resume_after_id={summary.resume_after_id or 'none'}"
        )

    _print_summary(summary, options, output)
    return summary


def _print_summary(
    summary: BackfillSummary,
    options: BackfillOptions,
    output: Callable[[str], None],
) -> None:
    output(
        "Backfill summary: "
        f"scanned={summary.total_scanned} candidates={summary.candidates} "
        f"newly_queued={summary.newly_queued} "
        f"would_enqueue={summary.would_enqueue} "
        f"already_current={summary.already_current} "
        f"already_queued={summary.already_queued} "
        f"metadata_refreshed={summary.metadata_refreshed} "
        f"terminal_failures={summary.terminal_failures} "
        f"retried_failures={summary.retried_failures} "
        f"errors={len(summary.errors)} "
        f"last_processed_id={summary.last_processed_id or 'none'} "
        f"resume_after_id={summary.resume_after_id or 'none'} "
        f"dry_run={str(options.dry_run).lower()}"
    )


def main(argv: list[str] | None = None) -> int:
    options = _parser().parse_args(argv)
    try:
        summary = run_backfill(options)
    except Exception as exc:
        print(f"Backfill failed: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1
    return 1 if summary.errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
