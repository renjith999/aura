from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from decimal import Decimal
from math import ceil
from typing import Literal
from uuid import uuid4

from sqlalchemy import DateTime, bindparam, select, text, update
from sqlalchemy.orm import Session

from app.models.query_embedding_attempt import QueryEmbeddingAttempt
from app.models.query_embedding_usage_window import QueryEmbeddingUsageWindow

ProviderFailureOutcome = Literal["failed", "not_sent", "unknown"]


@dataclass(frozen=True)
class RateLimitDecision:
    allowed: bool
    retry_after_seconds: int | None = None


_UPSERT_QUERY_USAGE = text(
    """
    INSERT INTO query_embedding_usage_windows
        (user_id, window_started_at, request_count)
    VALUES (:user_id, :now, 1)
    ON CONFLICT (user_id) DO UPDATE SET
        window_started_at = CASE
            WHEN query_embedding_usage_windows.window_started_at <= :expired_before
                THEN :now
            ELSE query_embedding_usage_windows.window_started_at
        END,
        request_count = CASE
            WHEN query_embedding_usage_windows.window_started_at <= :expired_before
                THEN 1
            ELSE query_embedding_usage_windows.request_count + 1
        END
    WHERE query_embedding_usage_windows.window_started_at <= :expired_before
       OR query_embedding_usage_windows.request_count < :limit
    RETURNING user_id
    """
).bindparams(
    bindparam("now", type_=DateTime(timezone=True)),
    bindparam("expired_before", type_=DateTime(timezone=True)),
)


class QueryEmbeddingRepository:
    """Query embedding persistence. The caller owns transaction commits."""

    def __init__(self, session: Session) -> None:
        self.session = session

    def create_started_attempt(
        self,
        *,
        user_id: str,
        provider: str,
        requested_model: str,
        started_at: datetime | None = None,
        pricing_version: str | None = None,
    ) -> str:
        attempt = QueryEmbeddingAttempt(
            id=str(uuid4()),
            user_id=user_id,
            provider=provider,
            requested_model=requested_model,
            provider_outcome="started",
            started_at=started_at or datetime.now(UTC),
            recorded_at=datetime.now(UTC),
            pricing_version=pricing_version,
        )
        self.session.add(attempt)
        self.session.flush()
        return attempt.id

    def mark_succeeded(
        self,
        *,
        attempt_id: str,
        user_id: str,
        returned_model: str | None,
        request_id: str | None,
        input_tokens: int | None,
        total_tokens: int | None,
        estimated_cost: Decimal | None,
        currency: str | None,
        pricing_version: str | None,
        response_received_at: datetime,
    ) -> bool:
        return self._finish_attempt(
            attempt_id=attempt_id,
            user_id=user_id,
            provider_outcome="succeeded",
            returned_model=returned_model,
            request_id=request_id,
            input_tokens=input_tokens,
            total_tokens=total_tokens,
            estimated_cost=estimated_cost,
            currency=currency,
            pricing_version=pricing_version,
            error_code=None,
            response_received_at=response_received_at,
        )

    def mark_failed(
        self,
        *,
        attempt_id: str,
        user_id: str,
        provider_outcome: ProviderFailureOutcome,
        error_code: str | None,
        returned_model: str | None = None,
        request_id: str | None = None,
        input_tokens: int | None = None,
        total_tokens: int | None = None,
        estimated_cost: Decimal | None = None,
        currency: str | None = None,
        pricing_version: str | None = None,
        response_received_at: datetime | None = None,
    ) -> bool:
        if provider_outcome not in {"failed", "not_sent", "unknown"}:
            raise ValueError("provider_outcome must describe a failure outcome")
        return self._finish_attempt(
            attempt_id=attempt_id,
            user_id=user_id,
            provider_outcome=provider_outcome,
            returned_model=returned_model,
            request_id=request_id,
            input_tokens=input_tokens,
            total_tokens=total_tokens,
            estimated_cost=estimated_cost,
            currency=currency,
            pricing_version=pricing_version,
            error_code=error_code,
            response_received_at=response_received_at,
        )

    def consume_request(
        self,
        *,
        user_id: str,
        now: datetime,
        limit: int,
        window_seconds: int,
    ) -> RateLimitDecision:
        if limit < 1:
            raise ValueError("limit must be positive")
        if window_seconds < 1:
            raise ValueError("window_seconds must be positive")

        now = _as_utc_datetime(now)
        expired_before = now - timedelta(seconds=window_seconds)
        accepted = self.session.execute(
            _UPSERT_QUERY_USAGE,
            {
                "user_id": user_id,
                "now": now,
                "expired_before": expired_before,
                "limit": limit,
            },
        ).first()
        if accepted is not None:
            return RateLimitDecision(allowed=True)

        window = self.session.execute(
            select(
                QueryEmbeddingUsageWindow.window_started_at,
                QueryEmbeddingUsageWindow.request_count,
            ).where(QueryEmbeddingUsageWindow.user_id == user_id)
        ).one()
        window_started_at = _as_utc_datetime(window.window_started_at)
        retry_after = ceil(
            (
                window_started_at + timedelta(seconds=window_seconds) - now
            ).total_seconds()
        )
        return RateLimitDecision(
            allowed=False,
            retry_after_seconds=max(1, retry_after),
        )

    def _finish_attempt(
        self,
        *,
        attempt_id: str,
        user_id: str,
        provider_outcome: str,
        returned_model: str | None,
        request_id: str | None,
        input_tokens: int | None,
        total_tokens: int | None,
        estimated_cost: Decimal | None,
        currency: str | None,
        pricing_version: str | None,
        error_code: str | None,
        response_received_at: datetime | None,
    ) -> bool:
        result = self.session.execute(
            update(QueryEmbeddingAttempt)
            .where(
                QueryEmbeddingAttempt.id == attempt_id,
                QueryEmbeddingAttempt.user_id == user_id,
                QueryEmbeddingAttempt.provider_outcome == "started",
            )
            .values(
                provider_outcome=provider_outcome,
                returned_model=returned_model,
                request_id=request_id,
                input_tokens=input_tokens,
                total_tokens=total_tokens,
                estimated_cost=estimated_cost,
                currency=currency,
                pricing_version=pricing_version,
                error_code=error_code,
                response_received_at=response_received_at,
            )
        )
        return result.rowcount == 1


def _as_utc_datetime(value: datetime | str) -> datetime:
    parsed = value if isinstance(value, datetime) else datetime.fromisoformat(value)
    if parsed.tzinfo is None:
        return parsed.replace(tzinfo=UTC)
    return parsed.astimezone(UTC)
