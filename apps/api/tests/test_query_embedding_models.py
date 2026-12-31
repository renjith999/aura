from datetime import UTC, datetime

import pytest
from sqlalchemy import create_engine, event
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.base import Base
from app.models.query_embedding_attempt import QueryEmbeddingAttempt
from app.models.query_embedding_usage_window import QueryEmbeddingUsageWindow
from app.models.user import User


def _user():
    return User(email="a@example.com", password_hash="hash")


def _sqlite_engine():
    engine = create_engine("sqlite://")
    event.listen(
        engine,
        "connect",
        lambda connection, _record: connection.execute("PRAGMA foreign_keys=ON"),
    )
    return engine


def test_attempt_defaults_and_nullable_usage_cost_fields():
    attempt = QueryEmbeddingAttempt(provider="openai", requested_model="embed")
    assert attempt.provider_outcome == "started"
    assert attempt.input_tokens is None
    assert attempt.total_tokens is None
    assert attempt.estimated_cost is None
    assert attempt.actual_billed_cost is None
    assert attempt.started_at.tzinfo == UTC


@pytest.mark.parametrize(
    "field,value",
    [
        ("input_tokens", -1),
        ("total_tokens", -1),
        ("estimated_cost", -1),
        ("actual_billed_cost", -1),
    ],
)
def test_attempt_rejects_negative_usage_and_cost(field, value):
    engine = _sqlite_engine()
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        user = _user()
        session.add(user)
        session.flush()
        attempt = QueryEmbeddingAttempt(
            user_id=user.id,
            provider="openai",
            requested_model="embed",
            **{field: value},
        )
        session.add(attempt)
        with pytest.raises(IntegrityError):
            session.commit()
    engine.dispose()


def test_provider_outcome_and_user_foreign_key_cascade():
    engine = _sqlite_engine()
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        user = _user()
        session.add(user)
        session.commit()
        session.add(
            QueryEmbeddingAttempt(
                user_id=user.id,
                provider="openai",
                requested_model="embed",
                provider_outcome="bad",
            )
        )
        with pytest.raises(IntegrityError):
            session.commit()
        session.rollback()
        attempt = QueryEmbeddingAttempt(
            user_id=user.id, provider="openai", requested_model="embed"
        )
        window = QueryEmbeddingUsageWindow(
            user_id=user.id,
            window_started_at=datetime.now(UTC),
            request_count=1,
        )
        session.add_all([attempt, window])
        session.commit()
        assert session.query(QueryEmbeddingAttempt).count() == 1
        assert session.query(QueryEmbeddingUsageWindow).count() == 1
        session.delete(user)
        session.commit()
        assert session.query(QueryEmbeddingAttempt).count() == 0
        assert session.query(QueryEmbeddingUsageWindow).count() == 0
    engine.dispose()
