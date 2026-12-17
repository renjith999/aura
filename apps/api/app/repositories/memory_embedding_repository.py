import random
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from uuid import uuid4

from sqlalchemy import and_, case, or_, select, update
from sqlalchemy.orm import Session

from app.core.config import settings
from app.models.memory import Memory
from app.models.memory_embedding import MemoryEmbedding
from app.models.memory_embedding_attempt import MemoryEmbeddingAttempt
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
        expired_token = record.claim_token if record.status == "processing" else None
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
        if expired_token:
            self._mark_attempt_lease_expired(expired_token, now)
        self.session.add(
            MemoryEmbeddingAttempt(
                memory_id=record.memory_id,
                claim_token=token,
                attempt_number=record.attempt_count,
                provider=record.provider,
                requested_model=record.model,
                dimensions=record.dimensions,
                source_fingerprint=record.source_fingerprint,
                input_version=record.input_version,
                started_at=now,
                recorded_at=now,
            )
        )
        self.session.commit()
        return claim

    def record_provider_result(self, claim, result, cost_estimate=None) -> bool:
        no_response_metadata = and_(
            MemoryEmbeddingAttempt.provider_outcome == "unknown",
            MemoryEmbeddingAttempt.response_received_at.is_(None),
            MemoryEmbeddingAttempt.returned_model.is_(None),
            MemoryEmbeddingAttempt.input_tokens.is_(None),
            MemoryEmbeddingAttempt.total_tokens.is_(None),
            MemoryEmbeddingAttempt.request_id.is_(None),
        )
        eligible_attempt = or_(
            MemoryEmbeddingAttempt.provider_outcome == "started",
            no_response_metadata,
        )
        values = {
            "provider_outcome": "succeeded",
            "returned_model": result.model,
            "dimensions": result.dimensions,
            "input_tokens": result.input_tokens,
            "total_tokens": result.total_tokens,
            "request_id": result.request_id,
            "response_received_at": datetime.now(UTC),
            "recorded_at": datetime.now(UTC),
        }
        if cost_estimate is not None:
            values.update(
                estimated_cost=cost_estimate.amount,
                currency=cost_estimate.currency,
                pricing_version=cost_estimate.pricing_version,
                input_rate_per_million=cost_estimate.input_per_million,
            )
        result_update = self.session.execute(
            update(MemoryEmbeddingAttempt)
            .where(
                MemoryEmbeddingAttempt.claim_token == claim.claim_token,
                eligible_attempt,
            )
            .values(**values)
        )
        self.session.commit()
        return result_update.rowcount == 1

    def record_provider_failure(
        self,
        claim,
        error_code,
        request_id=None,
        outcome="failed",
        provider_succeeded=False,
        returned_model=None,
        dimensions=None,
        input_tokens=None,
        total_tokens=None,
        cost_estimate=None,
    ) -> None:
        no_response_metadata = and_(
            MemoryEmbeddingAttempt.provider_outcome == "unknown",
            MemoryEmbeddingAttempt.response_received_at.is_(None),
            MemoryEmbeddingAttempt.returned_model.is_(None),
            MemoryEmbeddingAttempt.input_tokens.is_(None),
            MemoryEmbeddingAttempt.total_tokens.is_(None),
            MemoryEmbeddingAttempt.request_id.is_(None),
        )
        self.session.execute(
            update(MemoryEmbeddingAttempt)
            .where(
                MemoryEmbeddingAttempt.claim_token == claim.claim_token,
                or_(
                    MemoryEmbeddingAttempt.provider_outcome == "started",
                    no_response_metadata,
                ),
            )
            .values(
                provider_outcome=("succeeded" if provider_succeeded else outcome),
                error_code=error_code[:100],
                request_id=request_id,
                returned_model=returned_model,
                dimensions=(
                    dimensions
                    if dimensions is not None
                    else MemoryEmbeddingAttempt.dimensions
                ),
                input_tokens=input_tokens,
                total_tokens=total_tokens,
                response_received_at=(
                    datetime.now(UTC) if provider_succeeded else None
                ),
                estimated_cost=(cost_estimate.amount if cost_estimate else None),
                currency=(cost_estimate.currency if cost_estimate else None),
                pricing_version=(
                    cost_estimate.pricing_version if cost_estimate else None
                ),
                input_rate_per_million=(
                    cost_estimate.input_per_million if cost_estimate else None
                ),
                recorded_at=datetime.now(UTC),
            )
        )
        self.session.commit()

    def _mark_attempt_lease_expired(self, claim_token: str, now: datetime) -> None:
        self.session.execute(
            update(MemoryEmbeddingAttempt)
            .where(MemoryEmbeddingAttempt.claim_token == claim_token)
            .values(
                provider_outcome=case(
                    (
                        MemoryEmbeddingAttempt.provider_outcome == "started",
                        "unknown",
                    ),
                    else_=MemoryEmbeddingAttempt.provider_outcome,
                ),
                indexing_outcome=case(
                    (
                        MemoryEmbeddingAttempt.indexing_outcome == "pending",
                        "unknown",
                    ),
                    else_=MemoryEmbeddingAttempt.indexing_outcome,
                ),
                recorded_at=now,
            )
        )

    def fail_expired_final_attempts(self, now: datetime | None = None) -> int:
        now = now or datetime.now(UTC)
        records = list(
            self.session.scalars(
                select(MemoryEmbedding)
                .where(
                    MemoryEmbedding.status == "processing",
                    MemoryEmbedding.attempt_count >= MAX_ATTEMPTS,
                    MemoryEmbedding.lease_expires_at <= now,
                )
                .with_for_update(skip_locked=True)
            )
        )
        for record in records:
            self._mark_attempt_lease_expired(record.claim_token, now)
            self.session.execute(
                update(MemoryEmbeddingAttempt)
                .where(
                    MemoryEmbeddingAttempt.claim_token == record.claim_token,
                    or_(
                        MemoryEmbeddingAttempt.provider_outcome == "unknown",
                        MemoryEmbeddingAttempt.indexing_outcome == "unknown",
                    ),
                )
                .values(error_code="worker_lease_expired", recorded_at=now)
            )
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
        record = self.session.scalar(
            select(MemoryEmbedding)
            .where(
                MemoryEmbedding.memory_id == key[0],
                MemoryEmbedding.provider == key[1],
                MemoryEmbedding.model == key[2],
                MemoryEmbedding.dimensions == key[3],
            )
            .with_for_update()
        )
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
            self.session.execute(
                update(MemoryEmbeddingAttempt)
                .where(
                    MemoryEmbeddingAttempt.claim_token == claim.claim_token,
                    MemoryEmbeddingAttempt.indexing_outcome == "pending",
                )
                .values(indexing_outcome="stale", recorded_at=now)
            )
            if (
                record is not None
                and record.claim_token == claim.claim_token
                and current is not None
            ):
                self.enqueue_for_memory(claim.memory_id, now)
                self.session.commit()
            else:
                self.session.commit()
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
        attempt_update = self.session.execute(
            update(MemoryEmbeddingAttempt)
            .where(
                MemoryEmbeddingAttempt.claim_token == claim.claim_token,
                MemoryEmbeddingAttempt.indexing_outcome == "pending",
            )
            .values(indexing_outcome="indexed", recorded_at=now)
        )
        if attempt_update.rowcount != 1:
            self.session.rollback()
            return False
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
        record = self.session.scalar(
            select(MemoryEmbedding)
            .where(
                MemoryEmbedding.memory_id == claim.memory_id,
                MemoryEmbedding.provider == claim.provider,
                MemoryEmbedding.model == claim.model,
                MemoryEmbedding.dimensions == claim.dimensions,
            )
            .with_for_update()
        )
        if (
            record is None
            or record.status != "processing"
            or record.claim_token != claim.claim_token
        ):
            self.session.rollback()
            return False
        self.session.execute(
            update(MemoryEmbeddingAttempt)
            .where(
                MemoryEmbeddingAttempt.claim_token == claim.claim_token,
                MemoryEmbeddingAttempt.indexing_outcome == "pending",
            )
            .values(
                provider_outcome=case(
                    (
                        MemoryEmbeddingAttempt.provider_outcome == "started",
                        "failed",
                    ),
                    else_=MemoryEmbeddingAttempt.provider_outcome,
                ),
                indexing_outcome="failed",
                error_code=error_code[:100],
                recorded_at=now,
            )
        )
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
