"""Add query embedding audit and usage window tables."""

import sqlalchemy as sa
from alembic import op

revision = "f1a2b3c4d5e6"
down_revision = "b7e1c903a421"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "query_embedding_attempts",
        sa.Column("id", sa.String(36), primary_key=True, nullable=False),
        sa.Column("user_id", sa.String(36), nullable=False),
        sa.Column("provider", sa.String(40), nullable=False),
        sa.Column("requested_model", sa.String(200), nullable=False),
        sa.Column("returned_model", sa.String(200)),
        sa.Column("request_id", sa.String(200)),
        sa.Column("provider_outcome", sa.String(20), nullable=False, server_default="started"),
        sa.Column("input_tokens", sa.Integer()),
        sa.Column("total_tokens", sa.Integer()),
        sa.Column("estimated_cost", sa.Numeric(24, 12)),
        sa.Column("actual_billed_cost", sa.Numeric(24, 12)),
        sa.Column("currency", sa.String(3)),
        sa.Column("pricing_version", sa.String(80)),
        sa.Column("error_code", sa.String(100)),
        sa.Column("started_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("response_received_at", sa.DateTime(timezone=True)),
        sa.Column("recorded_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["user_id"], ["users.id"], ondelete="CASCADE"),
        sa.CheckConstraint(
            "provider_outcome IN ('started', 'succeeded', 'failed', 'not_sent', 'unknown')",
            name="ck_query_embedding_attempt_provider_outcome",
        ),
        sa.CheckConstraint("input_tokens IS NULL OR input_tokens >= 0", name="ck_query_embedding_attempt_input_tokens"),
        sa.CheckConstraint("total_tokens IS NULL OR total_tokens >= 0", name="ck_query_embedding_attempt_total_tokens"),
        sa.CheckConstraint("estimated_cost IS NULL OR estimated_cost >= 0", name="ck_query_embedding_attempt_estimated_cost"),
        sa.CheckConstraint("actual_billed_cost IS NULL OR actual_billed_cost >= 0", name="ck_query_embedding_attempt_actual_cost"),
    )
    op.create_index("ix_query_embedding_attempts_user_id", "query_embedding_attempts", ["user_id"])
    op.create_index("ix_query_embedding_attempts_request_id", "query_embedding_attempts", ["request_id"])
    op.create_table(
        "query_embedding_usage_windows",
        sa.Column("user_id", sa.String(36), nullable=False),
        sa.Column("window_started_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("request_count", sa.Integer(), nullable=False),
        sa.ForeignKeyConstraint(["user_id"], ["users.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("user_id"),
        sa.CheckConstraint("request_count >= 0", name="ck_query_embedding_usage_request_count"),
    )


def downgrade() -> None:
    op.drop_table("query_embedding_usage_windows")
    op.drop_index("ix_query_embedding_attempts_request_id", table_name="query_embedding_attempts")
    op.drop_index("ix_query_embedding_attempts_user_id", table_name="query_embedding_attempts")
    op.drop_table("query_embedding_attempts")
