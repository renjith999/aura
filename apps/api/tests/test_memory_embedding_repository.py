import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.core.config import settings
from app.models.base import Base
from app.models.memory import Memory
from app.models.memory_embedding import MemoryEmbedding
from app.models.memory_enrichment import MemoryEnrichment
from app.models.memory_enrichment_override import MemoryEnrichmentOverride
from app.repositories.memory_embedding_repository import MemoryEmbeddingRepository
from app.services.embedding_input import build_embedding_input


def _make_session(tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'memory-embedding.db'}")
    Base.metadata.create_all(engine)
    return engine, Session(engine, expire_on_commit=False)


def _memory(session):
    memory = Memory(title="Title", content="Content", user_id="user-1")
    session.add(memory)
    session.commit()
    return memory


def _add_enrichment(session, memory, status, summary):
    session.add(
        MemoryEnrichment(
            memory_id=memory.id,
            summary=summary,
            category=None,
            memory_type=None,
            tags=[],
            entities=[],
            importance=None,
            schema_version="1",
            prompt_version="1",
            model="test",
            source_content_hash="a" * 64,
            status=status,
        )
    )


def test_create_claim_and_complete_embedding(tmp_path, monkeypatch):
    monkeypatch.setattr(settings, "embedding_provider", "openai")
    monkeypatch.setattr(settings, "openai_embedding_model", "text-embedding-3-small")
    monkeypatch.setattr(settings, "openai_embedding_dimensions", 3)
    engine, session = _make_session(tmp_path)
    try:
        memory = _memory(session)
        repository = MemoryEmbeddingRepository(session)
        assert repository.enqueue_for_memory(memory.id)
        session.commit()

        claim = repository.claim()
        assert claim is not None
        assert claim.provider == "openai"
        assert claim.dimensions == 3
        assert "Title" in claim.input_text
        assert "Content" in claim.input_text
        assert "Summary:" not in claim.input_text
        assert memory.content == "Content"

        assert repository.complete(
            claim, [0.1, 0.2, 0.3], "openai", "text-embedding-3-small", 3
        )
        record = session.get(
            MemoryEmbedding, (memory.id, "openai", "text-embedding-3-small", 3)
        )
        assert record is not None
        assert record.status == "completed"
        assert record.vector == [0.1, 0.2, 0.3]
        assert not repository.enqueue_for_memory(memory.id)
        session.commit()
    finally:
        session.close()
        Base.metadata.drop_all(engine)
        engine.dispose()


def test_stale_claim_cannot_replace_vector_after_title_change(tmp_path, monkeypatch):
    monkeypatch.setattr(settings, "embedding_provider", "openai")
    monkeypatch.setattr(settings, "openai_embedding_model", "text-embedding-3-small")
    monkeypatch.setattr(settings, "openai_embedding_dimensions", 3)
    engine, session = _make_session(tmp_path)
    try:
        memory = _memory(session)
        repository = MemoryEmbeddingRepository(session)
        repository.enqueue_for_memory(memory.id)
        session.commit()
        claim = repository.claim()
        assert claim is not None

        memory.title = "Newer title"
        repository.enqueue_for_memory(memory.id)
        session.commit()

        assert not repository.complete(
            claim, [0.1, 0.2, 0.3], "openai", "text-embedding-3-small", 3
        )
        record = session.get(
            MemoryEmbedding, (memory.id, "openai", "text-embedding-3-small", 3)
        )
        assert record is not None
        assert record.status == "pending"
        assert record.source_fingerprint != claim.source_fingerprint
    finally:
        session.close()
        Base.metadata.drop_all(engine)
        engine.dispose()


@pytest.mark.parametrize("status", ["pending", "completed", "failed"])
def test_manual_summary_takes_precedence_for_all_enrichment_states(
    tmp_path, monkeypatch, status
):
    monkeypatch.setattr(settings, "embedding_provider", "openai")
    monkeypatch.setattr(settings, "openai_embedding_model", "text-embedding-3-small")
    monkeypatch.setattr(settings, "openai_embedding_dimensions", 3)
    engine, session = _make_session(tmp_path)
    try:
        memory = _memory(session)
        _add_enrichment(session, memory, status, "AI summary")
        session.add(
            MemoryEnrichmentOverride(
                memory_id=memory.id,
                overrides={"summary": "User summary"},
            )
        )
        session.commit()

        repository = MemoryEmbeddingRepository(session)
        repository.enqueue_for_memory(memory.id)
        session.commit()
        claim = repository.claim()
        assert claim is not None
        record = session.get(
            MemoryEmbedding, (memory.id, "openai", "text-embedding-3-small", 3)
        )
        assert record is not None
        assert "User summary" in claim.input_text
        assert "AI summary" not in claim.input_text
        assert (
            claim.source_fingerprint
            == build_embedding_input(
                memory.title, memory.content, "User summary"
            ).source_fingerprint
        )
        assert not hasattr(record, "input_text")
    finally:
        session.close()
        Base.metadata.drop_all(engine)
        engine.dispose()


@pytest.mark.parametrize(
    ("status", "expected_summary"),
    [("pending", False), ("completed", True), ("failed", False)],
)
def test_ai_summary_is_only_used_after_completed_enrichment(
    tmp_path, monkeypatch, status, expected_summary
):
    monkeypatch.setattr(settings, "embedding_provider", "openai")
    monkeypatch.setattr(settings, "openai_embedding_model", "text-embedding-3-small")
    monkeypatch.setattr(settings, "openai_embedding_dimensions", 3)
    engine, session = _make_session(tmp_path)
    try:
        memory = _memory(session)
        _add_enrichment(session, memory, status, "Generated AI summary")
        session.commit()

        repository = MemoryEmbeddingRepository(session)
        assert repository.enqueue_for_memory(memory.id)
        session.commit()
        claim = repository.claim()

        assert claim is not None
        assert (
            "Summary:\nGenerated AI summary" in claim.input_text
        ) is expected_summary
        assert memory.content == "Content"
    finally:
        session.close()
        Base.metadata.drop_all(engine)
        engine.dispose()


def test_embedding_strategies_coexist_for_one_memory(tmp_path, monkeypatch):
    monkeypatch.setattr(settings, "embedding_provider", "openai")
    monkeypatch.setattr(settings, "openai_embedding_model", "text-embedding-3-small")
    monkeypatch.setattr(settings, "openai_embedding_dimensions", 3)
    engine, session = _make_session(tmp_path)
    try:
        memory = _memory(session)
        repository = MemoryEmbeddingRepository(session)
        assert repository.enqueue_for_memory(memory.id)
        session.commit()
        assert repository.complete(
            repository.claim(), [0.1, 0.2, 0.3], "openai", "text-embedding-3-small", 3
        )

        monkeypatch.setattr(
            settings, "openai_embedding_model", "text-embedding-3-large"
        )
        assert repository.enqueue_for_memory(memory.id)
        session.commit()
        records = list(session.query(MemoryEmbedding).all())
        assert len(records) == 2
        assert {record.model for record in records} == {
            "text-embedding-3-small",
            "text-embedding-3-large",
        }
        previous = next(record for record in records if record.model.endswith("small"))
        assert previous.vector == [0.1, 0.2, 0.3]
        assert previous.status == "completed"
    finally:
        session.close()
        Base.metadata.drop_all(engine)
        engine.dispose()
