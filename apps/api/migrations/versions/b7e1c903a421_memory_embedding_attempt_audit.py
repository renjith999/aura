"""Persist metadata-only embedding attempt usage and cost."""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "b7e1c903a421"
down_revision: str | Sequence[str] | None = "4c3f8a1d90be"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "memory_embedding_attempts",
        sa.Column("id", sa.String(36), primary_key=True, nullable=False),
        sa.Column("memory_id", sa.String(36), nullable=True),
        sa.Column("claim_token", sa.String(36), nullable=False),
        sa.Column("attempt_number", sa.Integer(), nullable=False),
        sa.Column("provider", sa.String(40), nullable=False),
        sa.Column("requested_model", sa.String(200), nullable=False),
        sa.Column("returned_model", sa.String(200)),
        sa.Column("dimensions", sa.Integer(), nullable=False),
        sa.Column("source_fingerprint", sa.String(64), nullable=False),
        sa.Column("input_version", sa.String(40), nullable=False),
        sa.Column(
            "provider_outcome", sa.String(20), server_default="started", nullable=False
        ),
        sa.Column(
            "indexing_outcome", sa.String(20), server_default="pending", nullable=False
        ),
        sa.Column("input_tokens", sa.Integer()),
        sa.Column("total_tokens", sa.Integer()),
        sa.Column("request_id", sa.String(200)),
        sa.Column("error_code", sa.String(100)),
        sa.Column("estimated_cost", sa.Numeric(24, 12)),
        sa.Column("actual_billed_cost", sa.Numeric(24, 12)),
        sa.Column("currency", sa.String(3)),
        sa.Column("pricing_version", sa.String(80)),
        sa.Column("input_rate_per_million", sa.Numeric(24, 12)),
        sa.Column("started_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("response_received_at", sa.DateTime(timezone=True)),
        sa.Column("recorded_at", sa.DateTime(timezone=True), nullable=False),
        sa.CheckConstraint(
            "attempt_number > 0", name="ck_memory_embedding_attempt_number"
        ),
        sa.CheckConstraint(
            "dimensions > 0", name="ck_memory_embedding_attempt_dimensions"
        ),
        sa.CheckConstraint(
            "provider_outcome IN ('started', 'succeeded', 'failed', 'not_sent', "
            "'unknown')",
            name="ck_memory_embedding_attempt_provider_outcome",
        ),
        sa.CheckConstraint(
            "indexing_outcome IN ('pending', 'indexed', 'stale', 'failed', 'unknown')",
            name="ck_memory_embedding_attempt_indexing_outcome",
        ),
        sa.CheckConstraint(
            "input_tokens IS NULL OR input_tokens >= 0",
            name="ck_memory_embedding_attempt_input_tokens",
        ),
        sa.CheckConstraint(
            "total_tokens IS NULL OR total_tokens >= 0",
            name="ck_memory_embedding_attempt_total_tokens",
        ),
        sa.CheckConstraint(
            "estimated_cost IS NULL OR estimated_cost >= 0",
            name="ck_memory_embedding_attempt_estimated_cost",
        ),
        sa.CheckConstraint(
            "actual_billed_cost IS NULL OR actual_billed_cost >= 0",
            name="ck_memory_embedding_attempt_actual_cost",
        ),
        sa.UniqueConstraint(
            "claim_token", name="uq_memory_embedding_attempt_claim_token"
        ),
        sa.ForeignKeyConstraint(["memory_id"], ["memories.id"], ondelete="SET NULL"),
    )
    op.create_index(
        "ix_memory_embedding_attempts_memory_id",
        "memory_embedding_attempts",
        ["memory_id"],
    )
    op.create_index(
        "ix_memory_embedding_attempts_request_id",
        "memory_embedding_attempts",
        ["request_id"],
    )


def downgrade() -> None:
    op.drop_index(
        "ix_memory_embedding_attempts_request_id",
        table_name="memory_embedding_attempts",
    )
    op.drop_index(
        "ix_memory_embedding_attempts_memory_id", table_name="memory_embedding_attempts"
    )
    op.drop_table("memory_embedding_attempts")
