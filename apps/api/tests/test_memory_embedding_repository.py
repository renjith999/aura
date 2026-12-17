import hashlib
from datetime import UTC, datetime, timedelta

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.core.config import settings
from app.models.base import Base
from app.models.memory import Memory
from app.models.memory_embedding import MemoryEmbedding
from app.models.memory_embedding_attempt import MemoryEmbeddingAttempt
from app.models.memory_enrichment import MemoryEnrichment
from app.models.memory_enrichment_override import MemoryEnrichmentOverride
from app.repositories.memory_embedding_repository import (
    LEASE_SECONDS,
    MAX_ATTEMPTS,
    MemoryEmbeddingRepository,
)
from app.repositories.memory_enrichment_repository import MemoryEnrichmentRepository
from app.schemas.memory_enrichment import MemoryEnrichmentV1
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


def _configure_openai(monkeypatch):
    monkeypatch.setattr(settings, "embedding_provider", "openai")
    monkeypatch.setattr(settings, "openai_embedding_model", "text-embedding-3-small")
    monkeypatch.setattr(settings, "openai_embedding_dimensions", 3)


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

        assert not repository.complete(
            claim, [0.1, 0.2, 0.3], "openai", "text-embedding-3-small", 3
        )
        attempt = (
            session.query(MemoryEmbeddingAttempt)
            .filter_by(claim_token=claim.claim_token)
            .one()
        )
        assert attempt.indexing_outcome == "indexed"
    finally:
        session.close()
        Base.metadata.drop_all(engine)
        engine.dispose()


def test_stale_claim_cannot_replace_vector_after_title_change(tmp_path, monkeypatch):
    _configure_openai(monkeypatch)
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


def test_stale_source_fingerprint_rejects_completion_without_prior_enqueue(
    tmp_path, monkeypatch
):
    _configure_openai(monkeypatch)
    engine, session = _make_session(tmp_path)
    try:
        memory = _memory(session)
        repository = MemoryEmbeddingRepository(session)
        repository.enqueue_for_memory(memory.id)
        session.commit()
        claim = repository.claim()
        assert claim is not None

        memory.title = "Changed without enqueue"
        session.commit()
        assert not repository.complete(
            claim, [0.1, 0.2, 0.3], "openai", "text-embedding-3-small", 3
        )
        record = session.get(
            MemoryEmbedding, (memory.id, "openai", "text-embedding-3-small", 3)
        )
        assert record.status == "pending"
        assert record.source_fingerprint != claim.source_fingerprint
        assert record.vector is None
    finally:
        session.close()
        Base.metadata.drop_all(engine)
        engine.dispose()


@pytest.mark.parametrize("status", ["pending", "completed", "failed"])
def test_manual_summary_takes_precedence_for_all_enrichment_states(
    tmp_path, monkeypatch, status
):
    _configure_openai(monkeypatch)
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
    _configure_openai(monkeypatch)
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


def test_enrichment_completion_with_manual_summary_does_not_reembed(
    tmp_path, monkeypatch
):
    _configure_openai(monkeypatch)
    engine, session = _make_session(tmp_path)
    try:
        memory = _memory(session)
        _add_enrichment(session, memory, "pending", "Pending AI summary")
        enrichment = session.get(MemoryEnrichment, memory.id)
        assert enrichment is not None
        enrichment.source_content_hash = hashlib.sha256(
            memory.content.encode("utf-8")
        ).hexdigest()
        session.add(
            MemoryEnrichmentOverride(
                memory_id=memory.id,
                overrides={"summary": "Effective manual summary"},
            )
        )
        session.commit()

        repository = MemoryEmbeddingRepository(session)
        assert repository.enqueue_for_memory(memory.id)
        session.commit()
        claim = repository.claim()
        assert claim is not None
        assert "Effective manual summary" in claim.input_text
        assert repository.complete(
            claim, [0.1, 0.2, 0.3], "openai", "text-embedding-3-small", 3
        )

        record = session.get(
            MemoryEmbedding,
            (memory.id, "openai", "text-embedding-3-small", 3),
        )
        assert record is not None
        prior_fingerprint = record.source_fingerprint
        enrichment_repository = MemoryEnrichmentRepository(session)
        enrichment_claim = enrichment_repository.claim(memory_id=memory.id)
        assert enrichment_claim is not None
        assert enrichment_repository.complete(
            enrichment_claim,
            MemoryEnrichmentV1(
                summary="New AI summary remains overridden",
                category=None,
                memory_type=None,
                tags=[],
                entities=[],
                importance=None,
            ),
            schema_version="1",
            prompt_version="1",
            model="test",
        )

        session.refresh(record)
        assert record.status == "completed"
        assert record.source_fingerprint == prior_fingerprint
        assert record.indexed_source_fingerprint == prior_fingerprint
        assert record.vector == [0.1, 0.2, 0.3]
    finally:
        session.close()
        Base.metadata.drop_all(engine)
        engine.dispose()


def test_enrichment_completion_with_new_effective_summary_requeues_embedding(
    tmp_path, monkeypatch
):
    _configure_openai(monkeypatch)
    engine, session = _make_session(tmp_path)
    try:
        memory = _memory(session)
        _add_enrichment(session, memory, "pending", "Pending AI summary")
        enrichment = session.get(MemoryEnrichment, memory.id)
        assert enrichment is not None
        enrichment.source_content_hash = hashlib.sha256(
            memory.content.encode("utf-8")
        ).hexdigest()
        session.commit()

        embedding_repository = MemoryEmbeddingRepository(session)
        assert embedding_repository.enqueue_for_memory(memory.id)
        session.commit()
        embedding_claim = embedding_repository.claim()
        assert embedding_claim is not None
        assert "Summary:" not in embedding_claim.input_text
        assert embedding_repository.complete(
            embedding_claim,
            [0.1, 0.2, 0.3],
            "openai",
            "text-embedding-3-small",
            3,
        )
        record = session.get(
            MemoryEmbedding,
            (memory.id, "openai", "text-embedding-3-small", 3),
        )
        assert record is not None
        old_fingerprint = record.indexed_source_fingerprint

        enrichment_repository = MemoryEnrichmentRepository(session)
        enrichment_claim = enrichment_repository.claim(memory_id=memory.id)
        assert enrichment_claim is not None
        assert enrichment_repository.complete(
            enrichment_claim,
            MemoryEnrichmentV1(
                summary="New effective AI summary",
                category=None,
                memory_type=None,
                tags=[],
                entities=[],
                importance=None,
            ),
            schema_version="1",
            prompt_version="1",
            model="test",
        )

        session.refresh(record)
        expected = build_embedding_input(
            memory.title, memory.content, "New effective AI summary"
        )
        assert record.status == "pending"
        assert record.source_fingerprint == expected.source_fingerprint
        assert record.source_fingerprint != old_fingerprint
        assert record.indexed_source_fingerprint == old_fingerprint
        assert record.vector == [0.1, 0.2, 0.3]
    finally:
        session.close()
        Base.metadata.drop_all(engine)
        engine.dispose()


def test_embedding_strategies_coexist_for_one_memory(tmp_path, monkeypatch):
    _configure_openai(monkeypatch)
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


def test_retry_schedule_persists_across_sessions(tmp_path, monkeypatch):
    _configure_openai(monkeypatch)
    monkeypatch.setattr(
        "app.repositories.memory_embedding_repository.random.uniform",
        lambda *_: 1.0,
    )
    engine, session = _make_session(tmp_path)
    now = datetime(2026, 1, 1, tzinfo=UTC)
    try:
        memory = _memory(session)
        repository = MemoryEmbeddingRepository(session)
        repository.enqueue_for_memory(memory.id, now)
        session.commit()
        claim = repository.claim(now)
        assert claim is not None and claim.attempt_count == 1
        assert repository.fail(claim, "temporary_error", retryable=True, now=now)
        retry_at = session.get(
            MemoryEmbedding,
            (memory.id, "openai", "text-embedding-3-small", 3),
        ).next_retry_at
        assert retry_at.replace(tzinfo=UTC) == now + timedelta(seconds=5)
        session.close()

        with Session(engine, expire_on_commit=False) as restarted_session:
            restarted_repository = MemoryEmbeddingRepository(restarted_session)
            assert restarted_repository.claim(now + timedelta(seconds=4)) is None
            retry_claim = restarted_repository.claim(now + timedelta(seconds=5))
            assert retry_claim is not None
            assert retry_claim.attempt_count == 2
    finally:
        if session.is_active:
            session.close()
        Base.metadata.drop_all(engine)
        engine.dispose()


def test_expired_lease_is_reclaimed_with_a_new_token(tmp_path, monkeypatch):
    _configure_openai(monkeypatch)
    engine, session = _make_session(tmp_path)
    now = datetime(2026, 1, 1, tzinfo=UTC)
    try:
        memory = _memory(session)
        repository = MemoryEmbeddingRepository(session)
        repository.enqueue_for_memory(memory.id, now)
        session.commit()
        first_claim = repository.claim(now)
        assert first_claim is not None

        reclaimed = repository.claim(now + timedelta(seconds=LEASE_SECONDS))
        assert reclaimed is not None
        assert reclaimed.attempt_count == 2
        assert reclaimed.claim_token != first_claim.claim_token
    finally:
        session.close()
        Base.metadata.drop_all(engine)
        engine.dispose()


def test_maximum_attempts_end_in_observable_terminal_failure(tmp_path, monkeypatch):
    _configure_openai(monkeypatch)
    monkeypatch.setattr(
        "app.repositories.memory_embedding_repository.random.uniform",
        lambda *_: 1.0,
    )
    engine, session = _make_session(tmp_path)
    now = datetime(2026, 1, 1, tzinfo=UTC)
    try:
        memory = _memory(session)
        repository = MemoryEmbeddingRepository(session)
        repository.enqueue_for_memory(memory.id, now)
        session.commit()

        for attempt in range(1, MAX_ATTEMPTS + 1):
            claim = repository.claim(now)
            assert claim is not None and claim.attempt_count == attempt
            assert repository.fail(
                claim, "provider_unavailable", retryable=True, now=now
            )
            record = session.get(
                MemoryEmbedding,
                (memory.id, "openai", "text-embedding-3-small", 3),
            )
            if attempt < MAX_ATTEMPTS:
                assert record.next_retry_at is not None
                now = record.next_retry_at + timedelta(seconds=1)
            else:
                assert record.status == "failed"
                assert record.last_error == "provider_unavailable"
                assert record.next_retry_at is None

        assert repository.claim(now + timedelta(days=1)) is None
    finally:
        session.close()
        Base.metadata.drop_all(engine)
        engine.dispose()


def test_replaced_claim_token_rejects_stale_completion_and_failure(
    tmp_path, monkeypatch
):
    _configure_openai(monkeypatch)
    engine, session = _make_session(tmp_path)
    now = datetime(2026, 1, 1, tzinfo=UTC)
    try:
        memory = _memory(session)
        repository = MemoryEmbeddingRepository(session)
        repository.enqueue_for_memory(memory.id, now)
        session.commit()
        stale_claim = repository.claim(now)
        assert stale_claim is not None
        current_claim = repository.claim(now + timedelta(seconds=LEASE_SECONDS))
        assert current_claim is not None

        assert not repository.complete(
            stale_claim, [0.1, 0.2, 0.3], "openai", "text-embedding-3-small", 3
        )
        assert not repository.fail(stale_claim, "late_error", retryable=False, now=now)
        record = session.get(
            MemoryEmbedding, (memory.id, "openai", "text-embedding-3-small", 3)
        )
        assert record.status == "processing"
        assert record.claim_token == current_claim.claim_token
        assert record.vector is None
    finally:
        session.close()
        Base.metadata.drop_all(engine)
        engine.dispose()


def test_stale_canonical_input_version_cannot_be_claimed(tmp_path, monkeypatch):
    _configure_openai(monkeypatch)
    engine, session = _make_session(tmp_path)
    now = datetime(2026, 1, 1, tzinfo=UTC)
    try:
        memory = _memory(session)
        repository = MemoryEmbeddingRepository(session)
        repository.enqueue_for_memory(memory.id, now)
        session.commit()
        record = session.get(
            MemoryEmbedding, (memory.id, "openai", "text-embedding-3-small", 3)
        )
        record.input_version = "memory-v0"
        session.commit()

        assert repository.claim(now) is None
        assert record.status == "pending"
        assert record.input_version == "memory-v1"
        assert record.claim_token is None
    finally:
        session.close()
        Base.metadata.drop_all(engine)
        engine.dispose()


def test_stale_canonical_input_version_rejects_completion(tmp_path, monkeypatch):
    _configure_openai(monkeypatch)
    engine, session = _make_session(tmp_path)
    try:
        memory = _memory(session)
        repository = MemoryEmbeddingRepository(session)
        repository.enqueue_for_memory(memory.id)
        session.commit()
        claim = repository.claim()
        assert claim is not None

        record = session.get(
            MemoryEmbedding, (memory.id, "openai", "text-embedding-3-small", 3)
        )
        record.input_version = "memory-v2"
        session.commit()
        assert not repository.complete(
            claim, [0.1, 0.2, 0.3], "openai", "text-embedding-3-small", 3
        )
        assert record.status == "pending"
        assert record.input_version == "memory-v1"
        assert record.vector is None
    finally:
        session.close()
        Base.metadata.drop_all(engine)
        engine.dispose()
