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
    text,
)
from sqlalchemy.orm import Mapped, mapped_column, reconstructor

from app.models.base import Base


class QueryEmbeddingAttempt(Base):
    __tablename__ = "query_embedding_attempts"
    __table_args__ = (
        CheckConstraint(
            "provider_outcome IN ('started', 'succeeded', 'failed', 'not_sent', 'unknown')",
            name="ck_query_embedding_attempt_provider_outcome",
        ),
        CheckConstraint(
            "input_tokens IS NULL OR input_tokens >= 0",
            name="ck_query_embedding_attempt_input_tokens",
        ),
        CheckConstraint(
            "total_tokens IS NULL OR total_tokens >= 0",
            name="ck_query_embedding_attempt_total_tokens",
        ),
        CheckConstraint(
            "estimated_cost IS NULL OR estimated_cost >= 0",
            name="ck_query_embedding_attempt_estimated_cost",
        ),
        CheckConstraint(
            "actual_billed_cost IS NULL OR actual_billed_cost >= 0",
            name="ck_query_embedding_attempt_actual_cost",
        ),
    )

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=lambda: str(uuid4())
    )
    user_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    provider: Mapped[str] = mapped_column(String(40), nullable=False)
    requested_model: Mapped[str] = mapped_column(String(200), nullable=False)
    returned_model: Mapped[str | None] = mapped_column(String(200))
    request_id: Mapped[str | None] = mapped_column(String(200), index=True)
    provider_outcome: Mapped[str] = mapped_column(
        String(20), nullable=False, default="started", server_default=text("'started'")
    )
    input_tokens: Mapped[int | None] = mapped_column(Integer)
    total_tokens: Mapped[int | None] = mapped_column(Integer)
    estimated_cost: Mapped[Decimal | None] = mapped_column(Numeric(24, 12))
    actual_billed_cost: Mapped[Decimal | None] = mapped_column(Numeric(24, 12))
    currency: Mapped[str | None] = mapped_column(String(3))
    pricing_version: Mapped[str | None] = mapped_column(String(80))
    error_code: Mapped[str | None] = mapped_column(String(100))
    started_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, default=lambda: datetime.now(UTC)
    )
    response_received_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True)
    )
    recorded_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, default=lambda: datetime.now(UTC)
    )

    @reconstructor
    def _set_instance_defaults(self) -> None:
        if self.provider_outcome is None:
            self.provider_outcome = "started"

    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        if "provider_outcome" not in kwargs:
            self.provider_outcome = "started"
        if "started_at" not in kwargs:
            self.started_at = datetime.now(UTC)
        if "recorded_at" not in kwargs:
            self.recorded_at = datetime.now(UTC)
