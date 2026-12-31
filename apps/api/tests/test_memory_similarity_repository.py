from types import SimpleNamespace

import pytest
from sqlalchemy.dialects import postgresql

from app.core.config import OpenAIEmbeddingPricing, settings
from app.models.memory import Memory
from app.repositories.memory_similarity_repository import (
    MAX_SIMILARITY_TOP_K,
    MemorySimilarityRepository,
    validate_query_vector,
)
from app.services.embedding_cost import calculate_embedding_cost
from app.services.memory_similarity_service import MemorySimilarityService
from app.services.query_embedding_usage_service import QueryEmbeddingRateLimitExceeded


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
        query_embedding_usage_service_factory=NeverCreateEmbeddingService,
    )

    with pytest.raises(ValueError, match="query"):
        await service.search(" \n ", user_id="user-1")

    assert events == []


@pytest.mark.asyncio
async def test_similarity_service_embeds_before_opening_database_session():
    events = []

    class FakeUsageService:
        async def embed(self, text, *, user_id):
            events.append(("embed", text, user_id))
            return SimpleNamespace(
                vector=[1.0, 0.0],
                provider="openai",
                model="text-embedding-3-small",
                dimensions=2,
            )

    service = MemorySimilarityService(
        session_factory=lambda: FakeSession(events=events),
        query_embedding_usage_service_factory=FakeUsageService,
    )

    assert await service.search("search terms", user_id="user-1") == []
    assert events == [
        ("embed", "search terms", "user-1"),
        "session_open",
        "query",
        "session_close",
    ]


@pytest.mark.asyncio
async def test_similarity_service_forwards_all_retrieval_filters_after_embedding():
    events = []

    class FakeUsageService:
        async def embed(self, query, *, user_id):
            events.append(("embed", query, user_id))
            return SimpleNamespace(
                vector=[1.0, 0.0],
                provider="openai",
                model="returned-model",
                dimensions=2,
            )

    class CapturingRepository:
        def __init__(self, _session):
            pass

        @staticmethod
        def validate_scope(_user_id, _top_k):
            return None

        def search_by_vector(self, vector, **kwargs):
            events.append(("retrieve", vector, kwargs))
            return []

    from app.services import memory_similarity_service as module

    original = module.MemorySimilarityRepository
    module.MemorySimilarityRepository = CapturingRepository
    try:
        service = MemorySimilarityService(
            session_factory=lambda: FakeSession(events=events),
            query_embedding_usage_service_factory=FakeUsageService,
        )
        assert (
            await service.search(
                "search terms",
                user_id="authenticated-user",
                top_k=4,
                category="work",
                tags=["python"],
                entities=["Python"],
                min_importance=3,
            )
            == []
        )
    finally:
        module.MemorySimilarityRepository = original

    assert events[0] == ("embed", "search terms", "authenticated-user")
    assert events[1] == "session_open"
    assert events[2] == (
        "retrieve",
        [1.0, 0.0],
        {
            "user_id": "authenticated-user",
            "provider": "openai",
            "model": "returned-model",
            "dimensions": 2,
            "top_k": 4,
            "category": "work",
            "tags": ["python"],
            "entities": ["Python"],
            "min_importance": 3,
        },
    )


@pytest.mark.asyncio
async def test_similarity_service_does_not_retrieve_after_rate_limit_rejection():
    events = []

    class RateLimitedUsageService:
        async def embed(self, _query, *, user_id):
            events.append(("rate_limited", user_id))
            raise QueryEmbeddingRateLimitExceeded(12)

    def session_factory():
        events.append("retrieval_session_open")
        return FakeSession(events=events)

    service = MemorySimilarityService(
        session_factory=session_factory,
        query_embedding_usage_service_factory=RateLimitedUsageService,
    )
    with pytest.raises(QueryEmbeddingRateLimitExceeded):
        await service.search("search terms", user_id="user-1")
    assert events == [("rate_limited", "user-1")]


def test_query_usage_service_factory_passes_openai_pricing(monkeypatch):
    pricing = {"configured-model": OpenAIEmbeddingPricing(input_per_million="0.5")}
    monkeypatch.setattr(settings, "embedding_provider", "openai")
    monkeypatch.setattr(settings, "openai_embedding_model", "configured-model")
    monkeypatch.setattr(settings, "openai_embedding_model_pricing", pricing)
    monkeypatch.setattr(settings, "openai_embedding_pricing_version", "catalog-v3")

    usage_service = MemorySimilarityService._create_query_embedding_usage_service()

    assert usage_service.provider == "openai"
    assert usage_service.requested_model == "configured-model"
    assert usage_service.pricing == pricing
    assert usage_service.pricing_version == "catalog-v3"


def test_local_query_usage_service_gets_no_openai_pricing(monkeypatch):
    local_model = "same-name-as-openai-model"
    pricing = {local_model: OpenAIEmbeddingPricing(input_per_million="0.5")}
    monkeypatch.setattr(settings, "embedding_provider", "sentence-transformers")
    monkeypatch.setattr(settings, "sentence_transformers_model", local_model)
    monkeypatch.setattr(settings, "openai_embedding_model_pricing", pricing)
    monkeypatch.setattr(settings, "openai_embedding_pricing_version", "catalog-v3")

    usage_service = MemorySimilarityService._create_query_embedding_usage_service()
    estimate = calculate_embedding_cost(
        local_model,
        1000,
        usage_service.pricing,
        usage_service.pricing_version or "unconfigured",
    )

    assert usage_service.provider == "sentence-transformers"
    assert usage_service.requested_model == local_model
    assert usage_service.pricing == {}
    assert usage_service.pricing_version is None
    assert estimate.amount is None
    assert estimate.input_per_million is None
