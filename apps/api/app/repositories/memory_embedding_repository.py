import random
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from uuid import uuid4

from sqlalchemy import and_, or_, select
from sqlalchemy.orm import Session

from app.core.config import settings
from app.models.memory import Memory
from app.models.memory_embedding import MemoryEmbedding
from app.models.memory_enrichment import MemoryEnrichment
from app.models.memory_enrichment_override import MemoryEnrichmentOverride
from app.services.embedding_input import (
    EMBEDDING_INPUT_VERSION,
    CanonicalEmbeddingInput,
    build_embedding_input,
)

MAX_ATTEMPTS = 3
LEASE_SECONDS = 90
RETRY_DELAYS_SECONDS = (5, 30)


@dataclass(frozen=True)
class EmbeddingClaim:
    memory_id: str
    provider: str
    model: str
    dimensions: int
    claim_token: str
    attempt_count: int
    input_version: str
    source_fingerprint: str
    input_text: str


@dataclass(frozen=True)
class EmbeddingSource:
    source: CanonicalEmbeddingInput
    metadata: dict[str, object]
    provider: str
    model: str
    dimensions: int


@dataclass(frozen=True)
class EmbeddingBackfillState:
    source_matches: bool
    vector_is_current: bool
    metadata_is_current: bool
    status: str | None
    terminal_failure: bool


def _embedding_identity() -> tuple[str, str, int]:
    if settings.embedding_provider == "openai":
        return (
            "openai",
            settings.openai_embedding_model,
            settings.openai_embedding_dimensions,
        )
    return (
        "sentence-transformers",
        settings.sentence_transformers_model,
        settings.sentence_transformers_dimensions,
    )


def _load_source(session: Session, memory_id: str) -> EmbeddingSource | None:
    memory = session.get(Memory, memory_id)
    if memory is None:
        return None
    enrichment = session.get(MemoryEnrichment, memory_id)
    override_record = session.get(MemoryEnrichmentOverride, memory_id)
    overrides = override_record.overrides if override_record is not None else {}
    effective_summary = (
        overrides.get("summary")
        if "summary" in overrides
        else enrichment.summary
        if enrichment is not None and enrichment.status == "completed"
        else None
    )
    source = build_embedding_input(memory.title, memory.content, effective_summary)

    def effective(field: str, base: object = None) -> object:
        return overrides.get(field, base)

    metadata: dict[str, object] = {
        "user_id": memory.user_id,
        "memory_category": memory.category,
        "is_favorite": memory.is_favorite,
        "category": effective("category", enrichment.category if enrichment else None),
        "memory_type": effective(
            "memory_type", enrichment.memory_type if enrichment else None
        ),
        "tags": effective("tags", enrichment.tags if enrichment else []),
        "entities": effective("entities", enrichment.entities if enrichment else []),
        "importance": effective(
            "importance", enrichment.importance if enrichment else None
        ),
    }
    provider, model, dimensions = _embedding_identity()
    return EmbeddingSource(source, metadata, provider, model, dimensions)


class MemoryEmbeddingRepository:
    """Persists embedding jobs while rebuilding canonical input from live records."""

    def __init__(self, session: Session) -> None:
        self.session = session

    def _record(
        self, memory_id: str, current: EmbeddingSource
    ) -> MemoryEmbedding | None:
        return self.session.get(
            MemoryEmbedding,
            (memory_id, current.provider, current.model, current.dimensions),
        )

    def backfill_state(self, memory_id: str) -> EmbeddingBackfillState | None:
        """Inspect the configured embedding strategy without mutating state."""
        current = _load_source(self.session, memory_id)
        if current is None:
            return None
        record = self._record(memory_id, current)
        if record is None:
            return EmbeddingBackfillState(
                source_matches=False,
                vector_is_current=False,
                metadata_is_current=False,
                status=None,
                terminal_failure=False,
            )

        source_matches = (
            record.input_version == EMBEDDING_INPUT_VERSION
            and record.source_fingerprint == current.source.source_fingerprint
        )
        vector_is_current = (
            record.vector is not None
            and source_matches
            and record.indexed_source_fingerprint == current.source.source_fingerprint
            and record.indexed_input_version == EMBEDDING_INPUT_VERSION
            and record.indexed_provider == current.provider
            and record.indexed_model == current.model
        )
        metadata_is_current = record.desired_metadata_json == current.metadata and (
            not vector_is_current or record.indexed_metadata_json == current.metadata
        )
        return EmbeddingBackfillState(
            source_matches=source_matches,
            vector_is_current=vector_is_current,
            metadata_is_current=metadata_is_current,
            status=record.status,
            terminal_failure=(
                record.status == "failed" and record.next_retry_at is None
            ),
        )

    def retry_terminal_failure(
        self,
        memory_id: str,
        now: datetime | None = None,
    ) -> bool:
        """Explicitly requeue a terminal failure for the configured strategy."""
        now = now or datetime.now(UTC)
        current = _load_source(self.session, memory_id)
        if current is None:
            return False
        record = self.session.scalar(
            select(MemoryEmbedding)
            .where(
                MemoryEmbedding.memory_id == memory_id,
                MemoryEmbedding.provider == current.provider,
                MemoryEmbedding.model == current.model,
                MemoryEmbedding.dimensions == current.dimensions,
            )
            .with_for_update()
        )
        if (
            record is None
            or record.status != "failed"
            or record.next_retry_at is not None
        ):
            return False

        self.enqueue_for_memory(memory_id, now)
        if record.status == "failed":
            record.status = "pending"
            record.attempt_count = 0
            record.last_error = None
            record.next_retry_at = None
            record.lease_expires_at = None
            record.claim_token = None
            record.updated_at = now
        return record.status == "pending"

    def synchronize_all(self, now: datetime | None = None) -> int:
        now = now or datetime.now(UTC)
        count = sum(
            self.enqueue_for_memory(memory_id, now)
            for memory_id in self.session.scalars(select(Memory.id).order_by(Memory.id))
        )
        self.session.commit()
        return count

    def enqueue_for_memory(self, memory_id: str, now: datetime | None = None) -> bool:
        now = now or datetime.now(UTC)
        current = _load_source(self.session, memory_id)
        if current is None:
            return False
        record = self._record(memory_id, current)
        if record is None:
            self.session.add(
                MemoryEmbedding(
                    memory_id=memory_id,
                    provider=current.provider,
                    model=current.model,
                    dimensions=current.dimensions,
                    status="pending",
                    input_version=EMBEDDING_INPUT_VERSION,
                    source_fingerprint=current.source.source_fingerprint,
                    desired_metadata_json=current.metadata,
                    created_at=now,
                    updated_at=now,
                )
            )
            return True
        source_changed = (
            record.input_version != EMBEDDING_INPUT_VERSION
            or record.source_fingerprint != current.source.source_fingerprint
        )
        metadata_changed = record.desired_metadata_json != current.metadata
        if not source_changed and not metadata_changed:
            return False
        was_current = (
            record.indexed_source_fingerprint == record.source_fingerprint
            and record.indexed_input_version == record.input_version
        )
        record.desired_metadata_json = current.metadata
        if source_changed:
            record.input_version = EMBEDDING_INPUT_VERSION
            record.source_fingerprint = current.source.source_fingerprint
            record.status = "pending"
            record.attempt_count = 0
            record.last_error = None
            record.next_retry_at = None
            record.lease_expires_at = None
            record.claim_token = None
        elif was_current:
            record.indexed_metadata_json = current.metadata
        record.updated_at = now
        return source_changed or metadata_changed

    def claim(self, now: datetime | None = None) -> EmbeddingClaim | None:
        now = now or datetime.now(UTC)
        provider, model, dimensions = _embedding_identity()
        eligible = or_(
            and_(
                MemoryEmbedding.status == "pending",
                MemoryEmbedding.attempt_count < MAX_ATTEMPTS,
            ),
            and_(
                MemoryEmbedding.status == "failed",
                MemoryEmbedding.next_retry_at <= now,
                MemoryEmbedding.attempt_count < MAX_ATTEMPTS,
            ),
            and_(
                MemoryEmbedding.status == "processing",
                MemoryEmbedding.lease_expires_at <= now,
                MemoryEmbedding.attempt_count < MAX_ATTEMPTS,
            ),
        )
        record = self.session.scalar(
            select(MemoryEmbedding)
            .where(
                eligible,
                MemoryEmbedding.provider == provider,
                MemoryEmbedding.model == model,
                MemoryEmbedding.dimensions == dimensions,
            )
            .order_by(MemoryEmbedding.created_at, MemoryEmbedding.memory_id)
            .limit(1)
            .with_for_update(skip_locked=True)
        )
        if record is None:
            self.session.rollback()
            return None
        current = _load_source(self.session, record.memory_id)
        if (
            current is None
            or record.input_version != EMBEDDING_INPUT_VERSION
            or current.source.source_fingerprint != record.source_fingerprint
        ):
            self.enqueue_for_memory(record.memory_id, now)
            self.session.commit()
            return None
        token = str(uuid4())
        record.status = "processing"
        record.attempt_count += 1
        record.claim_token = token
        record.lease_expires_at = now + timedelta(seconds=LEASE_SECONDS)
        record.next_retry_at = None
        record.last_error = None
        record.updated_at = now
        claim = EmbeddingClaim(
            memory_id=record.memory_id,
            provider=record.provider,
            model=record.model,
            dimensions=record.dimensions,
            claim_token=token,
            attempt_count=record.attempt_count,
            input_version=record.input_version,
            source_fingerprint=record.source_fingerprint,
            input_text=current.source.text,
        )
        self.session.commit()
        return claim

    def fail_expired_final_attempts(self, now: datetime | None = None) -> int:
        now = now or datetime.now(UTC)
        records = list(
            self.session.scalars(
                select(MemoryEmbedding).where(
                    MemoryEmbedding.status == "processing",
                    MemoryEmbedding.attempt_count >= MAX_ATTEMPTS,
                    MemoryEmbedding.lease_expires_at <= now,
                )
            )
        )
        for record in records:
            record.status = "failed"
            record.last_error = "worker_lease_expired"
            record.next_retry_at = record.lease_expires_at = record.claim_token = None
            record.updated_at = now
        self.session.commit() if records else self.session.rollback()
        return len(records)

    def complete(
        self,
        claim: EmbeddingClaim,
        vector: list[float],
        provider: str,
        model: str,
        dimensions: int,
        now: datetime | None = None,
    ) -> bool:
        now = now or datetime.now(UTC)
        key = (claim.memory_id, claim.provider, claim.model, claim.dimensions)
        record = self.session.get(MemoryEmbedding, key)
        current = _load_source(self.session, claim.memory_id)
        if (
            record is None
            or current is None
            or record.status != "processing"
            or record.claim_token != claim.claim_token
            or record.input_version != claim.input_version
            or record.source_fingerprint != claim.source_fingerprint
            or current.source.source_fingerprint != claim.source_fingerprint
            or (provider, model, dimensions)
            != (claim.provider, claim.model, claim.dimensions)
        ):
            if (
                record is not None
                and record.claim_token == claim.claim_token
                and current is not None
            ):
                self.enqueue_for_memory(claim.memory_id, now)
                self.session.commit()
            else:
                self.session.rollback()
            return False
        record.vector = vector
        record.indexed_source_fingerprint = claim.source_fingerprint
        record.indexed_input_version = claim.input_version
        record.indexed_provider = provider
        record.indexed_model = model
        record.indexed_metadata_json = current.metadata
        record.status = "completed"
        record.indexed_at = record.updated_at = now
        record.claim_token = record.lease_expires_at = record.next_retry_at = None
        record.last_error = None
        self.session.commit()
        return True

    def fail(
        self,
        claim: EmbeddingClaim,
        error_code: str,
        retryable: bool,
        now: datetime | None = None,
    ) -> bool:
        now = now or datetime.now(UTC)
        record = self.session.get(
            MemoryEmbedding,
            (claim.memory_id, claim.provider, claim.model, claim.dimensions),
        )
        if (
            record is None
            or record.status != "processing"
            or record.claim_token != claim.claim_token
        ):
            self.session.rollback()
            return False
        delay = None
        if retryable and claim.attempt_count < MAX_ATTEMPTS:
            delay = RETRY_DELAYS_SECONDS[claim.attempt_count - 1] * random.uniform(
                0.8, 1.2
            )
        record.status = "failed"
        record.last_error = error_code[:100]
        record.next_retry_at = now + timedelta(seconds=delay) if delay else None
        record.claim_token = record.lease_expires_at = None
        record.updated_at = now
        self.session.commit()
        return True
