"""Migrate memory embeddings to native pgvector and strategy identity.

Revision ID: 4c3f8a1d90be
Revises: d73a49c1f208
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op
from pgvector.sqlalchemy import VECTOR
from sqlalchemy.dialects import postgresql

revision: str = "4c3f8a1d90be"
down_revision: str | Sequence[str] | None = "d73a49c1f208"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    bind = op.get_bind()
    if bind.dialect.name != "postgresql":
        raise RuntimeError(
            "The memory embedding migration requires PostgreSQL with pgvector."
        )

    op.execute("CREATE EXTENSION IF NOT EXISTS vector")
    op.rename_table("memory_embeddings", "memory_embeddings_a66_legacy")
    op.create_table(
        "memory_embeddings",
        sa.Column("memory_id", sa.String(36), nullable=False),
        sa.Column("provider", sa.String(40), nullable=False),
        sa.Column("model", sa.String(200), nullable=False),
        sa.Column("dimensions", sa.Integer(), nullable=False),
        sa.Column("status", sa.String(20), server_default="pending", nullable=False),
        sa.Column("input_version", sa.String(40), nullable=False),
        sa.Column("source_fingerprint", sa.String(64), nullable=False),
        sa.Column("indexed_source_fingerprint", sa.String(64)),
        sa.Column("indexed_input_version", sa.String(40)),
        sa.Column("indexed_provider", sa.String(40)),
        sa.Column("indexed_model", sa.String(200)),
        sa.Column("vector", VECTOR()),
        sa.Column(
            "desired_metadata_json",
            postgresql.JSONB(),
            server_default=sa.text("'{}'::jsonb"),
            nullable=False,
        ),
        sa.Column("indexed_metadata_json", postgresql.JSONB()),
        sa.Column("attempt_count", sa.Integer(), server_default="0", nullable=False),
        sa.Column("last_error", sa.String(100)),
        sa.Column("next_retry_at", sa.DateTime(timezone=True)),
        sa.Column("lease_expires_at", sa.DateTime(timezone=True)),
        sa.Column("claim_token", sa.String(36)),
        sa.Column("indexed_at", sa.DateTime(timezone=True)),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.CheckConstraint(
            "status IN ('pending', 'processing', 'completed', 'failed')",
            name="ck_memory_embeddings_status",
        ),
        sa.CheckConstraint(
            "attempt_count >= 0", name="ck_memory_embeddings_attempt_count"
        ),
        sa.CheckConstraint("dimensions > 0", name="ck_memory_embeddings_dimensions"),
        sa.CheckConstraint(
            "length(source_fingerprint) = 64",
            name="ck_memory_embeddings_source_fingerprint",
        ),
        sa.CheckConstraint(
            "vector IS NULL OR vector_dims(vector) = dimensions",
            name="ck_memory_embeddings_vector_dimensions",
        ),
        sa.CheckConstraint(
            "status <> 'completed' OR (vector IS NOT NULL "
            "AND indexed_source_fingerprint = source_fingerprint "
            "AND indexed_input_version = input_version "
            "AND indexed_provider = provider AND indexed_model = model)",
            name="ck_memory_embeddings_completed_is_current",
        ),
        sa.ForeignKeyConstraint(["memory_id"], ["memories.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("memory_id", "provider", "model", "dimensions"),
    )

    # Keep the last indexed vector in its original strategy. Processing work is
    # reset because its old rendered input text is intentionally not migrated.
    op.execute(
        sa.text("""
        INSERT INTO memory_embeddings (
            memory_id, provider, model, dimensions, status, input_version,
            source_fingerprint, indexed_source_fingerprint, indexed_input_version,
            indexed_provider, indexed_model, vector, desired_metadata_json,
            indexed_metadata_json, attempt_count, last_error, next_retry_at,
            created_at, updated_at, indexed_at
        )
        SELECT memory_id,
               COALESCE(indexed_provider, provider),
               COALESCE(indexed_model, model),
               COALESCE(dimensions, requested_dimensions),
               CASE WHEN vector IS NOT NULL
                         AND indexed_source_fingerprint = source_fingerprint
                         AND indexed_input_version = input_version THEN 'completed'
                    WHEN status = 'failed' THEN 'failed' ELSE 'pending' END,
               input_version, source_fingerprint, indexed_source_fingerprint,
               indexed_input_version, indexed_provider, indexed_model,
               CASE WHEN vector IS NULL THEN NULL ELSE vector::text::vector END,
               metadata_json, CASE WHEN vector IS NULL THEN NULL ELSE metadata_json END,
               CASE WHEN status = 'processing' THEN 0 ELSE attempt_count END,
               CASE WHEN status = 'processing' THEN NULL ELSE last_error END,
               CASE WHEN status = 'processing' THEN NULL ELSE next_retry_at END,
               created_at, now(), CASE WHEN vector IS NULL THEN NULL ELSE updated_at END
        FROM memory_embeddings_a66_legacy
        WHERE COALESCE(dimensions, requested_dimensions) > 0
    """)
    )

    # A different desired provider/model/dimension gets its own pending row;
    # the previous successful row remains available but is stale for search.
    op.execute(
        sa.text("""
        INSERT INTO memory_embeddings (
            memory_id, provider, model, dimensions, status, input_version,
            source_fingerprint, desired_metadata_json, created_at, updated_at
        )
        SELECT old.memory_id, old.provider, old.model,
               COALESCE(old.requested_dimensions, old.dimensions), 'pending',
               old.input_version, old.source_fingerprint, old.metadata_json,
               old.created_at, now()
        FROM memory_embeddings_a66_legacy old
        WHERE COALESCE(old.requested_dimensions, old.dimensions) > 0
          AND (COALESCE(old.indexed_provider, old.provider),
               COALESCE(old.indexed_model, old.model),
               COALESCE(old.dimensions, old.requested_dimensions))
              IS DISTINCT FROM (old.provider, old.model,
                                COALESCE(old.requested_dimensions, old.dimensions))
        ON CONFLICT DO NOTHING
    """)
    )

    op.drop_table("memory_embeddings_a66_legacy")
    op.create_index(
        "ix_memory_embeddings_pending_queue",
        "memory_embeddings",
        ["created_at", "memory_id"],
        postgresql_where=sa.text("status = 'pending'"),
    )
    op.create_index(
        "ix_memory_embeddings_failed_queue",
        "memory_embeddings",
        ["next_retry_at", "created_at"],
        postgresql_where=sa.text("status = 'failed'"),
    )
    op.create_index(
        "ix_memory_embeddings_processing_lease",
        "memory_embeddings",
        ["lease_expires_at"],
        postgresql_where=sa.text("status = 'processing'"),
    )


def downgrade() -> None:
    bind = op.get_bind()
    if bind.dialect.name != "postgresql":
        raise RuntimeError("The memory embedding downgrade requires PostgreSQL.")
    count = bind.execute(sa.text("SELECT count(*) FROM memory_embeddings")).scalar_one()
    if count:
        raise RuntimeError(
            "Cannot downgrade memory embedding strategies without losing vectors or "
            "collapsing model identities. Export or remove memory_embeddings first."
        )
    op.drop_table("memory_embeddings")
    # Recreate the AURA-66 shape empty. Canonical source text was intentionally
    # not retained, so existing AURA-68 rows cannot be losslessly downgraded.
    op.create_table(
        "memory_embeddings",
        sa.Column("memory_id", sa.String(36), nullable=False),
        sa.Column("status", sa.String(20), server_default="pending", nullable=False),
        sa.Column("input_version", sa.String(40), nullable=False),
        sa.Column("source_fingerprint", sa.String(64), nullable=False),
        sa.Column("source_canonical", sa.Text(), nullable=False),
        sa.Column("input_text", sa.Text(), nullable=False),
        sa.Column("provider", sa.String(40), nullable=False),
        sa.Column("model", sa.String(200), nullable=False),
        sa.Column("requested_dimensions", sa.Integer()),
        sa.Column("indexed_source_fingerprint", sa.String(64)),
        sa.Column("indexed_input_version", sa.String(40)),
        sa.Column("indexed_provider", sa.String(40)),
        sa.Column("indexed_model", sa.String(200)),
        sa.Column("dimensions", sa.Integer()),
        sa.Column("vector", postgresql.JSONB()),
        sa.Column(
            "metadata_json",
            postgresql.JSONB(),
            server_default=sa.text("'{}'::jsonb"),
            nullable=False,
        ),
        sa.Column("attempt_count", sa.Integer(), server_default="0", nullable=False),
        sa.Column("last_error", sa.String(100)),
        sa.Column("next_retry_at", sa.DateTime(timezone=True)),
        sa.Column("lease_expires_at", sa.DateTime(timezone=True)),
        sa.Column("claim_token", sa.String(36)),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.CheckConstraint(
            "status IN ('pending', 'processing', 'completed', 'failed')",
            name="ck_memory_embeddings_status",
        ),
        sa.CheckConstraint(
            "attempt_count >= 0", name="ck_memory_embeddings_attempt_count"
        ),
        sa.ForeignKeyConstraint(["memory_id"], ["memories.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("memory_id"),
    )
