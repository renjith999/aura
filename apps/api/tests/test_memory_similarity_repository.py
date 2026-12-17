from types import SimpleNamespace

import pytest
from sqlalchemy.dialects import postgresql

from app.models.memory import Memory
from app.repositories.memory_similarity_repository import (
    MAX_SIMILARITY_TOP_K,
    MemorySimilarityRepository,
    validate_query_vector,
)
from app.services.embedding_service import EmbeddingResult
from app.services.memory_similarity_service import MemorySimilarityService


class FakeSession:
    def __init__(self, rows=(), events=None):
        self.rows = list(rows)
        self.events = events if events is not None else []
        self.statement = None

    def execute(self, statement):
        self.statement = statement
        self.events.append("query")
        return SimpleNamespace(all=lambda: self.rows)

    def __enter__(self):
        self.events.append("session_open")
        return self

    def __exit__(self, *_exc_info):
        self.events.append("session_close")
        return False


def test_search_converts_distance_to_similarity_and_returns_no_matches_empty():
    first = Memory(id="memory-1", title="Nearest")
    second = Memory(id="memory-2", title="Next")
    session = FakeSession([(first, 0.0, {"category": "work"}), (second, 0.25, {})])
    repository = MemorySimilarityRepository(session)

    results = repository.search_by_vector(
        [1.0, 0.0],
        user_id="user-1",
        provider="openai",
        model="text-embedding-3-small",
        dimensions=2,
    )

    assert [(hit.memory.id, hit.similarity) for hit in results] == [
        ("memory-1", 1.0),
        ("memory-2", 0.75),
    ]
    assert results[0].indexed_metadata == {"category": "work"}
    assert (
        MemorySimilarityRepository(FakeSession()).search_by_vector(
            [1.0, 0.0],
            user_id="user-1",
            provider="openai",
            model="text-embedding-3-small",
            dimensions=2,
        )
        == []
    )


def test_statement_scopes_before_limit_and_combines_effective_metadata_filters():
    session = FakeSession()
    statement = MemorySimilarityRepository(session).build_search_statement(
        [1.0, 0.0],
        user_id="user-1",
        provider="openai",
        model="text-embedding-3-small",
        dimensions=2,
        top_k=8,
        category="technology",
        tags=["python", "database"],
        entities=["Python", "Rust"],
        min_importance=3,
    )
    sql = str(statement.compile(dialect=postgresql.dialect()))
    normalized_sql = " ".join(sql.split())

    assert "memories.user_id =" in normalized_sql
    assert "memory_embeddings.status =" in normalized_sql
    fingerprint_predicate = (
        "memory_embeddings.indexed_source_fingerprint = "
        "memory_embeddings.source_fingerprint"
    )
    assert fingerprint_predicate in normalized_sql
    assert "memory_embeddings.indexed_input_version =" in normalized_sql
    assert "memory_embeddings.indexed_metadata_json @>" in normalized_sql
    assert "memory_embeddings.indexed_metadata_json ->>" in normalized_sql
    assert "memory_embeddings.vector <=>" in normalized_sql
    assert "ORDER BY" in normalized_sql
    assert "memories.id ASC" in normalized_sql
    assert "LIMIT" in normalized_sql
    assert normalized_sql.index("WHERE") < normalized_sql.index("ORDER BY")
    assert normalized_sql.index("ORDER BY") < normalized_sql.index("LIMIT")


@pytest.mark.parametrize(
    ("vector", "dimensions"),
    [
        ([], 2),
        ([1.0], 2),
        ([1.0, float("nan")], 2),
        ([1.0, float("inf")], 2),
        ([0.0, 0.0], 2),
    ],
)
def test_rejects_invalid_query_vectors(vector, dimensions):
    with pytest.raises(ValueError):
        validate_query_vector(vector, dimensions)


@pytest.mark.parametrize("user_id", ["", "   ", None])
def test_rejects_blank_user_id_before_database_query(user_id):
    session = FakeSession()
    repository = MemorySimilarityRepository(session)

    with pytest.raises(ValueError, match="user_id"):
        repository.search_by_vector(
            [1.0, 0.0],
            user_id=user_id,
            provider="openai",
            model="text-embedding-3-small",
            dimensions=2,
        )

    assert session.statement is None


@pytest.mark.parametrize("top_k", [0, -1, MAX_SIMILARITY_TOP_K + 1, True, 1.5])
def test_rejects_top_k_outside_integer_bounds(top_k):
    with pytest.raises(ValueError, match="top_k"):
        MemorySimilarityRepository(FakeSession()).search_by_vector(
            [1.0, 0.0],
            user_id="user-1",
            provider="openai",
            model="text-embedding-3-small",
            dimensions=2,
            top_k=top_k,
        )


@pytest.mark.asyncio
async def test_similarity_service_rejects_blank_query_before_embedding():
    events = []

    class NeverCreateEmbeddingService:
        def __init__(self):
            events.append("embedding_service_created")

    service = MemorySimilarityService(
        session_factory=lambda: FakeSession(events=events),
        embedding_service_factory=NeverCreateEmbeddingService,
    )

    with pytest.raises(ValueError, match="query"):
        await service.search(" \n ", user_id="user-1")

    assert events == []


@pytest.mark.asyncio
async def test_similarity_service_embeds_before_opening_database_session():
    events = []

    class FakeEmbeddingService:
        async def embed(self, text):
            events.append(("embed", text))
            return EmbeddingResult(
                vector=[1.0, 0.0],
                provider="openai",
                model="text-embedding-3-small",
                dimensions=2,
            )

        async def aclose(self):
            events.append("client_closed")

    service = MemorySimilarityService(
        session_factory=lambda: FakeSession(events=events),
        embedding_service_factory=FakeEmbeddingService,
    )

    assert await service.search("search terms", user_id="user-1") == []
    assert events == [
        ("embed", "search terms"),
        "client_closed",
        "session_open",
        "query",
        "session_close",
    ]
