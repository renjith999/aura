from collections.abc import Callable

import pytest
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session, sessionmaker

from app.commands import embedding_backfill
from app.commands.embedding_backfill import BackfillOptions, run_backfill
from app.core.config import settings
from app.models.base import Base
from app.models.memory import Memory
from app.models.memory_embedding import MemoryEmbedding
from app.repositories.memory_embedding_repository import MemoryEmbeddingRepository
from app.services.embedding_input import build_embedding_input


@pytest.fixture
def backfill_session_factory(tmp_path, monkeypatch):
    engine = create_engine(f"sqlite:///{tmp_path / 'embedding-backfill.db'}")
    Base.metadata.create_all(engine)
    factory = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)
    monkeypatch.setattr(settings, "embedding_provider", "openai")
    monkeypatch.setattr(settings, "openai_embedding_model", "text-embedding-3-small")
    monkeypatch.setattr(settings, "openai_embedding_dimensions", 3)
    try:
        yield factory
    finally:
        Base.metadata.drop_all(engine)
        engine.dispose()


def _memory(session: Session, suffix: int) -> Memory:
    memory = Memory(
        id=f"00000000-0000-0000-0000-{suffix:012d}",
        title=f"Backfill memory {suffix}",
        content="Persist the original content.",
        user_id="user-1",
    )
    session.add(memory)
    session.commit()
    return memory


def _queue_and_complete(session: Session, memory: Memory) -> MemoryEmbedding:
    repository = MemoryEmbeddingRepository(session)
    assert repository.enqueue_for_memory(memory.id)
    session.commit()
    claim = repository.claim()
    assert claim is not None
    assert repository.complete(
        claim, [0.1, 0.2, 0.3], "openai", "text-embedding-3-small", 3
    )
    record = session.get(
        MemoryEmbedding,
        (memory.id, "openai", "text-embedding-3-small", 3),
    )
    assert record is not None
    return record


def _snapshot(session_factory) -> list[tuple[object, ...]]:
    with session_factory() as session:
        return [
            (
                record.memory_id,
                record.status,
                record.input_version,
                record.source_fingerprint,
                record.indexed_source_fingerprint,
                record.vector,
                record.attempt_count,
                record.last_error,
            )
            for record in session.scalars(
                select(MemoryEmbedding).order_by(MemoryEmbedding.memory_id)
            )
        ]


def test_dry_run_reports_candidates_without_mutations_or_provider_init(
    backfill_session_factory,
    monkeypatch,
):
    with backfill_session_factory() as session:
        current = _memory(session, 1)
        _queue_and_complete(session, current)

        stale_fingerprint = _memory(session, 2)
        repository = MemoryEmbeddingRepository(session)
        assert repository.enqueue_for_memory(stale_fingerprint.id)
        session.commit()
        stale_record = session.get(
            MemoryEmbedding,
            (stale_fingerprint.id, "openai", "text-embedding-3-small", 3),
        )
        assert stale_record is not None
        stale_record.source_fingerprint = "a" * 64
        session.commit()

        stale_version = _memory(session, 3)
        assert repository.enqueue_for_memory(stale_version.id)
        session.commit()
        version_record = session.get(
            MemoryEmbedding,
            (stale_version.id, "openai", "text-embedding-3-small", 3),
        )
        assert version_record is not None
        version_record.input_version = "memory-v0"
        session.commit()

        terminal = _memory(session, 4)
        assert repository.enqueue_for_memory(terminal.id)
        session.commit()
        terminal_record = session.get(
            MemoryEmbedding,
            (terminal.id, "openai", "text-embedding-3-small", 3),
        )
        assert terminal_record is not None
        terminal_record.status = "failed"
        terminal_record.attempt_count = 3
        terminal_record.last_error = "provider_unavailable"
        session.commit()

        _memory(session, 5)  # Missing embedding row.

    before = _snapshot(backfill_session_factory)
    provider_calls = []

    def unexpected_provider(*_args, **_kwargs):
        provider_calls.append(True)
        raise AssertionError("dry-run must not initialize the embedding provider")

    monkeypatch.setattr(
        "app.services.embedding_service.AsyncOpenAI", unexpected_provider
    )
    lines = []
    summary = run_backfill(
        BackfillOptions(dry_run=True, batch_size=2),
        backfill_session_factory,
        lines.append,
    )

    assert summary.total_scanned == 5
    assert summary.candidates == 3
    assert summary.would_enqueue == 3
    assert summary.already_current == 1
    assert summary.terminal_failures == 1
    assert provider_calls == []
    assert _snapshot(backfill_session_factory) == before
    assert any("candidates=3" in line for line in lines if "Backfill summary" in line)

    retry_dry_run = run_backfill(
        BackfillOptions(dry_run=True, batch_size=3, retry_failed=True),
        backfill_session_factory,
        lambda _line: None,
    )
    assert retry_dry_run.terminal_failures == 1
    assert retry_dry_run.candidates == 4
    assert retry_dry_run.would_enqueue == 4
    assert provider_calls == []
    assert _snapshot(backfill_session_factory) == before


def test_backfill_batches_are_idempotent_and_resume_after_cursor(
    backfill_session_factory,
):
    with backfill_session_factory() as session:
        memories = [_memory(session, suffix) for suffix in range(11, 14)]
    ids = [memory.id for memory in memories]
    lines = []

    first = run_backfill(
        BackfillOptions(batch_size=2), backfill_session_factory, lines.append
    )
    assert first.high_water_id == ids[-1]
    assert first.last_processed_id == ids[-1]
    assert first.newly_queued == 3
    assert len([line for line in lines if line.startswith("Batch progress")]) == 2

    resumed = run_backfill(
        BackfillOptions(batch_size=2, after_id=ids[0]),
        backfill_session_factory,
        lambda _line: None,
    )
    assert resumed.total_scanned == 2
    assert resumed.newly_queued == 0
    assert resumed.already_queued == 2
    with backfill_session_factory() as session:
        assert session.query(MemoryEmbedding).count() == 3


def test_backfill_high_water_excludes_memories_added_during_the_run(
    backfill_session_factory,
):
    with backfill_session_factory() as session:
        _memory(session, 21)
        _memory(session, 22)

    inserted = False

    def insert_after_first_batch(line: str) -> None:
        nonlocal inserted
        if not inserted and line.startswith("Batch progress"):
            with backfill_session_factory() as session:
                session.add(
                    Memory(
                        id="ffffffff-ffff-ffff-ffff-ffffffffffff",
                        title="Inserted after high water",
                        content="Created during the scan.",
                        user_id="user-1",
                    )
                )
                session.commit()
            inserted = True

    summary = run_backfill(
        BackfillOptions(batch_size=1),
        backfill_session_factory,
        insert_after_first_batch,
    )

    assert inserted
    assert summary.total_scanned == 2
    assert summary.newly_queued == 2
    with backfill_session_factory() as session:
        late_memory = session.get(Memory, "ffffffff-ffff-ffff-ffff-ffffffffffff")
        assert late_memory is not None
        assert (
            session.get(
                MemoryEmbedding,
                (late_memory.id, "openai", "text-embedding-3-small", 3),
            )
            is None
        )


def test_backfill_reports_terminal_failures_and_retries_only_when_requested(
    backfill_session_factory,
):
    with backfill_session_factory() as session:
        memory = _memory(session, 31)
        record = _queue_and_complete(session, memory)
        memory.title = "Changed desired source"
        session.commit()
        record.source_fingerprint = build_embedding_input(
            memory.title, memory.content, None
        ).source_fingerprint
        record.status = "failed"
        record.attempt_count = 3
        record.last_error = "provider_unavailable"
        record.next_retry_at = None
        session.commit()
        old_indexed_fingerprint = record.indexed_source_fingerprint
        old_vector = record.vector

    default_run = run_backfill(
        BackfillOptions(), backfill_session_factory, lambda _line: None
    )
    assert default_run.terminal_failures == 1
    assert default_run.newly_queued == 0
    with backfill_session_factory() as session:
        record = session.get(
            MemoryEmbedding,
            (memory.id, "openai", "text-embedding-3-small", 3),
        )
        assert record is not None and record.status == "failed"

    retry_run = run_backfill(
        BackfillOptions(retry_failed=True),
        backfill_session_factory,
        lambda _line: None,
    )
    assert retry_run.terminal_failures == 1
    assert retry_run.newly_queued == 1
    assert retry_run.retried_failures == 1
    with backfill_session_factory() as session:
        record = session.get(
            MemoryEmbedding,
            (memory.id, "openai", "text-embedding-3-small", 3),
        )
        assert record is not None
        assert record.status == "pending"
        assert record.attempt_count == 0
        assert record.last_error is None
        assert record.vector == old_vector
        assert record.indexed_source_fingerprint == old_indexed_fingerprint


def test_backfill_queues_new_strategy_without_replacing_previous_vector(
    backfill_session_factory, monkeypatch
):
    with backfill_session_factory() as session:
        memory = _memory(session, 41)
        previous = _queue_and_complete(session, memory)
        previous_vector = previous.vector
        previous_model = previous.model

    monkeypatch.setattr(settings, "openai_embedding_model", "text-embedding-3-large")
    summary = run_backfill(
        BackfillOptions(), backfill_session_factory, lambda _line: None
    )

    assert summary.newly_queued == 1
    with backfill_session_factory() as session:
        rows = list(session.scalars(select(MemoryEmbedding)))
        assert len(rows) == 2
        old = next(row for row in rows if row.model == previous_model)
        new = next(row for row in rows if row.model == "text-embedding-3-large")
        assert old.status == "completed"
        assert old.vector == previous_vector
        assert new.status == "pending"
        assert new.vector is None


@pytest.mark.parametrize("stale_kind", ["fingerprint", "input_version"])
def test_backfill_requeues_stale_source_while_retaining_previous_vector(
    backfill_session_factory, stale_kind
):
    with backfill_session_factory() as session:
        memory = _memory(session, 45 if stale_kind == "fingerprint" else 46)
        record = _queue_and_complete(session, memory)
        old_vector = record.vector
        old_indexed_fingerprint = record.indexed_source_fingerprint
        if stale_kind == "fingerprint":
            memory.title = "Changed after indexing"
        else:
            record.status = "pending"
            record.input_version = "memory-v0"
        session.commit()

    summary = run_backfill(
        BackfillOptions(), backfill_session_factory, lambda _line: None
    )

    assert summary.newly_queued == 1
    with backfill_session_factory() as session:
        memory = session.get(Memory, memory.id)
        record = session.get(
            MemoryEmbedding,
            (memory.id, "openai", "text-embedding-3-small", 3),
        )
        assert memory is not None and record is not None
        assert record.status == "pending"
        assert record.input_version == "memory-v1"
        assert record.vector == old_vector
        assert record.indexed_source_fingerprint == old_indexed_fingerprint
        assert (
            record.source_fingerprint
            == build_embedding_input(
                memory.title, memory.content, None
            ).source_fingerprint
        )


def test_backfill_continues_after_per_memory_error_and_reports_resume_cursor(
    backfill_session_factory, monkeypatch
):
    with backfill_session_factory() as session:
        memories = [_memory(session, suffix) for suffix in range(51, 55)]
    ids = [memory.id for memory in memories]
    original_enqueue: Callable = MemoryEmbeddingRepository.enqueue_for_memory

    def fail_one_memory(self, memory_id, now=None):
        if memory_id == ids[2]:
            raise RuntimeError("simulated memory failure")
        return original_enqueue(self, memory_id, now)

    monkeypatch.setattr(
        MemoryEmbeddingRepository, "enqueue_for_memory", fail_one_memory
    )
    lines = []
    first = run_backfill(
        BackfillOptions(batch_size=2), backfill_session_factory, lines.append
    )

    assert first.total_scanned == 4
    assert first.newly_queued == 3
    assert len(first.errors) == 1
    assert ids[2] in first.errors[0]
    assert first.last_processed_id == ids[3]
    assert first.resume_after_id == ids[1]
    assert any(line.startswith("ERROR ") for line in lines)

    monkeypatch.setattr(
        MemoryEmbeddingRepository,
        "enqueue_for_memory",
        original_enqueue,
    )
    resumed = run_backfill(
        BackfillOptions(batch_size=2, after_id=first.resume_after_id),
        backfill_session_factory,
        lambda _line: None,
    )
    assert resumed.newly_queued == 1
    assert resumed.already_queued == 1
    with backfill_session_factory() as session:
        assert session.query(MemoryEmbedding).count() == 4


@pytest.mark.parametrize("value", ["0", "1001", "not-a-number"])
def test_backfill_rejects_invalid_batch_size(value):
    with pytest.raises(SystemExit):
        embedding_backfill._parser().parse_args(["--batch-size", value])


def test_backfill_rejects_invalid_resume_uuid():
    with pytest.raises(SystemExit):
        embedding_backfill._parser().parse_args(["--after-id", "not-a-uuid"])
