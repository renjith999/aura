import math
from collections.abc import Sequence
from dataclasses import dataclass

from sqlalchemy import Select, or_, select
from sqlalchemy.orm import Session

from app.models.memory import Memory
from app.models.memory_embedding import MemoryEmbedding
from app.services.embedding_input import EMBEDDING_INPUT_VERSION

MAX_SIMILARITY_TOP_K = 100


@dataclass(frozen=True)
class MemorySimilarityHit:
    memory: Memory
    similarity: float
    indexed_metadata: dict[str, object]


def validate_query_vector(
    query_vector: Sequence[float], dimensions: int
) -> list[float]:
    if (
        not isinstance(dimensions, int)
        or isinstance(dimensions, bool)
        or dimensions < 1
    ):
        raise ValueError("Embedding dimensions must be a positive integer.")
    if isinstance(query_vector, (str, bytes)):
        raise ValueError("Query embedding must be a numeric vector.")
    try:
        vector = [float(value) for value in query_vector]
    except (TypeError, ValueError, OverflowError):
        raise ValueError("Query embedding must be a numeric vector.") from None
    if not vector:
        raise ValueError("Query embedding must not be empty.")
    if len(vector) != dimensions:
        raise ValueError("Query embedding dimensions do not match the strategy.")
    if any(not math.isfinite(value) for value in vector):
        raise ValueError("Query embedding values must be finite.")
    if not any(value != 0.0 for value in vector):
        raise ValueError("Query embedding must have a nonzero norm.")
    return vector


def _validate_user_id(user_id: str) -> None:
    if not isinstance(user_id, str) or not user_id.strip():
        raise ValueError("user_id must not be blank.")


def _validate_strategy(provider: str, model: str, dimensions: int) -> None:
    if not isinstance(provider, str) or not provider.strip():
        raise ValueError("Embedding provider must not be blank.")
    if not isinstance(model, str) or not model.strip():
        raise ValueError("Embedding model must not be blank.")
    if (
        not isinstance(dimensions, int)
        or isinstance(dimensions, bool)
        or dimensions < 1
    ):
        raise ValueError("Embedding dimensions must be a positive integer.")


def _validate_top_k(top_k: int) -> None:
    if (
        not isinstance(top_k, int)
        or isinstance(top_k, bool)
        or not 1 <= top_k <= MAX_SIMILARITY_TOP_K
    ):
        raise ValueError(f"top_k must be an integer from 1 to {MAX_SIMILARITY_TOP_K}.")


class MemorySimilarityRepository:
    """Runs exact, user-scoped cosine similarity searches in PostgreSQL."""

    def __init__(self, session: Session) -> None:
        self.session = session

    @staticmethod
    def validate_scope(user_id: str, top_k: int) -> None:
        """Validate inexpensive request values before a caller embeds text."""
        _validate_user_id(user_id)
        _validate_top_k(top_k)

    def build_search_statement(
        self,
        query_vector: Sequence[float],
        *,
        user_id: str,
        provider: str,
        model: str,
        dimensions: int,
        top_k: int = 10,
        category: str | None = None,
        tags: Sequence[str] | None = None,
        entities: Sequence[str] | None = None,
        min_importance: int | None = None,
    ) -> Select[tuple[Memory, float]]:
        self.validate_scope(user_id, top_k)
        _validate_strategy(provider, model, dimensions)
        vector = validate_query_vector(query_vector, dimensions)
        distance = MemoryEmbedding.vector.cosine_distance(vector)

        # Ownership is a mandatory SQL predicate before distance ordering and LIMIT.
        statement = (
            select(
                Memory,
                distance.label("cosine_distance"),
                MemoryEmbedding.indexed_metadata_json,
            )
            .join(MemoryEmbedding, MemoryEmbedding.memory_id == Memory.id)
            .where(
                Memory.user_id == user_id,
                MemoryEmbedding.provider == provider,
                MemoryEmbedding.model == model,
                MemoryEmbedding.dimensions == dimensions,
                MemoryEmbedding.status == "completed",
                MemoryEmbedding.vector.is_not(None),
                MemoryEmbedding.input_version == EMBEDDING_INPUT_VERSION,
                MemoryEmbedding.indexed_input_version == EMBEDDING_INPUT_VERSION,
                MemoryEmbedding.indexed_source_fingerprint
                == MemoryEmbedding.source_fingerprint,
                MemoryEmbedding.indexed_provider == provider,
                MemoryEmbedding.indexed_model == model,
            )
        )
        metadata = MemoryEmbedding.indexed_metadata_json
        if category is not None:
            statement = statement.where(metadata["category"].as_string() == category)
        if tags:
            statement = statement.where(metadata.contains({"tags": list(tags)}))
        if entities:
            statement = statement.where(
                or_(
                    *(
                        metadata.contains({"entities": [{"name": entity}]})
                        for entity in entities
                    )
                )
            )
        if min_importance is not None:
            statement = statement.where(
                metadata["importance"].as_integer() >= min_importance
            )

        return statement.order_by(distance.asc(), Memory.id.asc()).limit(top_k)

    def search_by_vector(
        self,
        query_vector: Sequence[float],
        *,
        user_id: str,
        provider: str,
        model: str,
        dimensions: int,
        top_k: int = 10,
        category: str | None = None,
        tags: Sequence[str] | None = None,
        entities: Sequence[str] | None = None,
        min_importance: int | None = None,
    ) -> list[MemorySimilarityHit]:
        statement = self.build_search_statement(
            query_vector,
            user_id=user_id,
            provider=provider,
            model=model,
            dimensions=dimensions,
            top_k=top_k,
            category=category,
            tags=tags,
            entities=entities,
            min_importance=min_importance,
        )
        rows = self.session.execute(statement).all()
        return [
            MemorySimilarityHit(
                memory=memory,
                similarity=1.0 - float(distance),
                indexed_metadata=metadata or {},
            )
            for memory, distance, metadata in rows
        ]
