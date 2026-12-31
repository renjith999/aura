import logging
from collections.abc import Callable
from datetime import UTC, datetime
from decimal import Decimal
from typing import Any

from sqlalchemy.orm import Session

from app.core.config import OpenAIEmbeddingPricing
from app.core.database import SessionLocal
from app.repositories.query_embedding_repository import QueryEmbeddingRepository
from app.services.embedding_cost import calculate_embedding_cost
from app.services.embedding_service import (
    EmbeddingConfigurationError,
    EmbeddingProviderError,
    EmbeddingResult,
    EmbeddingService,
)

logger = logging.getLogger(__name__)


class QueryEmbeddingRateLimitExceeded(RuntimeError):
    def __init__(self, retry_after_seconds: int) -> None:
        if retry_after_seconds < 1:
            raise ValueError("retry_after_seconds must be positive")
        super().__init__("Query embedding rate limit exceeded.")
        self.retry_after_seconds = retry_after_seconds


class QueryEmbeddingAuditError(RuntimeError):
    """Safe error for failed audit persistence or attempt state conflicts."""


class QueryEmbeddingUsageService:
    def __init__(
        self,
        *,
        provider: str,
        requested_model: str,
        request_limit: int,
        window_seconds: int,
        pricing: dict[str, OpenAIEmbeddingPricing],
        pricing_version: str | None,
        session_factory: Callable[[], Session] | None = None,
        embedding_service_factory: Callable[[], Any] | None = None,
        clock: Callable[[], datetime] | None = None,
    ) -> None:
        if not provider.strip():
            raise ValueError("provider must not be blank")
        if not requested_model.strip():
            raise ValueError("requested_model must not be blank")
        if request_limit < 1 or window_seconds < 1:
            raise ValueError("rate-limit values must be positive")
        self.provider = provider
        self.requested_model = requested_model
        self.request_limit = request_limit
        self.window_seconds = window_seconds
        self.pricing = pricing
        self.pricing_version = (
            pricing_version
            if pricing_version and pricing_version.strip().lower() != "unconfigured"
            else None
        )
        self._session_factory = session_factory or SessionLocal
        self._embedding_service_factory = embedding_service_factory or EmbeddingService
        self._clock = clock or (lambda: datetime.now(UTC))

    async def embed(self, query_text: str, *, user_id: str) -> EmbeddingResult:
        if not isinstance(query_text, str) or not query_text.strip():
            raise ValueError("query_text must not be blank")
        if not isinstance(user_id, str) or not user_id.strip():
            raise ValueError("user_id must not be blank")

        decision = self._run_repository_operation(
            lambda repository: repository.consume_request(
                user_id=user_id,
                now=self._clock(),
                limit=self.request_limit,
                window_seconds=self.window_seconds,
            )
        )
        if not decision.allowed:
            raise QueryEmbeddingRateLimitExceeded(decision.retry_after_seconds or 1)

        attempt_id = self._run_repository_operation(
            lambda repository: repository.create_started_attempt(
                user_id=user_id,
                provider=self.provider,
                requested_model=self.requested_model,
                started_at=self._clock(),
                pricing_version=self.pricing_version,
            )
        )

        try:
            embedding_service = self._embedding_service_factory()
        except Exception as exc:
            self._record_failure_safely(
                attempt_id, user_id, exc, outcome_override="not_sent"
            )
            raise
        try:
            result = await embedding_service.embed(query_text)
        except Exception as exc:
            self._record_failure_safely(attempt_id, user_id, exc)
            raise
        else:
            estimate = calculate_embedding_cost(
                result.model,
                result.input_tokens,
                self.pricing,
                self.pricing_version or "unconfigured",
            )
            self._record_terminal(
                lambda repository: repository.mark_succeeded(
                    attempt_id=attempt_id,
                    user_id=user_id,
                    returned_model=result.model,
                    request_id=result.request_id,
                    input_tokens=result.input_tokens,
                    total_tokens=result.total_tokens,
                    estimated_cost=estimate.amount,
                    currency=estimate.currency,
                    pricing_version=_persistable_pricing_version(
                        estimate.pricing_version
                    ),
                    response_received_at=self._clock(),
                )
            )
            return result
        finally:
            try:
                await embedding_service.aclose()
            except Exception as exc:
                logger.warning(
                    "Could not close query embedding client (%s).",
                    type(exc).__name__,
                )

    def _record_failure_safely(
        self,
        attempt_id: str,
        user_id: str,
        error: Exception,
        *,
        outcome_override: str | None = None,
    ) -> None:
        try:
            provider_succeeded = isinstance(error, EmbeddingProviderError) and bool(
                error.provider_succeeded
            )
            error_tokens = getattr(error, "input_tokens", None)
            returned_model = getattr(error, "returned_model", None)
            estimate = (
                calculate_embedding_cost(
                    returned_model,
                    error_tokens,
                    self.pricing,
                    self.pricing_version or "unconfigured",
                )
                if provider_succeeded and returned_model is not None
                else None
            )
            outcome = outcome_override or (
                "not_sent"
                if isinstance(error, EmbeddingConfigurationError)
                else "failed"
            )
            self._record_terminal(
                lambda repository: repository.mark_failed(
                    attempt_id=attempt_id,
                    user_id=user_id,
                    provider_outcome=outcome,
                    error_code=type(error).__name__,
                    returned_model=returned_model,
                    request_id=getattr(error, "request_id", None),
                    input_tokens=error_tokens,
                    total_tokens=getattr(error, "total_tokens", None),
                    estimated_cost=estimate.amount if estimate else None,
                    currency=estimate.currency if estimate else None,
                    pricing_version=(
                        _persistable_pricing_version(estimate.pricing_version)
                        if estimate
                        else self.pricing_version
                    ),
                    response_received_at=(
                        self._clock() if provider_succeeded else None
                    ),
                )
            )
        except Exception as audit_error:
            logger.warning(
                "Could not persist query embedding failure metadata (%s).",
                type(audit_error).__name__,
            )

    def _record_terminal(
        self, operation: Callable[[QueryEmbeddingRepository], bool]
    ) -> None:
        updated = self._run_repository_operation(operation)
        if not updated:
            raise QueryEmbeddingAuditError("Query embedding attempt state conflict.")

    def _run_repository_operation(self, operation: Callable[..., Any]) -> Any:
        try:
            with self._session_factory() as session:
                result = operation(QueryEmbeddingRepository(session))
                session.commit()
                return result
        except Exception as exc:
            try:
                if "session" in locals():
                    session.rollback()
            except Exception as rollback_error:
                logger.warning(
                    "Could not roll back query embedding audit session (%s).",
                    type(rollback_error).__name__,
                )
            if isinstance(exc, QueryEmbeddingAuditError):
                raise
            raise QueryEmbeddingAuditError(
                "Could not persist query embedding audit metadata."
            ) from None


def _persistable_pricing_version(value: str) -> str | None:
    return value if value.strip() and value.strip().lower() != "unconfigured" else None
