import asyncio
import logging

from app.core.config import settings
from app.core.database import SessionLocal
from app.repositories.memory_embedding_repository import (
    EmbeddingClaim,
    MemoryEmbeddingRepository,
)
from app.services.embedding_cost import calculate_embedding_cost
from app.services.embedding_service import (
    EmbeddingConfigurationError,
    EmbeddingService,
)

logger = logging.getLogger(__name__)
POLL_INTERVAL_SECONDS = 1.0


async def process_memory_embedding() -> bool:
    """Claim and process one durable memory embedding job."""
    try:
        with SessionLocal() as session:
            claim = MemoryEmbeddingRepository(session).claim()
    except Exception:
        logger.exception("Could not claim memory embedding work.")
        return False
    if claim is None:
        return False

    service = None
    try:
        service = EmbeddingService()
        result = await service.embed(claim.input_text)
        estimate = None
        if result.provider == "openai":
            estimate = calculate_embedding_cost(
                result.model,
                result.input_tokens,
                settings.openai_embedding_model_pricing,
                settings.openai_embedding_pricing_version,
            )
        with SessionLocal() as session:
            MemoryEmbeddingRepository(session).record_provider_result(
                claim, result, estimate
            )
        if result.provider != claim.provider or result.model != claim.model:
            _fail(claim, "provider_identity_changed", retryable=False)
            return True
        with SessionLocal() as session:
            completed = MemoryEmbeddingRepository(session).complete(
                claim,
                result.vector,
                result.provider,
                result.model,
                result.dimensions,
            )
        if not completed:
            logger.info("Discarded stale embedding result.")
    except Exception as exc:
        retryable = bool(getattr(exc, "retryable", False))
        error_model = getattr(exc, "returned_model", None)
        error_tokens = getattr(exc, "input_tokens", None)
        error_cost = (
            calculate_embedding_cost(
                error_model,
                error_tokens,
                settings.openai_embedding_model_pricing,
                settings.openai_embedding_pricing_version,
            )
            if getattr(exc, "provider_succeeded", False) and error_model is not None
            else None
        )
        try:
            with SessionLocal() as session:
                MemoryEmbeddingRepository(session).record_provider_failure(
                    claim,
                    type(exc).__name__,
                    getattr(exc, "request_id", None),
                    outcome=(
                        "not_sent"
                        if isinstance(exc, EmbeddingConfigurationError)
                        else "failed"
                    ),
                    provider_succeeded=getattr(exc, "provider_succeeded", False),
                    returned_model=error_model,
                    dimensions=getattr(exc, "dimensions", None),
                    input_tokens=error_tokens,
                    total_tokens=getattr(exc, "total_tokens", None),
                    cost_estimate=error_cost,
                )
        except Exception:
            logger.error("Could not persist embedding provider failure metadata.")
        _fail(claim, type(exc).__name__, retryable)
        logger.error("Embedding attempt failed (%s).", type(exc).__name__)
    finally:
        if service is not None:
            try:
                await service.aclose()
            except Exception:
                logger.error("Could not close embedding provider client.")
    return True


def _fail(claim: EmbeddingClaim, error_code: str, retryable: bool) -> None:
    with SessionLocal() as session:
        MemoryEmbeddingRepository(session).fail(claim, error_code, retryable)


async def run_memory_embedding_worker() -> None:
    """Poll persisted embedding work so jobs survive API restarts."""
    synchronized = False
    while True:
        await asyncio.sleep(POLL_INTERVAL_SECONDS)
        try:
            with SessionLocal() as session:
                repository = MemoryEmbeddingRepository(session)
                if not synchronized:
                    repository.synchronize_all()
                    synchronized = True
                repository.fail_expired_final_attempts()
            break
        except asyncio.CancelledError:
            raise
        except Exception:
            logger.exception("Memory embedding worker startup failed.")

    async with asyncio.TaskGroup() as task_group:
        task_group.create_task(_maintain_expired_attempts())
        for _ in range(settings.embedding_worker_concurrency):
            task_group.create_task(_process_embedding_loop())


async def _process_embedding_loop() -> None:
    while True:
        try:
            if await process_memory_embedding():
                continue
        except asyncio.CancelledError:
            raise
        except Exception:
            logger.exception("Memory embedding worker iteration failed.")
        await asyncio.sleep(POLL_INTERVAL_SECONDS)


async def _maintain_expired_attempts() -> None:
    while True:
        await asyncio.sleep(POLL_INTERVAL_SECONDS)
        try:
            with SessionLocal() as session:
                MemoryEmbeddingRepository(session).fail_expired_final_attempts()
        except asyncio.CancelledError:
            raise
        except Exception:
            logger.exception("Memory embedding lease maintenance failed.")
