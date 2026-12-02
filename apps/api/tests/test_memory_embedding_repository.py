from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.core.config import settings
from app.models.base import Base
from app.models.memory import Memory
from app.models.memory_embedding import MemoryEmbedding
from app.models.memory_enrichment import MemoryEnrichment
from app.models.memory_enrichment_override import MemoryEnrichmentOverride
from app.repositories.memory_embedding_repository import MemoryEmbeddingRepository


def _make_session(tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'memory-embedding.db'}")
    Base.metadata.create_all(engine)
    return engine, Session(engine, expire_on_commit=False)


def _memory(session):
    memory = Memory(title="Title", content="Content", user_id="user-1")
    session.add(memory)
    session.commit()
    return memory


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


def test_manual_summary_is_used_while_enrichment_is_pending(tmp_path, monkeypatch):
    monkeypatch.setattr(settings, "embedding_provider", "openai")
    monkeypatch.setattr(settings, "openai_embedding_model", "text-embedding-3-small")
    monkeypatch.setattr(settings, "openai_embedding_dimensions", 3)
    engine, session = _make_session(tmp_path)
    try:
        memory = _memory(session)
        session.add(
            MemoryEnrichment(
                memory_id=memory.id,
                summary=None,
                category=None,
                memory_type=None,
                tags=[],
                entities=[],
                importance=None,
                schema_version="1",
                prompt_version="1",
                model="test",
                source_content_hash="a" * 64,
                status="pending",
            )
        )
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
        record = session.get(
            MemoryEmbedding, (memory.id, "openai", "text-embedding-3-small", 3)
        )
        assert record is not None
        assert "User summary" in repository.claim().input_text
        assert not hasattr(record, "input_text")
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
