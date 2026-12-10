import logging
from collections.abc import Callable, Sequence
from typing import Any

from sqlalchemy.orm import Session

from app.core.database import SessionLocal
from app.repositories.memory_similarity_repository import (
    MemorySimilarityHit,
    MemorySimilarityRepository,
)
from app.services.embedding_service import EmbeddingService

logger = logging.getLogger(__name__)


class MemorySimilarityService:
    """Embeds query text before opening a session for similarity retrieval."""

    def __init__(
        self,
        session_factory: Callable[[], Session] | None = None,
        embedding_service_factory: Callable[[], Any] | None = None,
    ) -> None:
        self._session_factory = session_factory or SessionLocal
        self._embedding_service_factory = embedding_service_factory or EmbeddingService

    async def search(
        self,
        query_text: str,
        *,
        user_id: str,
        top_k: int = 10,
        category: str | None = None,
        tags: Sequence[str] | None = None,
        entities: Sequence[str] | None = None,
        min_importance: int | None = None,
    ) -> list[MemorySimilarityHit]:
        if not isinstance(query_text, str) or not query_text.strip():
            raise ValueError("Search query must not be blank.")
        MemorySimilarityRepository.validate_scope(user_id, top_k)

        embedding_service = self._embedding_service_factory()
        try:
            embedding = await embedding_service.embed(query_text)
        finally:
            try:
                await embedding_service.aclose()
            except Exception:
                logger.exception("Could not close query embedding client.")

        # Create the database session only after the provider request is complete.
        with self._session_factory() as session:
            return MemorySimilarityRepository(session).search_by_vector(
                embedding.vector,
                user_id=user_id,
                provider=embedding.provider,
                model=embedding.model,
                dimensions=embedding.dimensions,
                top_k=top_k,
                category=category,
                tags=tags,
                entities=entities,
                min_importance=min_importance,
            )
