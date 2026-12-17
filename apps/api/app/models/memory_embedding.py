from datetime import UTC, datetime

from pgvector.sqlalchemy import VECTOR
from sqlalchemy import (
    JSON,
    CheckConstraint,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    String,
    text,
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base


def utc_now() -> datetime:
    return datetime.now(UTC)


class MemoryEmbedding(Base):
    """Embedding strategy state and its last successfully indexed vector."""

    __tablename__ = "memory_embeddings"
    __table_args__ = (
        CheckConstraint(
            "status IN ('pending', 'processing', 'completed', 'failed')",
            name="ck_memory_embeddings_status",
        ),
        CheckConstraint(
            "attempt_count >= 0", name="ck_memory_embeddings_attempt_count"
        ),
        CheckConstraint("dimensions > 0", name="ck_memory_embeddings_dimensions"),
        CheckConstraint(
            "length(source_fingerprint) = 64",
            name="ck_memory_embeddings_source_fingerprint",
        ),
        CheckConstraint(
            "vector IS NULL OR vector_dims(vector) = dimensions",
            name="ck_memory_embeddings_vector_dimensions",
        ).ddl_if(dialect="postgresql"),
        CheckConstraint(
            "status <> 'completed' OR (vector IS NOT NULL "
            "AND indexed_source_fingerprint = source_fingerprint "
            "AND indexed_input_version = input_version "
            "AND indexed_provider = provider AND indexed_model = model)",
            name="ck_memory_embeddings_completed_is_current",
        ),
        Index(
            "ix_memory_embeddings_pending_queue",
            "created_at",
            "memory_id",
            postgresql_where=text("status = 'pending'"),
            sqlite_where=text("status = 'pending'"),
        ),
        Index(
            "ix_memory_embeddings_failed_queue",
            "next_retry_at",
            "created_at",
            postgresql_where=text("status = 'failed'"),
            sqlite_where=text("status = 'failed'"),
        ),
        Index(
            "ix_memory_embeddings_processing_lease",
            "lease_expires_at",
            postgresql_where=text("status = 'processing'"),
            sqlite_where=text("status = 'processing'"),
        ),
    )

    memory_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("memories.id", ondelete="CASCADE"), primary_key=True
    )
    provider: Mapped[str] = mapped_column(String(40), primary_key=True)
    model: Mapped[str] = mapped_column(String(200), primary_key=True)
    dimensions: Mapped[int] = mapped_column(Integer, primary_key=True)
    status: Mapped[str] = mapped_column(
        String(20), nullable=False, default="pending", server_default=text("'pending'")
    )
    input_version: Mapped[str] = mapped_column(String(40), nullable=False)
    source_fingerprint: Mapped[str] = mapped_column(String(64), nullable=False)
    indexed_source_fingerprint: Mapped[str | None] = mapped_column(String(64))
    indexed_input_version: Mapped[str | None] = mapped_column(String(40))
    indexed_provider: Mapped[str | None] = mapped_column(String(40))
    indexed_model: Mapped[str | None] = mapped_column(String(200))
    vector: Mapped[list[float] | None] = mapped_column(
        VECTOR().with_variant(JSON(), "sqlite"), nullable=True
    )
    desired_metadata_json: Mapped[dict[str, object]] = mapped_column(
        JSONB().with_variant(JSON(), "sqlite"), nullable=False, default=dict
    )
    indexed_metadata_json: Mapped[dict[str, object] | None] = mapped_column(
        JSONB().with_variant(JSON(), "sqlite"), nullable=True
    )
    attempt_count: Mapped[int] = mapped_column(
        Integer, nullable=False, default=0, server_default=text("0")
    )
    last_error: Mapped[str | None] = mapped_column(String(100))
    next_retry_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    lease_expires_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    claim_token: Mapped[str | None] = mapped_column(String(36))
    indexed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, default=utc_now
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, default=utc_now, onupdate=utc_now
    )
