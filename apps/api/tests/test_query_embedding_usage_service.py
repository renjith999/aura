from datetime import UTC, datetime, timedelta
from decimal import Decimal

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.core.config import OpenAIEmbeddingPricing
from app.models.base import Base
from app.models.query_embedding_attempt import QueryEmbeddingAttempt
from app.models.query_embedding_usage_window import QueryEmbeddingUsageWindow
from app.models.user import User
from app.repositories.query_embedding_repository import QueryEmbeddingRepository
from app.services.embedding_service import (
    EmbeddingConfigurationError,
    EmbeddingProviderError,
    EmbeddingResult,
)
import app.services.query_embedding_usage_service as usage_service_module
from app.services.query_embedding_usage_service import (
    QueryEmbeddingAuditError,
    QueryEmbeddingRateLimitExceeded,
    QueryEmbeddingUsageService,
)


@pytest.fixture
def context():
    engine = create_engine("sqlite://")
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        user = User(email="service@example.com", password_hash="hash")
        other = User(email="other@example.com", password_hash="hash")
        session.add_all([user, other])
        session.commit()
        values = engine, user.id, other.id
    yield values
    engine.dispose()


def _service(engine, **kwargs):
    defaults = {
        "provider": "openai",
        "requested_model": "embed-requested",
        "request_limit": 20,
        "window_seconds": 60,
        "pricing": {
            "embed-returned": OpenAIEmbeddingPricing(input_per_million=Decimal("2"))
        },
        "pricing_version": "price-v1",
        "session_factory": lambda: Session(engine),
    }
    defaults.update(kwargs)
    return QueryEmbeddingUsageService(**defaults)


def _result():
    return EmbeddingResult(
        vector=[0.1, 0.2],
        provider="openai",
        model="embed-returned",
        dimensions=2,
        input_tokens=1000,
        total_tokens=1000,
        request_id="req-safe",
    )


@pytest.mark.asyncio
async def test_success_commits_before_provider_and_persists_cost_and_metadata(context):
    engine, user_id, _ = context
    events = []
    real_session_factory = lambda: Session(engine)

    def session_factory():
        session = real_session_factory()
        events.append("session_open")
        original_commit = session.commit

        def commit():
            original_commit()
            events.append("commit")

        session.commit = commit
        original_close = session.close

        def close():
            original_close()
            events.append("session_close")

        session.close = close
        return session

    class Provider:
        async def embed(self, query):
            assert query == "private query text"
            assert events[-1] == "session_close"
            events.append("provider_call")
            return _result()

        async def aclose(self):
            events.append("provider_closed")

    result = await _service(
        engine,
        session_factory=session_factory,
        embedding_service_factory=Provider,
    ).embed("private query text", user_id=user_id)
    assert result is not None and result.vector == [0.1, 0.2]
    assert events.index("commit") < events.index("provider_call")
    assert events.index("provider_call") < events.index("provider_closed")
    with Session(engine) as session:
        attempt = session.query(QueryEmbeddingAttempt).one()
        assert attempt.provider_outcome == "succeeded"
        assert attempt.requested_model == "embed-requested"
        assert attempt.returned_model == "embed-returned"
        assert attempt.request_id == "req-safe"
        assert attempt.input_tokens == 1000
        assert attempt.estimated_cost == Decimal("0.002000000000")
        assert attempt.actual_billed_cost is None


@pytest.mark.asyncio
async def test_rate_limit_rejection_does_not_construct_provider(context):
    engine, user_id, _ = context
    with Session(engine) as session:
        session.add(
            QueryEmbeddingUsageWindow(
                user_id=user_id,
                window_started_at=datetime.now(UTC),
                request_count=1,
            )
        )
        session.commit()
    constructed = []
    service = _service(
        engine,
        request_limit=1,
        embedding_service_factory=lambda: constructed.append(True),
    )
    with pytest.raises(QueryEmbeddingRateLimitExceeded) as raised:
        await service.embed("query", user_id=user_id)
    assert raised.value.retry_after_seconds > 0
    assert constructed == []
    with Session(engine) as session:
        assert session.query(QueryEmbeddingAttempt).count() == 0


@pytest.mark.asyncio
async def test_provider_failure_is_audited_safely_and_original_error_reraised(context):
    engine, user_id, _ = context
    original = EmbeddingProviderError(
        "unsafe message with query",
        retryable=True,
        request_id="req-fail",
        provider_succeeded=True,
        returned_model="embed-returned",
        input_tokens=250,
        total_tokens=250,
    )

    class Provider:
        async def embed(self, _query):
            raise original

        async def aclose(self):
            pass

    with pytest.raises(EmbeddingProviderError) as raised:
        await _service(engine, embedding_service_factory=Provider).embed(
            "query", user_id=user_id
        )
    assert raised.value is original
    with Session(engine) as session:
        attempt = session.query(QueryEmbeddingAttempt).one()
        assert attempt.provider_outcome == "failed"
        assert attempt.error_code == "EmbeddingProviderError"
        assert attempt.request_id == "req-fail"
        assert attempt.input_tokens == 250
        assert attempt.estimated_cost == Decimal("0.000500000000")
        assert "unsafe message" not in (attempt.error_code or "")


@pytest.mark.asyncio
async def test_configuration_failure_is_not_sent_and_cleanup_errors_are_suppressed(
    context,
):
    engine, user_id, _ = context

    class ConstructionFailure:
        def __new__(cls):
            raise EmbeddingConfigurationError("private config details")

    with pytest.raises(EmbeddingConfigurationError):
        await _service(engine, embedding_service_factory=ConstructionFailure).embed(
            "query", user_id=user_id
        )
    with Session(engine) as session:
        attempt = session.query(QueryEmbeddingAttempt).one()
        assert attempt.provider_outcome == "not_sent"
        assert attempt.error_code == "EmbeddingConfigurationError"

    class Provider:
        async def embed(self, _query):
            raise ValueError("primary")

        async def aclose(self):
            raise RuntimeError("cleanup")

    with pytest.raises(ValueError, match="primary"):
        await _service(engine, embedding_service_factory=Provider).embed(
            "another query", user_id=user_id
        )


@pytest.mark.asyncio
async def test_arbitrary_factory_failure_is_not_sent_and_never_invokes_embed(context):
    engine, user_id, _ = context
    original = RuntimeError("private construction detail")
    embed_calls = []

    class BrokenProvider:
        def __new__(cls):
            raise original

        async def embed(self, _query):
            embed_calls.append(True)

    with pytest.raises(RuntimeError) as raised:
        await _service(engine, embedding_service_factory=BrokenProvider).embed(
            "query", user_id=user_id
        )
    assert raised.value is original
    assert embed_calls == []
    with Session(engine) as session:
        attempt = session.query(QueryEmbeddingAttempt).one()
        assert attempt.provider_outcome == "not_sent"
        assert attempt.error_code == "RuntimeError"


@pytest.mark.asyncio
async def test_cost_failure_while_auditing_preserves_original_provider_error(
    context, monkeypatch
):
    engine, user_id, _ = context
    original = EmbeddingProviderError(
        "private provider details",
        provider_succeeded=True,
        returned_model="embed-returned",
        input_tokens=5,
    )

    class Provider:
        async def embed(self, _query):
            raise original

        async def aclose(self):
            pass

    def fail_cost(*_args, **_kwargs):
        raise ArithmeticError("private cost detail")

    monkeypatch.setattr(usage_service_module, "calculate_embedding_cost", fail_cost)
    with pytest.raises(EmbeddingProviderError) as raised:
        await _service(engine, embedding_service_factory=Provider).embed(
            "query", user_id=user_id
        )
    assert raised.value is original
    with Session(engine) as session:
        attempt = session.query(QueryEmbeddingAttempt).one()
        assert attempt.provider_outcome == "started"


@pytest.mark.asyncio
async def test_cross_user_terminal_conflict_does_not_return_embedding(
    context, monkeypatch
):
    engine, user_id, other_user_id = context

    class Provider:
        async def embed(self, _query):
            value = _result()
            return EmbeddingResult(
                vector=value.vector,
                provider=value.provider,
                model="unknown-model",
                dimensions=value.dimensions,
            )

        async def aclose(self):
            pass

    service = _service(engine, embedding_service_factory=Provider)
    with pytest.raises(QueryEmbeddingAuditError, match="state conflict"):
        # A repository update scoped to another user must not complete the attempt.
        with Session(engine) as session:
            attempt_id = QueryEmbeddingRepository(session).create_started_attempt(
                user_id=other_user_id, provider="openai", requested_model="embed"
            )
            session.commit()
        monkeypatch.setattr(
            QueryEmbeddingRepository,
            "create_started_attempt",
            lambda self, **_kwargs: attempt_id,
        )
        await service.embed("query", user_id=user_id)


@pytest.mark.asyncio
async def test_unknown_usage_and_pricing_are_persisted_as_null(context):
    engine, user_id, _ = context

    class Provider:
        async def embed(self, _query):
            return EmbeddingResult(
                vector=[0.2],
                provider="sentence-transformers",
                model="unknown-local-model",
                dimensions=1,
            )

        async def aclose(self):
            pass

    result = await _service(engine, embedding_service_factory=Provider).embed(
        "query", user_id=user_id
    )
    assert result.model == "unknown-local-model"
    with Session(engine) as session:
        attempt = session.query(QueryEmbeddingAttempt).one()
        assert attempt.provider_outcome == "succeeded"
        assert attempt.input_tokens is None
        assert attempt.total_tokens is None
        assert attempt.estimated_cost is None
        assert attempt.actual_billed_cost is None
        assert attempt.returned_model == "unknown-local-model"
        assert attempt.request_id is None
        assert attempt.currency == "USD"
        assert attempt.pricing_version == "price-v1"


@pytest.mark.asyncio
async def test_missing_pricing_version_is_persisted_as_null(context):
    engine, user_id, _ = context

    class Provider:
        async def embed(self, _query):
            return _result()

        async def aclose(self):
            pass

    await _service(
        engine,
        pricing={},
        pricing_version=None,
        embedding_service_factory=Provider,
    ).embed("query", user_id=user_id)
    with Session(engine) as session:
        attempt = session.query(QueryEmbeddingAttempt).one()
        assert attempt.provider_outcome == "succeeded"
        assert attempt.pricing_version is None
        assert attempt.estimated_cost is None
        assert attempt.actual_billed_cost is None


@pytest.mark.asyncio
async def test_missing_token_usage_keeps_configured_pricing_version(context):
    engine, user_id, _ = context

    class Provider:
        async def embed(self, _query):
            return EmbeddingResult(
                vector=[0.1],
                provider="openai",
                model="embed-returned",
                dimensions=1,
                input_tokens=None,
                total_tokens=None,
            )

        async def aclose(self):
            pass

    await _service(engine, embedding_service_factory=Provider).embed(
        "query", user_id=user_id
    )
    with Session(engine) as session:
        attempt = session.query(QueryEmbeddingAttempt).one()
        assert attempt.provider_outcome == "succeeded"
        assert attempt.pricing_version == "price-v1"
        assert attempt.input_tokens is None
        assert attempt.total_tokens is None
        assert attempt.estimated_cost is None


@pytest.mark.asyncio
async def test_successful_cleanup_failure_keeps_result_and_succeeded_audit(context):
    engine, user_id, _ = context
    expected = _result()

    class Provider:
        async def embed(self, _query):
            return expected

        async def aclose(self):
            raise RuntimeError("private cleanup detail")

    result = await _service(engine, embedding_service_factory=Provider).embed(
        "query", user_id=user_id
    )
    assert result is expected
    with Session(engine) as session:
        attempt = session.query(QueryEmbeddingAttempt).one()
        assert attempt.provider_outcome == "succeeded"


@pytest.mark.asyncio
async def test_attempt_creation_failure_prevents_provider_invocation(
    context, monkeypatch
):
    engine, user_id, _ = context
    constructed = []

    def fail_create(self, **_kwargs):
        raise RuntimeError("db detail")

    monkeypatch.setattr(QueryEmbeddingRepository, "create_started_attempt", fail_create)
    service = _service(
        engine,
        embedding_service_factory=lambda: constructed.append(True),
    )
    with pytest.raises(QueryEmbeddingAuditError):
        await service.embed("query", user_id=user_id)
    assert constructed == []


@pytest.mark.asyncio
async def test_failure_audit_failure_preserves_provider_error(context, monkeypatch):
    engine, user_id, _ = context
    original = EmbeddingProviderError("provider message")

    class Provider:
        async def embed(self, _query):
            raise original

        async def aclose(self):
            pass

    def fail_update(self, **_kwargs):
        raise RuntimeError("database detail")

    monkeypatch.setattr(QueryEmbeddingRepository, "mark_failed", fail_update)
    with pytest.raises(EmbeddingProviderError) as raised:
        await _service(engine, embedding_service_factory=Provider).embed(
            "query", user_id=user_id
        )
    assert raised.value is original


@pytest.mark.asyncio
async def test_terminal_commit_failure_is_audit_error(context):
    engine, user_id, _ = context
    commits = 0

    class FailingTerminalSession(Session):
        def commit(self):
            nonlocal commits
            commits += 1
            if commits == 3:
                raise RuntimeError("database detail")
            return super().commit()

    class Provider:
        async def embed(self, _query):
            return _result()

        async def aclose(self):
            pass

    with pytest.raises(QueryEmbeddingAuditError) as raised:
        await _service(
            engine,
            session_factory=lambda: FailingTerminalSession(engine),
            embedding_service_factory=Provider,
        ).embed("query", user_id=user_id)
    assert commits == 3
    assert raised.value.__cause__ is None
    assert raised.value.__suppress_context__ is True


@pytest.mark.asyncio
async def test_rejects_blank_input_and_user_without_consuming(context):
    engine, user_id, _ = context
    service = _service(engine)
    with pytest.raises(ValueError):
        await service.embed("  ", user_id=user_id)
    with pytest.raises(ValueError):
        await service.embed("query", user_id=" ")
    with Session(engine) as session:
        assert session.query(QueryEmbeddingUsageWindow).count() == 0
