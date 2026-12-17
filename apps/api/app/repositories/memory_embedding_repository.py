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
    claim_token: str
    attempt_count: int
    source_fingerprint: str
    source_canonical: str
    input_text: str
    provider: str
    model: str
    requested_dimensions: int | None


@dataclass(frozen=True)
class EmbeddingSource:
    source: CanonicalEmbeddingInput
    metadata: dict[str, object]
    provider: str
    model: str
    dimensions: int | None


def _embedding_identity() -> tuple[str, str, int | None]:
    if settings.embedding_provider == "openai":
        return (
            "openai",
            settings.openai_embedding_model,
            settings.openai_embedding_dimensions,
        )
    return "sentence-transformers", settings.sentence_transformers_model, None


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

    enrichment_category = enrichment.category if enrichment is not None else None
    enrichment_type = enrichment.memory_type if enrichment is not None else None
    enrichment_tags = enrichment.tags if enrichment is not None else []
    enrichment_entities = enrichment.entities if enrichment is not None else []
    enrichment_importance = enrichment.importance if enrichment is not None else None
    metadata: dict[str, object] = {
        "user_id": memory.user_id,
        "memory_category": memory.category,
        "is_favorite": memory.is_favorite,
        "category": effective("category", enrichment_category),
        "memory_type": effective("memory_type", enrichment_type),
        "tags": effective("tags", enrichment_tags),
        "entities": effective("entities", enrichment_entities),
        "importance": effective("importance", enrichment_importance),
    }
    return EmbeddingSource(source, metadata, *_embedding_identity())


class MemoryEmbeddingRepository:
    """Persists embedding input, job state, metadata and latest successful vector."""

    def __init__(self, session: Session) -> None:
        self.session = session

    def synchronize_all(self, now: datetime | None = None) -> int:
        """Backfill memories and refresh inputs after provider/version changes."""
        now = now or datetime.now(UTC)
        memory_ids = list(self.session.scalars(select(Memory.id).order_by(Memory.id)))
        changed = sum(
            self.enqueue_for_memory(memory_id, now) for memory_id in memory_ids
        )
        self.session.commit()
        return changed

    def enqueue_for_memory(self, memory_id: str, now: datetime | None = None) -> bool:
        now = now or datetime.now(UTC)
        current = _load_source(self.session, memory_id)
        if current is None:
            return False
        record = self.session.scalar(
            select(MemoryEmbedding)
            .where(MemoryEmbedding.memory_id == memory_id)
            .with_for_update()
        )
        metadata_changed = (
            record is not None and record.metadata_json != current.metadata
        )
        if record is None:
            record = MemoryEmbedding(
                memory_id=memory_id,
                status="pending",
                input_version=EMBEDDING_INPUT_VERSION,
                source_fingerprint=current.source.source_fingerprint,
                source_canonical=current.source.canonical_source,
                input_text=current.source.text,
                provider=current.provider,
                model=current.model,
                requested_dimensions=current.dimensions,
                metadata_json=current.metadata,
                created_at=now,
                updated_at=now,
            )
            self.session.add(record)
            return True

        identity_changed = (
            record.provider != current.provider
            or record.model != current.model
            or (
                current.dimensions is not None
                and record.requested_dimensions != current.dimensions
            )
        )
        source_changed = (
            record.input_version != EMBEDDING_INPUT_VERSION
            or record.source_fingerprint != current.source.source_fingerprint
        )
        record.metadata_json = current.metadata
        record.updated_at = now
        if not identity_changed and not source_changed:
            return metadata_changed

        record.status = "pending"
        record.input_version = EMBEDDING_INPUT_VERSION
        record.source_fingerprint = current.source.source_fingerprint
        record.source_canonical = current.source.canonical_source
        record.input_text = current.source.text
        record.provider = current.provider
        record.model = current.model
        record.requested_dimensions = current.dimensions
        record.attempt_count = 0
        record.last_error = None
        record.next_retry_at = None
        record.lease_expires_at = None
        record.claim_token = None
        return True

    def claim(self, now: datetime | None = None) -> EmbeddingClaim | None:
        now = now or datetime.now(UTC)
        eligible = or_(
            and_(
                MemoryEmbedding.status == "pending",
                MemoryEmbedding.attempt_count < MAX_ATTEMPTS,
            ),
            and_(
                MemoryEmbedding.status == "failed",
                MemoryEmbedding.next_retry_at.is_not(None),
                MemoryEmbedding.next_retry_at <= now,
                MemoryEmbedding.attempt_count < MAX_ATTEMPTS,
            ),
            and_(
                MemoryEmbedding.status == "processing",
                MemoryEmbedding.lease_expires_at.is_not(None),
                MemoryEmbedding.lease_expires_at <= now,
                MemoryEmbedding.attempt_count < MAX_ATTEMPTS,
            ),
        )
        record = self.session.scalar(
            select(MemoryEmbedding)
            .where(eligible)
            .order_by(MemoryEmbedding.created_at, MemoryEmbedding.memory_id)
            .limit(1)
            .with_for_update(skip_locked=True)
        )
        if record is None:
            self.session.rollback()
            return None
        claim_token = str(uuid4())
        record.status = "processing"
        record.attempt_count += 1
        record.claim_token = claim_token
        record.lease_expires_at = now + timedelta(seconds=LEASE_SECONDS)
        record.next_retry_at = None
        record.last_error = None
        record.updated_at = now
        claim = EmbeddingClaim(
            memory_id=record.memory_id,
            claim_token=claim_token,
            attempt_count=record.attempt_count,
            source_fingerprint=record.source_fingerprint,
            source_canonical=record.source_canonical,
            input_text=record.input_text,
            provider=record.provider,
            model=record.model,
            requested_dimensions=record.requested_dimensions,
        )
        self.session.commit()
        return claim

    def fail_expired_final_attempts(self, now: datetime | None = None) -> int:
        now = now or datetime.now(UTC)
        expired = list(
            self.session.scalars(
                select(MemoryEmbedding).where(
                    MemoryEmbedding.status == "processing",
                    MemoryEmbedding.attempt_count >= MAX_ATTEMPTS,
                    MemoryEmbedding.lease_expires_at <= now,
                )
            )
        )
        for record in expired:
            record.status = "failed"
            record.last_error = "worker_lease_expired"
            record.next_retry_at = None
            record.lease_expires_at = None
            record.claim_token = None
            record.updated_at = now
        if expired:
            self.session.commit()
        else:
            self.session.rollback()
        return len(expired)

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
        record = self.session.get(MemoryEmbedding, claim.memory_id)
        current = _load_source(self.session, claim.memory_id)
        if (
            record is None
            or current is None
            or record.status != "processing"
            or record.claim_token != claim.claim_token
            or record.source_fingerprint != claim.source_fingerprint
            or current.source.source_fingerprint != claim.source_fingerprint
            or record.provider != claim.provider
            or record.model != claim.model
            or current.provider != claim.provider
            or current.model != claim.model
            or current.dimensions not in (None, dimensions)
            or (claim.requested_dimensions not in (None, dimensions))
        ):
            if (
                record is not None
                and current is not None
                and record.status == "processing"
                and record.claim_token == claim.claim_token
            ):
                self.enqueue_for_memory(claim.memory_id, now)
                self.session.commit()
                return False
            self.session.rollback()
            return False
        record.vector = vector
        record.dimensions = dimensions
        record.indexed_source_fingerprint = claim.source_fingerprint
        record.indexed_input_version = EMBEDDING_INPUT_VERSION
        record.indexed_provider = provider
        record.indexed_model = model
        record.metadata_json = current.metadata
        record.status = "completed"
        record.claim_token = None
        record.lease_expires_at = None
        record.next_retry_at = None
        record.last_error = None
        record.updated_at = now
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
        record = self.session.get(MemoryEmbedding, claim.memory_id)
        if (
            record is None
            or record.status != "processing"
            or record.claim_token != claim.claim_token
        ):
            self.session.rollback()
            return False
        retry_delay = None
        if retryable and claim.attempt_count < MAX_ATTEMPTS:
            retry_delay = RETRY_DELAYS_SECONDS[claim.attempt_count - 1]
            retry_delay *= random.uniform(0.8, 1.2)
        record.status = "failed"
        record.last_error = error_code[:100]
        record.next_retry_at = (
            now + timedelta(seconds=retry_delay) if retry_delay is not None else None
        )
        record.claim_token = None
        record.lease_expires_at = None
        record.updated_at = now
        self.session.commit()
        return True
