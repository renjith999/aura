import asyncio
from datetime import UTC, datetime, timedelta

import pytest
from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker

from app.core.config import settings
from app.models.base import Base
from app.models.memory import Memory
from app.models.memory_embedding import MemoryEmbedding
from app.models.memory_embedding_attempt import MemoryEmbeddingAttempt
from app.models.memory_enrichment import MemoryEnrichment
from app.models.memory_enrichment_override import MemoryEnrichmentOverride
from app.repositories.memory_embedding_repository import (
    MemoryEmbeddingRepository,
)
from app.services import memory_embedding_tasks as tasks
from app.services.embedding_input import build_embedding_input
from app.services.embedding_service import EmbeddingProviderError, EmbeddingResult


@pytest.fixture
def embedding_task_session_factory(tmp_path, monkeypatch):
    engine = create_engine(
        f"sqlite:///{tmp_path / 'memory-embedding-tasks.db'}",
        connect_args={"check_same_thread": False},
    )
    event.listen(
        engine,
        "connect",
        lambda connection, _record: connection.execute("PRAGMA foreign_keys=ON"),
    )
    Base.metadata.create_all(engine)
    session_factory = sessionmaker(
        bind=engine,
        autoflush=False,
        expire_on_commit=False,
    )
    monkeypatch.setattr(tasks, "SessionLocal", session_factory)
    monkeypatch.setattr(settings, "embedding_provider", "openai")
    monkeypatch.setattr(settings, "openai_embedding_model", "text-embedding-3-small")
    monkeypatch.setattr(settings, "openai_embedding_dimensions", 3)
    try:
        yield session_factory
    finally:
        Base.metadata.drop_all(engine)
        engine.dispose()


def create_embedding_job(
    session_factory,
    *,
    enrichment_status=None,
    enrichment_summary=None,
    manual_summary=None,
):
    with session_factory() as session:
        memory = Memory(
            title="Worker test title",
            content="Original memory content stays unchanged.",
            category="work",
            is_favorite=False,
            user_id="user-1",
        )
        session.add(memory)
        session.flush()
        memory_id = memory.id

        if enrichment_status is not None:
            session.add(
                MemoryEnrichment(
                    memory_id=memory_id,
                    summary=enrichment_summary,
                    category=None,
                    memory_type=None,
                    tags=[],
                    entities=[],
                    importance=None,
                    schema_version="1",
                    prompt_version="1",
                    model="test",
                    source_content_hash="a" * 64,
                    status=enrichment_status,
                )
            )
        if manual_summary is not None:
            session.add(
                MemoryEnrichmentOverride(
                    memory_id=memory_id,
                    overrides={"summary": manual_summary},
                )
            )

        session.flush()
        assert MemoryEmbeddingRepository(session).enqueue_for_memory(memory_id)
        session.commit()
        return memory_id


def install_embedding_service(monkeypatch, *, failure=None, close_failure=None):
    captured = {"inputs": [], "close_calls": 0}

    class FakeEmbeddingService:
        async def embed(self, text):
            captured["inputs"].append(text)
            if failure is not None:
                raise failure
            return EmbeddingResult(
                vector=[0.1, 0.2, 0.3],
                provider="openai",
                model="text-embedding-3-small",
                dimensions=3,
            )

        async def aclose(self):
            captured["close_calls"] += 1
            if close_failure is not None:
                raise close_failure

    monkeypatch.setattr(tasks, "EmbeddingService", FakeEmbeddingService)
    return captured


@pytest.mark.asyncio
@pytest.mark.parametrize(
    ("enrichment_status", "ai_summary", "manual_summary", "expected_summary"),
    [
        (None, None, None, None),
        ("pending", "AI pending summary", None, None),
        ("failed", "AI failed summary", None, None),
        ("completed", "AI completed summary", None, "AI completed summary"),
        ("pending", "AI pending summary", "Manual summary", "Manual summary"),
        ("completed", "AI completed summary", "Manual summary", "Manual summary"),
        ("failed", "AI failed summary", "Manual summary", "Manual summary"),
    ],
)
async def test_worker_uses_effective_enrichment_fallback_and_persists_result(
    embedding_task_session_factory,
    monkeypatch,
    enrichment_status,
    ai_summary,
    manual_summary,
    expected_summary,
):
    memory_id = create_embedding_job(
        embedding_task_session_factory,
        enrichment_status=enrichment_status,
        enrichment_summary=ai_summary,
        manual_summary=manual_summary,
    )
    captured = install_embedding_service(monkeypatch)

    assert await tasks.process_memory_embedding()

    expected_input = build_embedding_input(
        "Worker test title",
        "Original memory content stays unchanged.",
        expected_summary,
    )
    assert captured["inputs"] == [expected_input.text]
    assert captured["close_calls"] == 1
    with embedding_task_session_factory() as session:
        record = session.get(
            MemoryEmbedding,
            (memory_id, "openai", "text-embedding-3-small", 3),
        )
        memory = session.get(Memory, memory_id)
        assert record is not None and record.status == "completed"
        assert record.vector == [0.1, 0.2, 0.3]
        assert record.indexed_source_fingerprint == expected_input.source_fingerprint
        assert memory is not None
        assert memory.content == "Original memory content stays unchanged."


@pytest.mark.asyncio
async def test_provider_failure_is_persisted_without_changing_memory_or_masking_error(
    embedding_task_session_factory,
    monkeypatch,
    caplog,
):
    memory_id = create_embedding_job(embedding_task_session_factory)
    captured = install_embedding_service(
        monkeypatch,
        failure=EmbeddingProviderError(
            "provider unavailable; private source and api-secret",
            retryable=True,
            request_id="req-provider-failure",
        ),
        close_failure=RuntimeError("client close failed"),
    )

    assert await tasks.process_memory_embedding()

    assert captured["close_calls"] == 1
    with embedding_task_session_factory() as session:
        record = session.get(
            MemoryEmbedding,
            (memory_id, "openai", "text-embedding-3-small", 3),
        )
        memory = session.get(Memory, memory_id)
        assert record is not None and record.status == "failed"
        assert record.last_error == "EmbeddingProviderError"
        assert record.next_retry_at is not None
        attempt = (
            session.query(MemoryEmbeddingAttempt).filter_by(memory_id=memory_id).one()
        )
        assert attempt.provider_outcome == "failed"
        assert attempt.request_id == "req-provider-failure"
        assert attempt.input_tokens is None
        assert attempt.total_tokens is None
        assert attempt.estimated_cost is None
        assert memory is not None
        assert memory.content == "Original memory content stays unchanged."
    assert "private source" not in caplog.text
    assert "api-secret" not in caplog.text


@pytest.mark.asyncio
async def test_attempt_records_usage_cost_snapshot_and_never_source_text(
    embedding_task_session_factory, monkeypatch
):
    from decimal import Decimal

    from app.core.config import OpenAIEmbeddingPricing

    memory_id = create_embedding_job(embedding_task_session_factory)
    monkeypatch.setattr(
        settings,
        "openai_embedding_model_pricing",
        {"text-embedding-3-small": OpenAIEmbeddingPricing(input_per_million="1.25")},
    )
    monkeypatch.setattr(settings, "openai_embedding_pricing_version", "embed-v7")

    class SuccessfulService:
        async def embed(self, text):
            assert "Original memory content stays unchanged." in text
            return EmbeddingResult(
                vector=[0.1, 0.2, 0.3],
                provider="openai",
                model="text-embedding-3-small",
                dimensions=3,
                input_tokens=800,
                total_tokens=800,
                request_id="req-usage-test",
            )

        async def aclose(self):
            pass

    monkeypatch.setattr(tasks, "EmbeddingService", SuccessfulService)
    assert await tasks.process_memory_embedding()

    with embedding_task_session_factory() as session:
        attempt = (
            session.query(MemoryEmbeddingAttempt).filter_by(memory_id=memory_id).one()
        )
        assert attempt.provider_outcome == "succeeded"
        assert attempt.indexing_outcome == "indexed"
        assert attempt.input_tokens == attempt.total_tokens == 800
        assert attempt.request_id == "req-usage-test"
        assert attempt.pricing_version == "embed-v7"
        assert attempt.input_rate_per_million == Decimal("1.25")
        assert attempt.estimated_cost == Decimal("0.001000000000")
        assert attempt.actual_billed_cost is None
        assert not hasattr(attempt, "source_text")
        assert "Original memory content" not in repr(attempt)


@pytest.mark.asyncio
async def test_local_embedding_attempt_has_not_applicable_usage_and_null_cost(
    embedding_task_session_factory, monkeypatch
):
    monkeypatch.setattr(settings, "embedding_provider", "sentence-transformers")
    monkeypatch.setattr(settings, "sentence_transformers_model", "local-test")
    monkeypatch.setattr(settings, "sentence_transformers_dimensions", 3)
    memory_id = create_embedding_job(embedding_task_session_factory)

    class LocalService:
        async def embed(self, _text):
            return EmbeddingResult(
                vector=[0.1, 0.2, 0.3],
                provider="sentence-transformers",
                model="local-test",
                dimensions=3,
            )

        async def aclose(self):
            pass

    monkeypatch.setattr(tasks, "EmbeddingService", LocalService)
    assert await tasks.process_memory_embedding()
    with embedding_task_session_factory() as session:
        attempt = (
            session.query(MemoryEmbeddingAttempt).filter_by(memory_id=memory_id).one()
        )
        assert attempt.provider_outcome == "succeeded"
        assert attempt.input_tokens is None
        assert attempt.total_tokens is None
        assert attempt.estimated_cost is None
        assert attempt.pricing_version is None


@pytest.mark.asyncio
async def test_provider_success_with_invalid_vector_keeps_usage_but_fails_indexing(
    embedding_task_session_factory, monkeypatch
):
    from decimal import Decimal

    from app.core.config import OpenAIEmbeddingPricing

    memory_id = create_embedding_job(embedding_task_session_factory)
    monkeypatch.setattr(
        settings,
        "openai_embedding_model_pricing",
        {"text-embedding-3-small": OpenAIEmbeddingPricing(input_per_million="2")},
    )
    monkeypatch.setattr(settings, "openai_embedding_pricing_version", "rates-v3")

    class InvalidVectorService:
        async def embed(self, _text):
            raise EmbeddingProviderError(
                "invalid vector",
                provider_succeeded=True,
                returned_model="text-embedding-3-small",
                input_tokens=500,
                total_tokens=500,
                dimensions=3,
                request_id="req-invalid-vector",
            )

        async def aclose(self):
            pass

    monkeypatch.setattr(tasks, "EmbeddingService", InvalidVectorService)
    assert await tasks.process_memory_embedding()

    with embedding_task_session_factory() as session:
        attempt = (
            session.query(MemoryEmbeddingAttempt).filter_by(memory_id=memory_id).one()
        )
        assert attempt.provider_outcome == "succeeded"
        assert attempt.indexing_outcome == "failed"
        assert attempt.input_tokens == attempt.total_tokens == 500
        assert attempt.request_id == "req-invalid-vector"
        assert attempt.pricing_version == "rates-v3"
        assert attempt.estimated_cost == Decimal("0.001000000000")


@pytest.mark.asyncio
@pytest.mark.parametrize("lease_action", ["reclaim", "final_maintenance"])
async def test_late_provider_response_updates_audit_without_restoring_claim(
    embedding_task_session_factory, monkeypatch, lease_action
):
    memory_id = create_embedding_job(embedding_task_session_factory)
    late_claim = None

    class DelayedResponseService:
        async def embed(self, _text):
            nonlocal late_claim
            with embedding_task_session_factory() as session:
                row = session.get(
                    MemoryEmbedding,
                    (memory_id, "openai", "text-embedding-3-small", 3),
                )
                assert row is not None
                if lease_action == "final_maintenance":
                    row.attempt_count = 3
                row.lease_expires_at = datetime.now(UTC) - timedelta(seconds=1)
                session.commit()

            with embedding_task_session_factory() as session:
                repository = MemoryEmbeddingRepository(session)
                if lease_action == "reclaim":
                    late_claim = repository.claim()
                    assert late_claim is not None
                else:
                    assert repository.fail_expired_final_attempts() == 1

            return EmbeddingResult(
                vector=[0.1, 0.2, 0.3],
                provider="openai",
                model="text-embedding-3-small",
                dimensions=3,
                input_tokens=15,
                total_tokens=15,
                request_id="req-late-response",
            )

        async def aclose(self):
            pass

    monkeypatch.setattr(tasks, "EmbeddingService", DelayedResponseService)
    assert await tasks.process_memory_embedding()

    with embedding_task_session_factory() as session:
        row = session.get(
            MemoryEmbedding,
            (memory_id, "openai", "text-embedding-3-small", 3),
        )
        attempts = (
            session.query(MemoryEmbeddingAttempt)
            .filter_by(memory_id=memory_id)
            .order_by(MemoryEmbeddingAttempt.attempt_number)
            .all()
        )
        old_attempt = attempts[0]
        assert old_attempt.provider_outcome == "succeeded"
        assert old_attempt.input_tokens == old_attempt.total_tokens == 15
        assert old_attempt.request_id == "req-late-response"
        assert old_attempt.indexing_outcome == "unknown"
        assert row is not None and row.vector is None
        if lease_action == "reclaim":
            assert row.status == "processing"
            assert row.claim_token == late_claim.claim_token
            assert len(attempts) == 2
        else:
            assert row.status == "failed"
            assert row.claim_token is None


@pytest.mark.asyncio
async def test_retry_job_survives_worker_invocations_and_uses_persisted_schedule(
    embedding_task_session_factory,
    monkeypatch,
):
    memory_id = create_embedding_job(embedding_task_session_factory)
    captured = install_embedding_service(
        monkeypatch,
        failure=EmbeddingProviderError("temporary provider error", retryable=True),
    )

    assert await tasks.process_memory_embedding()
    assert captured["close_calls"] == 1
    assert not await tasks.process_memory_embedding()
    assert len(captured["inputs"]) == 1
    with embedding_task_session_factory() as session:
        record = session.get(
            MemoryEmbedding,
            (memory_id, "openai", "text-embedding-3-small", 3),
        )
        assert record is not None and record.status == "failed"
        assert record.next_retry_at is not None
        record.next_retry_at = datetime.now(UTC) - timedelta(seconds=1)
        session.commit()

    captured = install_embedding_service(monkeypatch)
    assert await tasks.process_memory_embedding()
    assert captured["close_calls"] == 1
    with embedding_task_session_factory() as session:
        record = session.get(
            MemoryEmbedding,
            (memory_id, "openai", "text-embedding-3-small", 3),
        )
        assert record is not None and record.status == "completed"
        assert record.attempt_count == 2
        attempts = (
            session.query(MemoryEmbeddingAttempt)
            .filter_by(memory_id=memory_id)
            .order_by(MemoryEmbeddingAttempt.attempt_number)
            .all()
        )
        assert attempts[0].provider_outcome == "failed"
        assert attempts[0].indexing_outcome == "failed"
        assert attempts[0].input_tokens is None
        assert attempts[1].indexing_outcome == "indexed"


def test_attempt_audit_survives_memory_deletion(embedding_task_session_factory):
    memory_id = create_embedding_job(embedding_task_session_factory)
    with embedding_task_session_factory() as session:
        claim = MemoryEmbeddingRepository(session).claim()
        assert claim is not None and claim.memory_id == memory_id
    with embedding_task_session_factory() as session:
        session.delete(session.get(Memory, memory_id))
        session.commit()
    with embedding_task_session_factory() as session:
        attempt = session.query(MemoryEmbeddingAttempt).one()
        assert attempt.memory_id is None
        assert attempt.claim_token == claim.claim_token


@pytest.mark.asyncio
async def test_source_change_during_provider_call_discards_stale_worker_result(
    embedding_task_session_factory,
    monkeypatch,
):
    memory_id = create_embedding_job(embedding_task_session_factory)
    captured = {"close_calls": 0}

    class ChangingSourceEmbeddingService:
        async def embed(self, _text):
            with embedding_task_session_factory() as session:
                memory = session.get(Memory, memory_id)
                assert memory is not None
                memory.title = "Changed during provider call"
                session.commit()
            return EmbeddingResult(
                vector=[0.1, 0.2, 0.3],
                provider="openai",
                model="text-embedding-3-small",
                dimensions=3,
            )

        async def aclose(self):
            captured["close_calls"] += 1

    monkeypatch.setattr(tasks, "EmbeddingService", ChangingSourceEmbeddingService)
    assert await tasks.process_memory_embedding()

    assert captured["close_calls"] == 1
    expected_input = build_embedding_input(
        "Changed during provider call",
        "Original memory content stays unchanged.",
        None,
    )
    with embedding_task_session_factory() as session:
        record = session.get(
            MemoryEmbedding,
            (memory_id, "openai", "text-embedding-3-small", 3),
        )
        assert record is not None and record.status == "pending"
        assert record.source_fingerprint == expected_input.source_fingerprint
        assert record.vector is None


@pytest.mark.asyncio
@pytest.mark.parametrize("change_kind", ["manual_summary", "enrichment_summary"])
async def test_summary_change_during_provider_call_discards_stale_result(
    embedding_task_session_factory,
    monkeypatch,
    change_kind,
):
    memory_id = create_embedding_job(
        embedding_task_session_factory,
        enrichment_status="pending",
        enrichment_summary="Pending enrichment summary",
    )
    close_calls = []
    effective_summaries = []

    class ChangingSummaryEmbeddingService:
        async def embed(self, _text):
            with embedding_task_session_factory() as session:
                if change_kind == "manual_summary":
                    session.add(
                        MemoryEnrichmentOverride(
                            memory_id=memory_id,
                            overrides={"summary": "Manual summary during request"},
                        )
                    )
                    session.flush()
                    effective_summary = "Manual summary during request"
                else:
                    enrichment = session.get(MemoryEnrichment, memory_id)
                    assert enrichment is not None
                    enrichment.status = "completed"
                    enrichment.summary = "Completed summary during request"
                    effective_summary = "Completed summary during request"
                effective_summaries.append(effective_summary)

                assert MemoryEmbeddingRepository(session).enqueue_for_memory(memory_id)
                session.commit()

            return EmbeddingResult(
                vector=[0.1, 0.2, 0.3],
                provider="openai",
                model="text-embedding-3-small",
                dimensions=3,
            )

        async def aclose(self):
            close_calls.append(True)

    monkeypatch.setattr(tasks, "EmbeddingService", ChangingSummaryEmbeddingService)
    assert await tasks.process_memory_embedding()

    expected = build_embedding_input(
        "Worker test title",
        "Original memory content stays unchanged.",
        effective_summaries[0],
    )
    assert close_calls == [True]
    with embedding_task_session_factory() as session:
        record = session.get(
            MemoryEmbedding,
            (memory_id, "openai", "text-embedding-3-small", 3),
        )
        assert record is not None
        assert record.status == "pending"
        assert record.source_fingerprint == expected.source_fingerprint
        assert record.indexed_source_fingerprint is None
        assert record.vector is None


@pytest.mark.asyncio
async def test_cancellation_closes_client_and_expired_lease_is_reclaimed(
    embedding_task_session_factory,
    monkeypatch,
):
    memory_id = create_embedding_job(embedding_task_session_factory)
    started = asyncio.Event()
    closed = asyncio.Event()

    class BlockingEmbeddingService:
        async def embed(self, _text):
            started.set()
            await asyncio.Event().wait()

        async def aclose(self):
            closed.set()
            raise RuntimeError("client close failed")

    monkeypatch.setattr(tasks, "EmbeddingService", BlockingEmbeddingService)
    processing = asyncio.create_task(tasks.process_memory_embedding())
    await asyncio.wait_for(started.wait(), timeout=2)
    processing.cancel()
    with pytest.raises(asyncio.CancelledError):
        await processing

    assert closed.is_set()
    with embedding_task_session_factory() as session:
        record = session.get(
            MemoryEmbedding,
            (memory_id, "openai", "text-embedding-3-small", 3),
        )
        assert record is not None and record.status == "processing"
        assert record.lease_expires_at is not None
        record.lease_expires_at = datetime.now(UTC) - timedelta(seconds=1)
        session.commit()

    captured = install_embedding_service(monkeypatch)
    assert await tasks.process_memory_embedding()
    assert captured["close_calls"] == 1
    with embedding_task_session_factory() as session:
        record = session.get(
            MemoryEmbedding,
            (memory_id, "openai", "text-embedding-3-small", 3),
        )
        assert record is not None and record.status == "completed"
        assert record.attempt_count == 2
        attempts = (
            session.query(MemoryEmbeddingAttempt)
            .filter_by(memory_id=memory_id)
            .order_by(MemoryEmbeddingAttempt.attempt_number)
            .all()
        )
        assert attempts[0].provider_outcome == "unknown"
        assert attempts[0].indexing_outcome == "unknown"
        assert attempts[0].input_tokens is None
        assert attempts[1].indexing_outcome == "indexed"


@pytest.mark.asyncio
@pytest.mark.parametrize("concurrency", [1, 2])
async def test_worker_respects_configured_concurrency(
    embedding_task_session_factory,
    monkeypatch,
    concurrency,
):
    monkeypatch.setattr(settings, "embedding_worker_concurrency", concurrency)
    monkeypatch.setattr(tasks, "POLL_INTERVAL_SECONDS", 0.01)
    active = 0
    peak_active = 0
    started = asyncio.Event()
    release = asyncio.Event()

    async def blocking_process():
        nonlocal active, peak_active
        active += 1
        peak_active = max(peak_active, active)
        if active == concurrency:
            started.set()
        try:
            await release.wait()
        finally:
            active -= 1
        return False

    monkeypatch.setattr(tasks, "process_memory_embedding", blocking_process)
    worker = asyncio.create_task(tasks.run_memory_embedding_worker())
    try:
        await asyncio.wait_for(started.wait(), timeout=2)
        assert peak_active == concurrency
    finally:
        release.set()
        worker.cancel()
        with pytest.raises(asyncio.CancelledError):
            await worker

    assert active == 0


@pytest.mark.asyncio
async def test_worker_slot_failure_does_not_cancel_sibling(
    embedding_task_session_factory,
    monkeypatch,
):
    monkeypatch.setattr(settings, "embedding_worker_concurrency", 2)
    monkeypatch.setattr(tasks, "POLL_INTERVAL_SECONDS", 0.01)
    calls = 0
    sibling_started = asyncio.Event()
    release_sibling = asyncio.Event()

    async def process_with_one_failure():
        nonlocal calls
        calls += 1
        if calls == 1:
            raise RuntimeError("isolated worker-slot failure")
        sibling_started.set()
        await release_sibling.wait()
        return False

    monkeypatch.setattr(tasks, "process_memory_embedding", process_with_one_failure)
    worker = asyncio.create_task(tasks.run_memory_embedding_worker())
    try:
        await asyncio.wait_for(sibling_started.wait(), timeout=2)
        assert not worker.done()
    finally:
        release_sibling.set()
        worker.cancel()
        with pytest.raises(asyncio.CancelledError):
            await worker
