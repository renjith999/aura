import asyncio
import logging

from app.core.config import settings
from app.core.database import SessionLocal
from app.repositories.memory_embedding_repository import (
    EmbeddingClaim,
    MemoryEmbeddingRepository,
)
from app.services.embedding_service import EmbeddingService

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
            logger.info(
                "Discarded stale embedding result for memory %s.", claim.memory_id
            )
    except Exception as exc:
        retryable = bool(getattr(exc, "retryable", False))
        _fail(claim, type(exc).__name__, retryable)
        logger.exception("Embedding attempt failed for memory %s.", claim.memory_id)
    finally:
        if service is not None:
            try:
                await service.aclose()
            except Exception:
                logger.exception(
                    "Could not close embedding provider client for memory %s.",
                    claim.memory_id,
                )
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
