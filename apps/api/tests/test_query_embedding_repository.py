from datetime import UTC, datetime, timedelta
from decimal import Decimal

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.models.base import Base
from app.models.query_embedding_attempt import QueryEmbeddingAttempt
from app.models.query_embedding_usage_window import QueryEmbeddingUsageWindow
from app.models.user import User
from app.repositories.query_embedding_repository import QueryEmbeddingRepository


@pytest.fixture
def database():
    engine = create_engine("sqlite://")
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        first = User(email="one@example.com", password_hash="hash")
        second = User(email="two@example.com", password_hash="hash")
        session.add_all([first, second])
        session.commit()
        yield engine, first.id, second.id
    engine.dispose()


def test_consumes_up_to_limit_then_rejects_without_increment(database):
    engine, user_id, _ = database
    now = datetime(2026, 1, 1, tzinfo=UTC)
    with Session(engine) as session:
        repository = QueryEmbeddingRepository(session)
        assert repository.consume_request(
            user_id=user_id, now=now, limit=2, window_seconds=60
        ).allowed
        session.commit()
        assert repository.consume_request(
            user_id=user_id, now=now, limit=2, window_seconds=60
        ).allowed
        session.commit()
        decision = repository.consume_request(
            user_id=user_id, now=now + timedelta(seconds=1), limit=2, window_seconds=60
        )
        assert not decision.allowed
        assert decision.retry_after_seconds == 59
        session.commit()
        assert session.get(QueryEmbeddingUsageWindow, user_id).request_count == 2


def test_expired_window_resets_and_users_are_isolated(database):
    engine, user_id, other_user_id = database
    now = datetime(2026, 1, 1, tzinfo=UTC)
    with Session(engine) as session:
        repository = QueryEmbeddingRepository(session)
        repository.consume_request(user_id=user_id, now=now, limit=1, window_seconds=60)
        session.commit()
        decision = repository.consume_request(
            user_id=user_id, now=now + timedelta(seconds=61), limit=1, window_seconds=60
        )
        assert decision.allowed
        session.commit()
        assert repository.consume_request(
            user_id=other_user_id, now=now, limit=1, window_seconds=60
        ).allowed
        session.commit()
        assert session.get(QueryEmbeddingUsageWindow, user_id).request_count == 1
        assert session.get(QueryEmbeddingUsageWindow, other_user_id).request_count == 1


def test_retry_after_rounds_up(database):
    engine, user_id, _ = database
    now = datetime(2026, 1, 1, tzinfo=UTC)
    with Session(engine) as session:
        session.add(
            QueryEmbeddingUsageWindow(
                user_id=user_id,
                window_started_at=now,
                request_count=1,
            )
        )
        session.commit()
        decision = QueryEmbeddingRepository(session).consume_request(
            user_id=user_id,
            now=now + timedelta(seconds=59, microseconds=500_000),
            limit=1,
            window_seconds=60,
        )
        assert decision.retry_after_seconds == 1


def test_attempt_lifecycle_unknown_values_and_transaction_rollback(database):
    engine, user_id, other_user_id = database
    now = datetime.now(UTC)
    with Session(engine) as session:
        repository = QueryEmbeddingRepository(session)
        attempt_id = repository.create_started_attempt(
            user_id=user_id, provider="openai", requested_model="embed"
        )
        session.commit()
        with Session(engine) as observer:
            attempt = observer.get(QueryEmbeddingAttempt, attempt_id)
            assert attempt is not None and attempt.provider_outcome == "started"

        assert not repository.mark_succeeded(
            attempt_id=attempt_id,
            user_id=other_user_id,
            returned_model="embed-v2",
            request_id="req-1",
            input_tokens=3,
            total_tokens=3,
            estimated_cost=Decimal("0.01"),
            currency="USD",
            pricing_version="v1",
            response_received_at=now,
        )
        assert repository.mark_succeeded(
            attempt_id=attempt_id,
            user_id=user_id,
            returned_model="embed-v2",
            request_id="req-1",
            input_tokens=None,
            total_tokens=None,
            estimated_cost=None,
            currency=None,
            pricing_version=None,
            response_received_at=now,
        )
        session.commit()
        assert not repository.mark_failed(
            attempt_id=attempt_id,
            user_id=user_id,
            provider_outcome="failed",
            error_code="provider_error",
        )
        session.rollback()
        with Session(engine) as observer:
            attempt = observer.get(QueryEmbeddingAttempt, attempt_id)
            assert attempt.provider_outcome == "succeeded"
            assert attempt.input_tokens is None
            assert attempt.estimated_cost is None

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
        with Session(engine) as observer:
            failed = observer.get(QueryEmbeddingAttempt, failed_id)
            assert failed.provider_outcome == "failed"
            assert failed.error_code == "sanitized_error"
            assert failed.input_tokens is None
            assert failed.actual_billed_cost is None

        rolled_back_id = repository.create_started_attempt(
            user_id=user_id, provider="openai", requested_model="embed"
        )
        session.rollback()
        with Session(engine) as observer:
            assert observer.get(QueryEmbeddingAttempt, rolled_back_id) is None


def test_rejects_invalid_limits(database):
    engine, user_id, _ = database
    with Session(engine) as session:
        repository = QueryEmbeddingRepository(session)
        with pytest.raises(ValueError, match="limit"):
            repository.consume_request(
                user_id=user_id, now=datetime.now(UTC), limit=0, window_seconds=60
            )
        with pytest.raises(ValueError, match="window_seconds"):
            repository.consume_request(
                user_id=user_id, now=datetime.now(UTC), limit=1, window_seconds=0
            )
