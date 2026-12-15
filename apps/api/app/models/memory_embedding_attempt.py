from datetime import UTC, datetime
from decimal import Decimal
from uuid import uuid4

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    Integer,
    Numeric,
    String,
    UniqueConstraint,
    text,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base


def utc_now() -> datetime:
    return datetime.now(UTC)


class MemoryEmbeddingAttempt(Base):
    """Metadata-only audit of one embedding worker claim."""

    __tablename__ = "memory_embedding_attempts"
    __table_args__ = (
        UniqueConstraint("claim_token", name="uq_memory_embedding_attempt_claim_token"),
        CheckConstraint(
            "attempt_number > 0", name="ck_memory_embedding_attempt_number"
        ),
        CheckConstraint(
            "dimensions > 0", name="ck_memory_embedding_attempt_dimensions"
        ),
        CheckConstraint(
            "provider_outcome IN ('started', 'succeeded', 'failed', 'not_sent', "
            "'unknown')",
            name="ck_memory_embedding_attempt_provider_outcome",
        ),
        CheckConstraint(
            "indexing_outcome IN ('pending', 'indexed', 'stale', 'failed', 'unknown')",
            name="ck_memory_embedding_attempt_indexing_outcome",
        ),
        CheckConstraint(
            "input_tokens IS NULL OR input_tokens >= 0",
            name="ck_memory_embedding_attempt_input_tokens",
        ),
        CheckConstraint(
            "total_tokens IS NULL OR total_tokens >= 0",
            name="ck_memory_embedding_attempt_total_tokens",
        ),
        CheckConstraint(
            "estimated_cost IS NULL OR estimated_cost >= 0",
            name="ck_memory_embedding_attempt_estimated_cost",
        ),
        CheckConstraint(
            "actual_billed_cost IS NULL OR actual_billed_cost >= 0",
            name="ck_memory_embedding_attempt_actual_cost",
        ),
    )

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=lambda: str(uuid4())
    )
    memory_id: Mapped[str | None] = mapped_column(
        String(36),
        ForeignKey("memories.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    claim_token: Mapped[str] = mapped_column(String(36), nullable=False)
    attempt_number: Mapped[int] = mapped_column(Integer, nullable=False)
    provider: Mapped[str] = mapped_column(String(40), nullable=False)
    requested_model: Mapped[str] = mapped_column(String(200), nullable=False)
    returned_model: Mapped[str | None] = mapped_column(String(200))
    dimensions: Mapped[int] = mapped_column(Integer, nullable=False)
    source_fingerprint: Mapped[str] = mapped_column(String(64), nullable=False)
    input_version: Mapped[str] = mapped_column(String(40), nullable=False)
    provider_outcome: Mapped[str] = mapped_column(
        String(20), nullable=False, default="started", server_default=text("'started'")
    )
    indexing_outcome: Mapped[str] = mapped_column(
        String(20), nullable=False, default="pending", server_default=text("'pending'")
    )
    input_tokens: Mapped[int | None] = mapped_column(Integer)
    total_tokens: Mapped[int | None] = mapped_column(Integer)
    request_id: Mapped[str | None] = mapped_column(String(200), index=True)
    error_code: Mapped[str | None] = mapped_column(String(100))
    estimated_cost: Mapped[Decimal | None] = mapped_column(Numeric(24, 12))
    actual_billed_cost: Mapped[Decimal | None] = mapped_column(Numeric(24, 12))
    currency: Mapped[str | None] = mapped_column(String(3))
    pricing_version: Mapped[str | None] = mapped_column(String(80))
    input_rate_per_million: Mapped[Decimal | None] = mapped_column(Numeric(24, 12))
    started_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, default=utc_now
    )
    response_received_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True)
    )
    recorded_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, default=utc_now
    )
