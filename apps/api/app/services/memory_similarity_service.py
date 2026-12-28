from collections.abc import Callable, Sequence
from typing import Any

from sqlalchemy.orm import Session

from app.core.database import SessionLocal
from app.repositories.memory_similarity_repository import (
    MemorySimilarityHit,
    MemorySimilarityRepository,
)
from app.core.config import settings
from app.services.query_embedding_usage_service import QueryEmbeddingUsageService


class MemorySimilarityService:
    """Embeds query text before opening a session for similarity retrieval."""

    def __init__(
        self,
        session_factory: Callable[[], Session] | None = None,
        query_embedding_usage_service_factory: Callable[[], Any] | None = None,
    ) -> None:
        self._session_factory = session_factory or SessionLocal
        self._query_embedding_usage_service_factory = (
            query_embedding_usage_service_factory
            or self._create_query_embedding_usage_service
        )

    @staticmethod
    def _create_query_embedding_usage_service() -> QueryEmbeddingUsageService:
        provider = settings.embedding_provider
        requested_model = (
            settings.openai_embedding_model
            if provider == "openai"
            else settings.sentence_transformers_model
        )
        pricing = (
            settings.openai_embedding_model_pricing if provider == "openai" else {}
        )
        pricing_version = (
            settings.openai_embedding_pricing_version if provider == "openai" else None
        )
        return QueryEmbeddingUsageService(
            provider=provider,
            requested_model=requested_model,
            request_limit=settings.query_embedding_rate_limit_per_minute,
            window_seconds=settings.query_embedding_rate_limit_window_seconds,
            pricing=pricing,
            pricing_version=pricing_version,
        )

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

        usage_service = self._query_embedding_usage_service_factory()
        embedding = await usage_service.embed(query_text, user_id=user_id)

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
