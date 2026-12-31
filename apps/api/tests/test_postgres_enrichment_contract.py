"""Opt-in AURA-62 PostgreSQL migration and atomic-claim integration tests.

Set AURA62_POSTGRES_TEST_URL to a disposable database whose name ends in
``_aura62_test``. Each test creates and drops its own randomly named schema.
"""

import asyncio
import os
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime, timedelta
from pathlib import Path
from threading import Barrier, Event
from types import SimpleNamespace
from uuid import uuid4

import pytest
from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
from pgvector.psycopg import register_vector
from sqlalchemy import create_engine, delete, event, inspect, text
from sqlalchemy.engine import make_url
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, sessionmaker

from app.commands.embedding_backfill import BackfillOptions, run_backfill
from app.core.auth import get_semantic_search_session_factory
from app.core.config import settings
from app.core.database import get_db_session
from app.main import app
from app.models.base import Base
from app.models.memory import Memory
from app.models.memory_embedding import MemoryEmbedding
from app.models.memory_embedding_attempt import MemoryEmbeddingAttempt
from app.models.memory_enrichment import MemoryEnrichment
from app.models.memory_enrichment_attempt import MemoryEnrichmentAttempt
from app.models.query_embedding_attempt import QueryEmbeddingAttempt
from app.models.query_embedding_usage_window import QueryEmbeddingUsageWindow
from app.models.user import User
from app.repositories.memory_embedding_repository import (
    EmbeddingClaim,
    MemoryEmbeddingRepository,
)
from app.repositories.memory_enrichment_repository import MemoryEnrichmentRepository
from app.repositories.memory_similarity_repository import MemorySimilarityRepository
from app.repositories.query_embedding_repository import QueryEmbeddingRepository
from app.services.embedding_input import EMBEDDING_INPUT_VERSION, build_embedding_input
from app.services.embedding_service import EmbeddingProviderError, EmbeddingResult
from app.services.memory_embedding_tasks import process_memory_embedding

API_ROOT = Path(__file__).parents[1]
PRE_USAGE_REVISION = "b59a14d6e320"


def test_postgres_query_embedding_rate_limit_is_atomic_and_user_scoped(
    postgres_schema,
):
    scoped_url, _schema = postgres_schema
    config = Config(str(API_ROOT / "alembic.ini"))
    command.upgrade(config, "head")
    engine = create_engine(scoped_url, pool_size=8, max_overflow=0)
    user_ids = [str(uuid4()), str(uuid4())]
    with Session(engine) as session:
        session.add_all(
            [
                User(id=user_id, email=f"{user_id}@example.com", password_hash="hash")
                for user_id in user_ids
            ]
        )
        session.commit()

    limit = 5
    gate = Barrier(20)

    def consume(user_id):
        with Session(engine) as session:
            gate.wait(timeout=10)
            decision = QueryEmbeddingRepository(session).consume_request(
                user_id=user_id,
                now=datetime.now(UTC),
                limit=limit,
                window_seconds=60,
            )
            session.commit()
            return decision

    jobs = [user_ids[0]] * 10 + [user_ids[1]] * 10
    with ThreadPoolExecutor(max_workers=20) as pool:
        decisions = list(pool.map(consume, jobs))
    first_decisions = decisions[:10]
    second_decisions = decisions[10:]
    assert sum(decision.allowed for decision in first_decisions) == limit
    assert sum(decision.allowed for decision in second_decisions) == limit
    assert all(
        decision.retry_after_seconds is not None
        for decision in first_decisions + second_decisions
        if not decision.allowed
    )
    with Session(engine) as session:
        first_window = session.get(QueryEmbeddingUsageWindow, user_ids[0])
        assert first_window is not None
        assert first_window.request_count == limit

    with Session(engine) as session:
        other_window = session.get(QueryEmbeddingUsageWindow, user_ids[1])
        assert other_window is not None and other_window.request_count == limit
    engine.dispose()


def test_postgres_query_embedding_attempt_lifecycle_and_window_expiry(
    postgres_schema,
):
    scoped_url, _schema = postgres_schema
    config = Config(str(API_ROOT / "alembic.ini"))
    command.upgrade(config, "head")
    engine = create_engine(scoped_url)
    user_id = str(uuid4())
    with Session(engine) as session:
        session.add(
            User(id=user_id, email=f"{user_id}@example.com", password_hash="hash")
        )
        session.commit()
        repository = QueryEmbeddingRepository(session)
        old_now = datetime.now(UTC) - timedelta(seconds=120)
        assert repository.consume_request(
            user_id=user_id, now=old_now, limit=1, window_seconds=60
        ).allowed
        session.commit()
        assert repository.consume_request(
            user_id=user_id, now=datetime.now(UTC), limit=1, window_seconds=60
        ).allowed
        session.commit()
        attempt_id = repository.create_started_attempt(
            user_id=user_id, provider="openai", requested_model="embed"
        )
        session.commit()

    with Session(engine) as session:
        attempt = session.get(QueryEmbeddingAttempt, attempt_id)
        assert attempt is not None and attempt.provider_outcome == "started"
        assert QueryEmbeddingRepository(session).mark_succeeded(
            attempt_id=attempt_id,
            user_id=user_id,
            returned_model="embed-v2",
            request_id="req-success",
            input_tokens=None,
            total_tokens=None,
            estimated_cost=None,
            currency=None,
            pricing_version=None,
            response_received_at=datetime.now(UTC),
        )
        session.commit()

    with Session(engine) as session:
        attempt = session.get(QueryEmbeddingAttempt, attempt_id)
        assert attempt.provider_outcome == "succeeded"
        assert attempt.input_tokens is None
        assert attempt.estimated_cost is None
        repository = QueryEmbeddingRepository(session)
        failed_id = repository.create_started_attempt(
            user_id=user_id, provider="openai", requested_model="embed"
        )
        session.commit()
        assert repository.mark_failed(
            attempt_id=failed_id,
            user_id=user_id,
            provider_outcome="failed",
            error_code="sanitized_error",
        )
        session.commit()
        failed = session.get(QueryEmbeddingAttempt, failed_id)
        assert failed.provider_outcome == "failed"
        assert failed.error_code == "sanitized_error"
    engine.dispose()


@pytest.fixture
def postgres_schema(monkeypatch):
    raw_url = os.getenv("AURA62_POSTGRES_TEST_URL")
    if not raw_url:
        if os.getenv("CI", "").lower() == "true":
            pytest.fail(
                "AURA62_POSTGRES_TEST_URL must be set in CI to run PostgreSQL tests."
            )
        pytest.skip("Set AURA62_POSTGRES_TEST_URL to a disposable PostgreSQL test DB.")
    base_url = make_url(raw_url)
    if base_url.get_backend_name() != "postgresql":
        pytest.fail("AURA62_POSTGRES_TEST_URL must use PostgreSQL.")
    if not base_url.database or not base_url.database.endswith("_aura62_test"):
        pytest.fail("PostgreSQL test DB name must end with _aura62_test.")

    schema = f"aura62_{uuid4().hex}"
    admin_engine = create_engine(base_url)
    schema_created = False
    try:
        with admin_engine.begin() as connection:
            connection.execute(text(f'CREATE SCHEMA "{schema}"'))
            schema_created = True

        public_tables = set(inspect(admin_engine).get_table_names(schema="public"))
        application_tables = public_tables.intersection(Base.metadata.tables)
        if "alembic_version" in public_tables or application_tables:
            pytest.fail(
                "The PostgreSQL test database public schema must not contain an "
                "Alembic version table or application tables. Run the standalone "
                "migration check in a separate schema."
            )

        scoped_url = base_url.set(
            query={**base_url.query, "options": f"-csearch_path={schema},public"}
        )
        monkeypatch.setenv(
            "DATABASE_URL", scoped_url.render_as_string(hide_password=False)
        )
        yield scoped_url, schema
    finally:
        try:
            if schema_created:
                with admin_engine.begin() as connection:
                    connection.execute(
                        text(f'DROP SCHEMA IF EXISTS "{schema}" CASCADE')
                    )
        finally:
            admin_engine.dispose()


def _postgres_vector_engine(database_url):
    extension_engine = create_engine(database_url)
    try:
        with extension_engine.begin() as connection:
            connection.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))
    finally:
        extension_engine.dispose()

    engine = create_engine(database_url)
    event.listen(
        engine, "connect", lambda connection, _record: register_vector(connection)
    )
    return engine


def test_postgres_usage_migration_contract_and_downgrade(postgres_schema):
    scoped_url, schema = postgres_schema
    config = Config(str(API_ROOT / "alembic.ini"))
    command.upgrade(config, PRE_USAGE_REVISION)
    engine = create_engine(scoped_url)
    with engine.connect() as connection:
        assert connection.scalar(text("SELECT current_schema()")) == schema
        assert connection.scalar(text("SELECT version_num FROM alembic_version")) == (
            PRE_USAGE_REVISION
        )
    inspector = inspect(engine)
    pre_usage_columns = {
        column["name"]
        for column in inspector.get_columns("memory_enrichments", schema=schema)
    }
    assert "generation_id" not in pre_usage_columns
    now = datetime.now(UTC)
    with engine.begin() as connection:
        connection.execute(
            text(
                "INSERT INTO memories "
                "(id,title,content,category,is_favorite,user_id,created_at,updated_at) "
                "VALUES ('memory-legacy','Legacy','Keep this text','work',false,"
                "'user-1',:now,:now)"
            ),
            {"now": now},
        )
        connection.execute(
            text(
                "INSERT INTO memory_enrichments "
                "(memory_id,tags,entities,schema_version,prompt_version,model,"
                "source_content_hash,created_at,updated_at) VALUES "
                "('memory-legacy','[]'::jsonb,'[]'::jsonb,'1.0.0','1.4.0',"
                "'gpt-5-mini','source-hash',:now,:now)"
            ),
            {"now": now},
        )

    command.upgrade(config, "head")
    inspector = inspect(engine)
    with engine.connect() as connection:
        assert connection.scalar(text("SELECT version_num FROM alembic_version")) == (
            "f1a2b3c4d5e6"
        )
    assert "memory_enrichment_attempts" in inspector.get_table_names(schema=schema)
    assert "memory_embedding_attempts" in inspector.get_table_names(schema=schema)
    embedding_attempt_columns = {
        column["name"]
        for column in inspector.get_columns("memory_embedding_attempts", schema=schema)
    }
    assert {
        "claim_token",
        "provider_outcome",
        "indexing_outcome",
        "input_tokens",
        "total_tokens",
        "estimated_cost",
        "actual_billed_cost",
    } <= embedding_attempt_columns
    embedding_attempt_fk = inspector.get_foreign_keys(
        "memory_embedding_attempts", schema=schema
    )
    assert any(
        foreign_key["referred_table"] == "memories"
        and foreign_key["options"].get("ondelete") == "SET NULL"
        for foreign_key in embedding_attempt_fk
    )
    generation_column = next(
        column
        for column in inspector.get_columns("memory_enrichments", schema=schema)
        if column["name"] == "generation_id"
    )
    assert generation_column["nullable"] is False
    with engine.begin() as connection:
        generation = connection.scalar(
            text(
                "SELECT generation_id FROM memory_enrichments "
                "WHERE memory_id='memory-legacy'"
            )
        )
        assert generation
        indexes = {
            item["name"]
            for item in inspector.get_indexes(
                "memory_enrichment_attempts", schema=schema
            )
        }
        assert "ix_memory_enrichment_attempts_memory_id" in indexes
        assert "ix_memory_enrichment_attempts_generation_id" in indexes
        foreign_keys = inspector.get_foreign_keys(
            "memory_enrichment_attempts", schema=schema
        )
        assert any(
            fk["constrained_columns"] == ["memory_id"]
            and fk["options"].get("ondelete") == "SET NULL"
            for fk in foreign_keys
        )
        insert_attempt = text(
            "INSERT INTO memory_enrichment_attempts "
            "(id,memory_id,generation_id,attempt_number,requested_model,schema_version,"
            "prompt_version,source_content_hash,pricing_version,"
            "started_at,recorded_at) "
            "VALUES (:id,'memory-legacy',:generation,1,'gpt-5-mini','1.0.0','1.4.0',"
            "'source-hash','pricing-v1',:now,:now)"
        )
    with engine.begin() as connection:
        connection.execute(
            insert_attempt,
            {"id": str(uuid4()), "generation": generation, "now": now},
        )
    with pytest.raises(IntegrityError):
        with engine.begin() as duplicate_connection:
            duplicate_connection.execute(
                insert_attempt,
                {"id": str(uuid4()), "generation": generation, "now": now},
            )
    with engine.begin() as connection:
        connection.execute(text("DELETE FROM memories WHERE id='memory-legacy'"))
        retained = connection.execute(
            text("SELECT memory_id FROM memory_enrichment_attempts")
        ).scalar_one()
        assert retained is None

    command.downgrade(config, PRE_USAGE_REVISION)
    inspector = inspect(engine)
    assert "memory_enrichment_attempts" not in inspector.get_table_names(schema=schema)
    assert "generation_id" not in {
        column["name"]
        for column in inspector.get_columns("memory_enrichments", schema=schema)
    }
    engine.dispose()


def test_postgres_memory_embedding_vector_migration(postgres_schema):
    scoped_url, schema = postgres_schema
    config = Config(str(API_ROOT / "alembic.ini"))
    command.upgrade(config, "d73a49c1f208")
    engine = create_engine(scoped_url)
    historical_columns = {
        column["name"]
        for column in inspect(engine).get_columns("memory_embeddings", schema=schema)
    }
    assert "source_canonical" in historical_columns
    now = datetime.now(UTC)

    with engine.begin() as connection:
        connection.execute(
            text(
                "INSERT INTO memories "
                "(id,title,content,category,is_favorite,user_id,created_at,updated_at) "
                "VALUES ('embedding-memory','Vector','Preserve vector','work',false,"
                "'user-1',:now,:now)"
            ),
            {"now": now},
        )
        connection.execute(
            text(
                "INSERT INTO memory_embeddings "
                "(memory_id,status,input_version,source_fingerprint,source_canonical,"
                "input_text,provider,model,requested_dimensions,indexed_source_fingerprint,"
                "indexed_input_version,indexed_provider,indexed_model,dimensions,vector,"
                "metadata_json,attempt_count,created_at,updated_at) VALUES "
                "('embedding-memory','completed','memory-v1',:fingerprint,'{}','text',"
                "'openai','text-embedding-3-small',3,:fingerprint,'memory-v1','openai',"
                "'text-embedding-3-small',3,'[0.1,0.2,0.3]'::jsonb,'{}'::jsonb,1,:now,:now)"
            ),
            {"fingerprint": "a" * 64, "now": now},
        )

    command.upgrade(config, "head")
    inspector = inspect(engine)

    columns = {
        item["name"]: item
        for item in inspector.get_columns("memory_embeddings", schema=schema)
    }
    assert columns["vector"]["type"].__class__.__name__.lower() == "vector"
    assert "source_canonical" not in columns
    assert "input_text" not in columns

    # Strategy identity is the composite primary key.
    primary_key = inspector.get_pk_constraint("memory_embeddings", schema=schema)
    assert primary_key["constrained_columns"] == [
        "memory_id",
        "provider",
        "model",
        "dimensions",
    ]

    # Required named check constraints and their key expressions.
    checks = {
        item["name"]: " ".join(item["sqltext"].lower().split())
        for item in inspector.get_check_constraints("memory_embeddings", schema=schema)
    }

    assert "ck_memory_embeddings_status" in checks
    assert all(
        status in checks["ck_memory_embeddings_status"]
        for status in ("pending", "processing", "completed", "failed")
    )

    assert "ck_memory_embeddings_attempt_count" in checks
    assert "attempt_count >= 0" in checks["ck_memory_embeddings_attempt_count"]

    assert "ck_memory_embeddings_dimensions" in checks
    assert "dimensions > 0" in checks["ck_memory_embeddings_dimensions"]

    assert "ck_memory_embeddings_source_fingerprint" in checks
    # The named fingerprint constraint is verified behaviorally below.
    assert "ck_memory_embeddings_source_fingerprint" in checks

    assert "ck_memory_embeddings_vector_dimensions" in checks
    vector_check = checks["ck_memory_embeddings_vector_dimensions"]
    assert "vector is null" in vector_check
    assert "vector_dims(vector) = dimensions" in vector_check

    assert "ck_memory_embeddings_completed_is_current" in checks
    completed_check = checks["ck_memory_embeddings_completed_is_current"]
    # PostgreSQL's inspector may render casts and omit spaces around operators.
    # Normalize formatting, then check each required clause independently.
    normalized_completed_check = (
        completed_check.replace("::text", "")
        .replace("(", "")
        .replace(")", "")
        .replace(" ", "")
    )
    assert "status<>'completed'" in normalized_completed_check
    assert "vectorisnotnull" in normalized_completed_check
    assert "indexed_source_fingerprint=source_fingerprint" in normalized_completed_check
    assert "indexed_input_version=input_version" in normalized_completed_check
    assert "indexed_provider=provider" in normalized_completed_check
    assert "indexed_model=model" in normalized_completed_check

    # Required partial queue indexes, including their predicates.
    index_rows = inspector.get_indexes("memory_embeddings", schema=schema)
    indexes = {item["name"]: item for item in index_rows}

    expected_indexes = {
        "ix_memory_embeddings_pending_queue": (
            ["created_at", "memory_id"],
            "status = 'pending'",
        ),
        "ix_memory_embeddings_failed_queue": (
            ["next_retry_at", "created_at"],
            "status = 'failed'",
        ),
        "ix_memory_embeddings_processing_lease": (
            ["lease_expires_at"],
            "status = 'processing'",
        ),
    }

    for index_name, (expected_columns, expected_predicate) in expected_indexes.items():
        assert index_name in indexes
        index = indexes[index_name]
        assert index["column_names"] == expected_columns
        assert index.get("dialect_options", {}).get("postgresql_where") is not None

        predicate = str(index["dialect_options"]["postgresql_where"]).lower()
        normalized_predicate = (
            predicate.replace("::text", "")
            .replace("(", "")
            .replace(")", "")
            .replace(" ", "")
        )
        normalized_expected_predicate = (
            expected_predicate.lower()
            .replace("(", "")
            .replace(")", "")
            .replace(" ", "")
        )
        assert normalized_expected_predicate in normalized_predicate

    with engine.begin() as connection:
        row = connection.execute(
            text(
                "SELECT status,provider,model,dimensions,vector::text "
                "FROM memory_embeddings WHERE memory_id='embedding-memory'"
            )
        ).one()
        assert row[:4] == ("completed", "openai", "text-embedding-3-small", 3)
        assert row.vector.strip("[]").split(",") == ["0.1", "0.2", "0.3"]

        assert (
            connection.scalar(
                text("SELECT extname FROM pg_extension WHERE extname='vector'")
            )
            == "vector"
        )

    # Duplicate strategy identity must be rejected by the composite primary key.
    with pytest.raises(IntegrityError):
        with engine.begin() as connection:
            connection.execute(
                text(
                    "INSERT INTO memory_embeddings "
                    "(memory_id,provider,model,dimensions,status,input_version,"
                    "source_fingerprint,desired_metadata_json,created_at,updated_at) "
                    "VALUES ('embedding-memory','openai','text-embedding-3-small',3,"
                    "'pending','memory-v1',:fingerprint,'{}'::jsonb,:now,:now)"
                ),
                {"fingerprint": "b" * 64, "now": now},
            )

    # A vector with 2 values must not be accepted for a 3-dimensional strategy.
    with pytest.raises(IntegrityError):
        with engine.begin() as connection:
            connection.execute(
                text(
                    "INSERT INTO memory_embeddings "
                    "(memory_id,provider,model,dimensions,status,input_version,"
                    "source_fingerprint,vector,desired_metadata_json,created_at,"
                    "updated_at) "
                    "VALUES ('embedding-memory','test-provider','test-model',3,"
                    "'pending',"
                    "'memory-v1',:fingerprint,'[0.1,0.2]'::vector,'{}'::jsonb,:now,:now)"
                ),
                {"fingerprint": "c" * 64, "now": now},
            )

    # A 63-character source fingerprint must be rejected by the named check.
    with pytest.raises(IntegrityError):
        with engine.begin() as connection:
            connection.execute(
                text(
                    "INSERT INTO memory_embeddings "
                    "(memory_id,provider,model,dimensions,status,input_version,"
                    "source_fingerprint,desired_metadata_json,created_at,updated_at) "
                    "VALUES ('embedding-memory','fingerprint-test','test-model',3,"
                    "'pending',"
                    "'memory-v1',:fingerprint,'{}'::jsonb,:now,:now)"
                ),
                {"fingerprint": "d" * 63, "now": now},
            )

    with pytest.raises(
        RuntimeError, match="Cannot downgrade memory embedding strategies"
    ):
        command.downgrade(config, "d73a49c1f208")

    assert "vector" in {
        row[0]
        for row in engine.connect().execute(text("SELECT extname FROM pg_extension"))
    }
    engine.dispose()


def test_postgres_concurrent_workers_claim_one_job(postgres_schema):
    scoped_url, _schema = postgres_schema
    engine = create_engine(scoped_url, pool_size=4, max_overflow=0)
    with engine.begin() as connection:
        connection.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))

    Base.metadata.create_all(engine)
    with Session(engine) as session:
        memory = Memory(
            title="Atomic claim",
            content="Original content remains unchanged.",
            category="work",
            is_favorite=False,
            user_id="user-1",
        )
        session.add(memory)
        session.flush()
        memory_id = memory.id
        repository = MemoryEnrichmentRepository(session)
        repository.create_or_reset_pending(
            memory_id,
            memory.content,
            schema_version="1.0.0",
            prompt_version="1.4.0",
            model="gpt-5-mini",
        )
        session.commit()

    gate = Barrier(2)

    def claim_job():
        with Session(engine) as session:
            gate.wait(timeout=5)
            return MemoryEnrichmentRepository(session).claim(memory_id)

    with ThreadPoolExecutor(max_workers=2) as pool:
        claims = list(pool.map(lambda _index: claim_job(), range(2)))

    assert sum(claim is not None for claim in claims) == 1
    with Session(engine) as session:
        assert (
            session.get(Memory, memory_id).content
            == "Original content remains unchanged."
        )
        assert (
            session.query(MemoryEnrichmentAttempt)
            .filter_by(memory_id=memory_id)
            .count()
            == 1
        )
        assert session.get(MemoryEnrichment, memory_id).status == "processing"
    engine.dispose()


def test_postgres_concurrent_embedding_workers_claim_one_job(
    postgres_schema, monkeypatch
):
    scoped_url, _schema = postgres_schema
    monkeypatch.setattr(settings, "embedding_provider", "openai")
    monkeypatch.setattr(settings, "openai_embedding_model", "text-embedding-3-small")
    monkeypatch.setattr(settings, "openai_embedding_dimensions", 3)
    engine = create_engine(scoped_url, pool_size=4, max_overflow=0)
    with engine.begin() as connection:
        connection.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))

    Base.metadata.create_all(engine)
    with Session(engine) as session:
        memory = Memory(
            title="Atomic embedding claim",
            content="Only one independent worker may claim this job.",
            category="work",
            is_favorite=False,
            user_id="user-1",
        )
        session.add(memory)
        session.flush()
        memory_id = memory.id
        repository = MemoryEmbeddingRepository(session)
        assert repository.enqueue_for_memory(memory_id)
        session.commit()

    gate = Barrier(2)

    def claim_job():
        with Session(engine) as session:
            gate.wait(timeout=5)
            return MemoryEmbeddingRepository(session).claim()

    with ThreadPoolExecutor(max_workers=2) as pool:
        claims = list(pool.map(lambda _index: claim_job(), range(2)))

    assert sum(claim is not None for claim in claims) == 1
    claim = next(claim for claim in claims if claim is not None)
    assert claim.memory_id == memory_id
    with Session(engine) as session:
        record = session.get(
            MemoryEmbedding,
            (memory_id, "openai", "text-embedding-3-small", 3),
        )
        assert record is not None
        assert record.status == "processing"
        assert record.claim_token == claim.claim_token
        assert record.attempt_count == 1
        assert (
            session.get(Memory, memory_id).content
            == "Only one independent worker may claim this job."
        )
    engine.dispose()


def test_postgres_authenticated_api_embedding_worker_and_search_lifecycle(
    postgres_schema, monkeypatch
):
    """Exercise authenticated API, durable job, worker, pgvector and search."""
    scoped_url, _schema = postgres_schema
    monkeypatch.setattr(settings, "embedding_provider", "openai")
    monkeypatch.setattr(settings, "openai_embedding_model", "text-embedding-3-small")
    monkeypatch.setattr(settings, "openai_embedding_dimensions", 3)
    engine = _postgres_vector_engine(scoped_url)
    Base.metadata.create_all(engine)
    session_factory = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)

    def override_session():
        with session_factory() as session:
            yield session

    async def hold_worker():
        await asyncio.Event().wait()

    async def skip_enrichment(*_args, **_kwargs):
        return False

    provider_started = Event()
    allow_provider_response = Event()
    failure_recorded = False
    query_failure_recorded = False

    class FakeEmbeddingService:
        async def embed(self, input_text):
            nonlocal failure_recorded
            nonlocal query_failure_recorded
            if input_text == "Retryable semantic query" and not query_failure_recorded:
                query_failure_recorded = True
                raise EmbeddingProviderError(
                    "Deterministic transient query provider failure.", retryable=True
                )
            if "Retryable first user's memory" in input_text and not failure_recorded:
                failure_recorded = True
                raise EmbeddingProviderError(
                    "Deterministic transient provider failure.", retryable=True
                )
            if "Concurrent source version one" in input_text:
                provider_started.set()
                if not allow_provider_response.wait(timeout=10):
                    raise TimeoutError("Test did not release the provider response.")
            return EmbeddingResult(
                vector=[1.0, 0.0, 0.0],
                provider="openai",
                model="text-embedding-3-small",
                dimensions=3,
                input_tokens=7,
                total_tokens=7,
                request_id="req-aura80-deterministic",
            )

        async def aclose(self):
            return None

    monkeypatch.setattr("app.main.run_memory_embedding_worker", hold_worker)
    monkeypatch.setattr("app.main.run_memory_enrichment_worker", hold_worker)
    monkeypatch.setattr(
        "app.services.memory_embedding_tasks.SessionLocal", session_factory
    )
    monkeypatch.setattr(
        "app.services.memory_embedding_tasks.EmbeddingService", FakeEmbeddingService
    )
    monkeypatch.setattr(
        "app.services.memory_similarity_service.SessionLocal", session_factory
    )
    monkeypatch.setattr(
        "app.services.query_embedding_usage_service.EmbeddingService",
        FakeEmbeddingService,
    )
    monkeypatch.setattr(
        "app.services.query_embedding_usage_service.SessionLocal", session_factory
    )
    monkeypatch.setattr(
        "app.api.routes.memories.process_memory_enrichment", skip_enrichment
    )

    previous_overrides = app.dependency_overrides.copy()
    app.dependency_overrides[get_db_session] = override_session
    app.dependency_overrides[get_semantic_search_session_factory] = lambda: (
        session_factory
    )
    try:
        with TestClient(app) as client:
            first_auth = client.post(
                "/auth/register",
                json={
                    "email": "aura80-first@example.com",
                    "password": "first-user-password",
                },
            )
            second_auth = client.post(
                "/auth/register",
                json={
                    "email": "aura80-second@example.com",
                    "password": "second-user-password",
                },
            )
            assert first_auth.status_code == 201
            assert second_auth.status_code == 201
            first_headers = {
                "Authorization": f"Bearer {first_auth.json()['access_token']}"
            }
            second_headers = {
                "Authorization": f"Bearer {second_auth.json()['access_token']}"
            }
            first_user_id = first_auth.json()["user"]["id"]
            second_user_id = second_auth.json()["user"]["id"]

            first_created = client.post(
                "/memories",
                headers=first_headers,
                json={
                    "title": "First user's note",
                    "content": "Retryable first user's memory.",
                    "category": "work",
                },
            )
            second_created = client.post(
                "/memories",
                headers=second_headers,
                json={
                    "title": "Second user's note",
                    "content": "Second user's private memory.",
                    "category": "work",
                },
            )
            assert first_created.status_code == 201
            assert second_created.status_code == 201
            first_id = first_created.json()["id"]
            second_id = second_created.json()["id"]

            with session_factory() as session:
                first_job = session.get(
                    MemoryEmbedding,
                    (first_id, "openai", "text-embedding-3-small", 3),
                )
                second_job = session.get(
                    MemoryEmbedding,
                    (second_id, "openai", "text-embedding-3-small", 3),
                )
                assert first_job is not None and first_job.status == "pending"
                assert second_job is not None and second_job.status == "pending"

            assert asyncio.run(process_memory_embedding()) is True
            with session_factory() as session:
                first_job = session.get(
                    MemoryEmbedding,
                    (first_id, "openai", "text-embedding-3-small", 3),
                )
                assert first_job is not None and first_job.status == "failed"
                assert first_job.next_retry_at is not None
                failed_attempt = (
                    session.query(MemoryEmbeddingAttempt)
                    .filter_by(memory_id=first_id)
                    .one()
                )
                assert failed_attempt.provider_outcome == "failed"
                first_job.next_retry_at = datetime.now(UTC) - timedelta(seconds=1)
                session.commit()

            assert asyncio.run(process_memory_embedding()) is True
            assert asyncio.run(process_memory_embedding()) is True
            with session_factory() as session:
                first_job = session.get(
                    MemoryEmbedding,
                    (first_id, "openai", "text-embedding-3-small", 3),
                )
                second_job = session.get(
                    MemoryEmbedding,
                    (second_id, "openai", "text-embedding-3-small", 3),
                )
                assert first_job is not None and first_job.status == "completed"
                assert second_job is not None and second_job.status == "completed"
                assert first_job.vector == [1.0, 0.0, 0.0]
                assert second_job.vector == [1.0, 0.0, 0.0]
                vector_type = session.scalar(
                    text(
                        "SELECT pg_typeof(vector)::text FROM memory_embeddings "
                        "WHERE memory_id=:memory_id"
                    ),
                    {"memory_id": first_id},
                )
                assert vector_type.endswith("vector")
                successful_attempts = (
                    session.query(MemoryEmbeddingAttempt)
                    .filter_by(memory_id=first_id, provider_outcome="succeeded")
                    .all()
                )
                assert len(successful_attempts) == 1
                assert successful_attempts[0].indexing_outcome == "indexed"
                assert successful_attempts[0].input_tokens == 7

            failed_query = client.post(
                "/memories/search",
                headers=first_headers,
                json={"query": "Retryable semantic query", "limit": 10},
            )
            assert failed_query.status_code == 502

            first_search = client.post(
                "/memories/search",
                headers=first_headers,
                json={"query": "similar memory", "limit": 10},
            )
            assert first_search.status_code == 200
            assert [item["id"] for item in first_search.json()] == [first_id]

            changed = client.patch(
                f"/memories/{first_id}",
                headers=first_headers,
                json={"content": "Concurrent source version one."},
            )
            assert changed.status_code == 200
            with session_factory() as session:
                stale_job = session.get(
                    MemoryEmbedding,
                    (first_id, "openai", "text-embedding-3-small", 3),
                )
                assert stale_job is not None and stale_job.status == "pending"
                previous_vector = list(stale_job.vector)
                previous_indexed_fingerprint = stale_job.indexed_source_fingerprint
                concurrent_fingerprint = stale_job.source_fingerprint

            with ThreadPoolExecutor(max_workers=1) as pool:
                stale_worker = pool.submit(
                    lambda: asyncio.run(process_memory_embedding())
                )
                assert provider_started.wait(timeout=10)
                newest = client.patch(
                    f"/memories/{first_id}",
                    headers=first_headers,
                    json={"content": "Concurrent source version two."},
                )
                assert newest.status_code == 200
                allow_provider_response.set()
                assert stale_worker.result(timeout=15) is True

            with session_factory() as session:
                stale_job = session.get(
                    MemoryEmbedding,
                    (first_id, "openai", "text-embedding-3-small", 3),
                )
                assert stale_job is not None and stale_job.status == "pending"
                assert stale_job.claim_token is None
                assert stale_job.vector == previous_vector
                indexed_fingerprint = stale_job.indexed_source_fingerprint
                assert indexed_fingerprint == previous_indexed_fingerprint
                stale_attempt = (
                    session.query(MemoryEmbeddingAttempt)
                    .filter_by(
                        memory_id=first_id,
                        source_fingerprint=concurrent_fingerprint,
                    )
                    .one()
                )
                assert stale_attempt.provider_outcome == "succeeded"
                assert stale_attempt.indexing_outcome == "stale"

            stale_search = client.post(
                "/memories/search",
                headers=first_headers,
                json={"query": "similar memory", "limit": 10},
            )
            assert stale_search.status_code == 200
            assert stale_search.json() == []

            assert asyncio.run(process_memory_embedding()) is True
            refreshed_search = client.post(
                "/memories/search",
                headers=first_headers,
                json={"query": "similar memory", "limit": 10},
            )
            assert refreshed_search.status_code == 200
            assert [item["id"] for item in refreshed_search.json()] == [first_id]

            other_user_search = client.post(
                "/memories/search",
                headers=second_headers,
                json={"query": "similar memory", "limit": 10},
            )
            assert other_user_search.status_code == 200
            assert [item["id"] for item in other_user_search.json()] == [second_id]

            with session_factory() as session:
                query_attempts = session.query(QueryEmbeddingAttempt).all()
                assert query_attempts
                assert all(
                    attempt.user_id in {first_user_id, second_user_id}
                    for attempt in query_attempts
                )
                assert any(
                    attempt.user_id == first_user_id
                    and attempt.provider_outcome == "failed"
                    for attempt in query_attempts
                )
                assert any(
                    attempt.user_id == first_user_id
                    and attempt.provider_outcome == "succeeded"
                    for attempt in query_attempts
                )
                assert any(
                    attempt.user_id == second_user_id
                    and attempt.provider_outcome == "succeeded"
                    for attempt in query_attempts
                )
                query_audit_columns = set(
                    QueryEmbeddingAttempt.__table__.columns.keys()
                )
                assert not query_audit_columns.intersection(
                    {"query_text", "embedding", "embedding_vector", "vector"}
                )

                usage_windows = session.query(QueryEmbeddingUsageWindow).all()
                assert {window.user_id for window in usage_windows} == {
                    first_user_id,
                    second_user_id,
                }
                assert all(window.request_count > 0 for window in usage_windows)

                audited_ids = [
                    item.id
                    for item in session.query(MemoryEmbeddingAttempt)
                    .filter_by(memory_id=first_id)
                    .all()
                ]
                assert audited_ids

            deleted = client.delete(f"/memories/{first_id}", headers=first_headers)
            assert deleted.status_code == 204
            with session_factory() as session:
                retained_attempts = (
                    session.query(MemoryEmbeddingAttempt)
                    .filter(MemoryEmbeddingAttempt.id.in_(audited_ids))
                    .all()
                )
                assert len(retained_attempts) == len(audited_ids)
                assert all(attempt.memory_id is None for attempt in retained_attempts)
                assert (
                    session.get(
                        MemoryEmbedding,
                        (first_id, "openai", "text-embedding-3-small", 3),
                    )
                    is None
                )
    finally:
        allow_provider_response.set()
        app.dependency_overrides.clear()
        app.dependency_overrides.update(previous_overrides)
        engine.dispose()


def _seed_expired_embedding_attempt(engine, attempt_count: int):
    now = datetime.now(UTC)
    token = str(uuid4())
    with Session(engine) as session:
        memory = Memory(
            title="Concurrent embedding audit",
            content="Late provider responses must remain auditable.",
            category="work",
            is_favorite=False,
            user_id="user-1",
        )
        session.add(memory)
        session.flush()
        source = build_embedding_input(memory.title, memory.content, None)
        session.add(
            MemoryEmbedding(
                memory_id=memory.id,
                provider="openai",
                model="text-embedding-3-small",
                dimensions=3,
                status="processing",
                input_version=EMBEDDING_INPUT_VERSION,
                source_fingerprint=source.source_fingerprint,
                desired_metadata_json={},
                attempt_count=attempt_count,
                claim_token=token,
                lease_expires_at=now - timedelta(seconds=5),
            )
        )
        session.add(
            MemoryEmbeddingAttempt(
                memory_id=memory.id,
                claim_token=token,
                attempt_number=attempt_count,
                provider="openai",
                requested_model="text-embedding-3-small",
                dimensions=3,
                source_fingerprint=source.source_fingerprint,
                input_version=EMBEDDING_INPUT_VERSION,
                provider_outcome="started",
                indexing_outcome="pending",
                started_at=now - timedelta(minutes=2),
            )
        )
        session.commit()
        claim = EmbeddingClaim(
            memory_id=memory.id,
            provider="openai",
            model="text-embedding-3-small",
            dimensions=3,
            claim_token=token,
            attempt_count=attempt_count,
            input_version=EMBEDDING_INPUT_VERSION,
            source_fingerprint=source.source_fingerprint,
            input_text=source.text,
        )
    return claim


def test_postgres_concurrent_provider_result_and_final_lease_maintenance(
    postgres_schema, monkeypatch
):
    scoped_url, _schema = postgres_schema
    monkeypatch.setattr(settings, "embedding_provider", "openai")
    monkeypatch.setattr(settings, "openai_embedding_model", "text-embedding-3-small")
    monkeypatch.setattr(settings, "openai_embedding_dimensions", 3)
    engine = _postgres_vector_engine(scoped_url)
    Base.metadata.create_all(engine)
    claim = _seed_expired_embedding_attempt(engine, attempt_count=3)
    result = SimpleNamespace(
        model="text-embedding-3-small",
        dimensions=3,
        input_tokens=42,
        total_tokens=42,
        request_id="req-concurrent-result",
    )
    gate = Barrier(2)
    now = datetime.now(UTC)

    def persist_result():
        with Session(engine) as session:
            gate.wait(timeout=5)
            return MemoryEmbeddingRepository(session).record_provider_result(
                claim, result
            )

    def maintain_lease():
        with Session(engine) as session:
            gate.wait(timeout=5)
            return MemoryEmbeddingRepository(session).fail_expired_final_attempts(now)

    with ThreadPoolExecutor(max_workers=2) as pool:
        persisted, expired_count = list(
            pool.map(lambda fn: fn(), (persist_result, maintain_lease))
        )

    assert persisted is True
    assert expired_count == 1
    with Session(engine) as session:
        attempt = (
            session.query(MemoryEmbeddingAttempt)
            .filter_by(claim_token=claim.claim_token)
            .one()
        )
        row = session.get(
            MemoryEmbedding,
            (claim.memory_id, claim.provider, claim.model, claim.dimensions),
        )
        assert attempt.provider_outcome == "succeeded"
        assert attempt.indexing_outcome == "unknown"
        assert attempt.input_tokens == attempt.total_tokens == 42
        assert attempt.request_id == "req-concurrent-result"
        assert row is not None and row.status == "failed" and row.vector is None
    engine.dispose()


def test_postgres_concurrent_provider_result_and_lease_reclaim(
    postgres_schema, monkeypatch
):
    scoped_url, _schema = postgres_schema
    monkeypatch.setattr(settings, "embedding_provider", "openai")
    monkeypatch.setattr(settings, "openai_embedding_model", "text-embedding-3-small")
    monkeypatch.setattr(settings, "openai_embedding_dimensions", 3)
    engine = _postgres_vector_engine(scoped_url)
    Base.metadata.create_all(engine)
    old_claim = _seed_expired_embedding_attempt(engine, attempt_count=1)
    result = SimpleNamespace(
        model="text-embedding-3-small",
        dimensions=3,
        input_tokens=43,
        total_tokens=43,
        request_id="req-reclaimed-result",
    )
    gate = Barrier(2)

    def persist_result():
        with Session(engine) as session:
            gate.wait(timeout=5)
            return MemoryEmbeddingRepository(session).record_provider_result(
                old_claim, result
            )

    def reclaim_lease():
        with Session(engine) as session:
            gate.wait(timeout=5)
            return MemoryEmbeddingRepository(session).claim()

    with ThreadPoolExecutor(max_workers=2) as pool:
        result_future = pool.submit(persist_result)
        reclaim_future = pool.submit(reclaim_lease)
        persisted = result_future.result()
        new_claim = reclaim_future.result()

    assert persisted is True
    assert new_claim is not None
    assert new_claim.claim_token != old_claim.claim_token
    with Session(engine) as session:
        old_attempt = (
            session.query(MemoryEmbeddingAttempt)
            .filter_by(claim_token=old_claim.claim_token)
            .one()
        )
        row = session.get(
            MemoryEmbedding,
            (old_claim.memory_id, old_claim.provider, old_claim.model, 3),
        )
        assert old_attempt.provider_outcome == "succeeded"
        assert old_attempt.indexing_outcome == "unknown"
        assert old_attempt.input_tokens == 43
        assert old_attempt.request_id == "req-reclaimed-result"
        assert row is not None and row.status == "processing"
        assert row.claim_token == new_claim.claim_token
        assert row.vector is None

        assert not MemoryEmbeddingRepository(session).complete(
            old_claim,
            [1.0, 0.0, 0.0],
            "openai",
            "text-embedding-3-small",
            3,
        )
        session.expire_all()
        assert row.vector is None
        assert row.claim_token == new_claim.claim_token
    engine.dispose()


def test_postgres_memory_delete_cascades_embedding_strategies(
    postgres_schema, monkeypatch
):
    scoped_url, _schema = postgres_schema
    monkeypatch.setattr(settings, "embedding_provider", "openai")
    monkeypatch.setattr(settings, "openai_embedding_model", "text-embedding-3-small")
    monkeypatch.setattr(settings, "openai_embedding_dimensions", 3)
    engine = create_engine(scoped_url)
    with engine.begin() as connection:
        connection.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))
    Base.metadata.create_all(engine)

    with Session(engine) as session:
        memory = Memory(
            title="Cascade embedding",
            content="Embedding rows must follow memory deletion.",
            category="work",
            is_favorite=False,
            user_id="user-1",
        )
        session.add(memory)
        session.flush()
        memory_id = memory.id
        assert MemoryEmbeddingRepository(session).enqueue_for_memory(memory_id)
        session.commit()

        count_before = session.scalar(
            text("SELECT count(*) FROM memory_embeddings WHERE memory_id=:memory_id"),
            {"memory_id": memory_id},
        )
        assert count_before == 1
        session.execute(delete(Memory).where(Memory.id == memory_id))
        session.commit()

        count_after = session.scalar(
            text("SELECT count(*) FROM memory_embeddings WHERE memory_id=:memory_id"),
            {"memory_id": memory_id},
        )
        assert count_after == 0

    engine.dispose()


def test_postgres_embedding_backfill_is_idempotent_across_keyset_batches(
    postgres_schema, monkeypatch
):
    scoped_url, _schema = postgres_schema
    monkeypatch.setattr(settings, "embedding_provider", "openai")
    monkeypatch.setattr(settings, "openai_embedding_model", "text-embedding-3-small")
    monkeypatch.setattr(settings, "openai_embedding_dimensions", 3)
    engine = create_engine(scoped_url)
    with engine.begin() as connection:
        connection.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))
    Base.metadata.create_all(engine)
    session_factory = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)

    with Session(engine) as session:
        for index in range(3):
            session.add(
                Memory(
                    title=f"Backfill integration {index}",
                    content="PostgreSQL backfill should be idempotent.",
                    category="work",
                    is_favorite=False,
                    user_id="user-1",
                )
            )
        session.commit()

    first = run_backfill(
        BackfillOptions(batch_size=2), session_factory, lambda _line: None
    )
    assert first.total_scanned == 3
    assert first.newly_queued == 3
    assert first.last_processed_id == first.high_water_id

    repeated = run_backfill(
        BackfillOptions(batch_size=2), session_factory, lambda _line: None
    )
    assert repeated.total_scanned == 3
    assert repeated.newly_queued == 0
    assert repeated.already_queued == 3
    with Session(engine) as session:
        assert session.query(MemoryEmbedding).count() == 3
    engine.dispose()


def test_postgres_similarity_search_orders_results_and_filters_user_before_limit(
    postgres_schema,
):
    scoped_url, _schema = postgres_schema
    engine = _postgres_vector_engine(scoped_url)
    Base.metadata.create_all(engine)

    def add_indexed_memory(session, memory_id, user_id, vector):
        memory = Memory(
            id=memory_id,
            title=memory_id,
            content="PostgreSQL similarity fixture",
            category="work",
            is_favorite=False,
            user_id=user_id,
        )
        session.add(memory)
        session.flush()
        fingerprint = "a" * 64
        session.add(
            MemoryEmbedding(
                memory_id=memory_id,
                provider="openai",
                model="text-embedding-3-small",
                dimensions=3,
                status="completed",
                input_version=EMBEDDING_INPUT_VERSION,
                source_fingerprint=fingerprint,
                indexed_source_fingerprint=fingerprint,
                indexed_input_version=EMBEDDING_INPUT_VERSION,
                indexed_provider="openai",
                indexed_model="text-embedding-3-small",
                vector=vector,
                desired_metadata_json={},
                indexed_metadata_json={},
            )
        )

    try:
        with Session(engine) as session:
            add_indexed_memory(
                session,
                "00000000-0000-0000-0000-000000000001",
                "other-user",
                [1.0, 0.0, 0.0],
            )
            add_indexed_memory(
                session,
                "10000000-0000-0000-0000-000000000001",
                "user-1",
                [1.0, 0.0, 0.0],
            )
            add_indexed_memory(
                session,
                "10000000-0000-0000-0000-000000000004",
                "user-1",
                [1.0, 0.0, 0.0],
            )
            add_indexed_memory(
                session,
                "10000000-0000-0000-0000-000000000002",
                "user-1",
                [0.8, 0.6, 0.0],
            )
            session.commit()

        with Session(engine) as session:
            hits = MemorySimilarityRepository(session).search_by_vector(
                [1.0, 0.0, 0.0],
                user_id="user-1",
                provider="openai",
                model="text-embedding-3-small",
                dimensions=3,
                top_k=3,
            )

        assert [hit.memory.id for hit in hits] == [
            "10000000-0000-0000-0000-000000000001",
            "10000000-0000-0000-0000-000000000004",
            "10000000-0000-0000-0000-000000000002",
        ]
        assert [hit.similarity for hit in hits] == pytest.approx([1.0, 1.0, 0.8])
        assert all(hit.memory.user_id == "user-1" for hit in hits)
    finally:
        engine.dispose()


def test_postgres_similarity_filters_effective_metadata_and_excludes_stale_rows(
    postgres_schema,
):
    scoped_url, _schema = postgres_schema
    engine = _postgres_vector_engine(scoped_url)
    Base.metadata.create_all(engine)

    def add_memory_embedding(
        session,
        memory_id,
        *,
        status="completed",
        input_version=EMBEDDING_INPUT_VERSION,
        indexed_input_version=None,
        indexed_fingerprint=None,
        metadata=None,
        provider="openai",
        model="text-embedding-3-small",
        dimensions=3,
        vector=None,
    ):
        session.add(
            Memory(
                id=memory_id,
                title=memory_id,
                content="Metadata filter fixture",
                category="work",
                is_favorite=False,
                user_id="user-1",
            )
        )
        session.flush()
        fingerprint = "b" * 64
        session.add(
            MemoryEmbedding(
                memory_id=memory_id,
                provider=provider,
                model=model,
                dimensions=dimensions,
                status=status,
                input_version=input_version,
                source_fingerprint=fingerprint,
                indexed_source_fingerprint=indexed_fingerprint or fingerprint,
                indexed_input_version=indexed_input_version or input_version,
                indexed_provider=provider,
                indexed_model=model,
                vector=[1.0, 0.0, 0.0] if vector is None else vector,
                desired_metadata_json=metadata or {},
                indexed_metadata_json=metadata or {},
            )
        )

    try:
        with Session(engine) as session:
            add_memory_embedding(
                session,
                "20000000-0000-0000-0000-000000000001",
                metadata={
                    "category": "technology",
                    "tags": ["python", "database"],
                    "entities": [
                        {"name": "Python", "entity_type": "technology"},
                        {"name": "Rust", "entity_type": "technology"},
                    ],
                    "importance": 4,
                },
            )
            add_memory_embedding(
                session,
                "20000000-0000-0000-0000-000000000002",
                metadata={
                    "category": "technology",
                    "tags": ["python", "database"],
                    "entities": [{"name": "Go", "entity_type": "technology"}],
                    "importance": 5,
                },
            )
            add_memory_embedding(
                session,
                "20000000-0000-0000-0000-000000000003",
                metadata={
                    "category": "technology",
                    "tags": ["python"],
                    "entities": [{"name": "Rust", "entity_type": "technology"}],
                    "importance": 5,
                },
            )
            add_memory_embedding(
                session,
                "20000000-0000-0000-0000-000000000004",
                metadata={
                    "category": "technology",
                    "tags": ["python", "database"],
                    "entities": [{"name": "Java", "entity_type": "technology"}],
                    "importance": 5,
                },
            )
            add_memory_embedding(
                session,
                "20000000-0000-0000-0000-000000000005",
                status="pending",
                metadata={
                    "category": "technology",
                    "tags": ["python", "database"],
                    "entities": [{"name": "Rust", "entity_type": "technology"}],
                    "importance": 5,
                },
            )
            add_memory_embedding(
                session,
                "20000000-0000-0000-0000-000000000006",
                status="failed",
                input_version="memory-v0",
                indexed_input_version="memory-v0",
                metadata={
                    "category": "technology",
                    "tags": ["python", "database"],
                    "entities": [{"name": "Rust", "entity_type": "technology"}],
                    "importance": 5,
                },
            )
            add_memory_embedding(
                session,
                "20000000-0000-0000-0000-000000000007",
                status="failed",
                indexed_fingerprint="c" * 64,
                metadata={
                    "category": "technology",
                    "tags": ["python", "database"],
                    "entities": [{"name": "Rust", "entity_type": "technology"}],
                    "importance": 5,
                },
            )
            add_memory_embedding(
                session,
                "20000000-0000-0000-0000-000000000008",
                model="text-embedding-3-large",
                metadata={
                    "category": "technology",
                    "tags": ["python", "database"],
                    "entities": [{"name": "Rust", "entity_type": "technology"}],
                    "importance": 5,
                },
            )
            add_memory_embedding(
                session,
                "20000000-0000-0000-0000-000000000009",
                dimensions=2,
                vector=[1.0, 0.0],
                metadata={
                    "category": "technology",
                    "tags": ["python", "database"],
                    "entities": [{"name": "Rust", "entity_type": "technology"}],
                    "importance": 5,
                },
            )
            session.commit()

        with Session(engine) as session:
            hits = MemorySimilarityRepository(session).search_by_vector(
                [1.0, 0.0, 0.0],
                user_id="user-1",
                provider="openai",
                model="text-embedding-3-small",
                dimensions=3,
                top_k=5,
                category="technology",
                tags=["python", "database"],
                entities=["Rust", "Go"],
                min_importance=4,
            )
            no_hits = MemorySimilarityRepository(session).search_by_vector(
                [1.0, 0.0, 0.0],
                user_id="user-with-no-memories",
                provider="openai",
                model="text-embedding-3-small",
                dimensions=3,
            )

        assert [hit.memory.id for hit in hits] == [
            "20000000-0000-0000-0000-000000000001",
            "20000000-0000-0000-0000-000000000002",
        ]
        assert [hit.similarity for hit in hits] == pytest.approx([1.0, 1.0])
        assert no_hits == []
    finally:
        engine.dispose()
