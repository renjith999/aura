import asyncio
from threading import Event

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.services import memory_embedding_tasks as embedding_tasks


def test_application_worker_starts_and_stops_with_lifespan(monkeypatch):
    started = {"enrichment": Event(), "embedding": Event()}
    stopped = {"enrichment": Event(), "embedding": Event()}

    def held_worker(name):
        async def run():
            started[name].set()
            try:
                await asyncio.Event().wait()
            finally:
                stopped[name].set()

        return run

    monkeypatch.setattr(
        "app.main.run_memory_enrichment_worker", held_worker("enrichment")
    )
    monkeypatch.setattr(
        "app.main.run_memory_embedding_worker", held_worker("embedding")
    )

    with TestClient(app):
        assert started["enrichment"].wait(timeout=2)
        assert started["embedding"].wait(timeout=2)

    assert stopped["enrichment"].wait(timeout=2)
    assert stopped["embedding"].wait(timeout=2)


@pytest.mark.asyncio
async def test_embedding_worker_cancels_all_configured_slots(
    monkeypatch,
):
    from app.core.config import settings

    monkeypatch.setattr(settings, "embedding_worker_concurrency", 2)
    monkeypatch.setattr(embedding_tasks, "POLL_INTERVAL_SECONDS", 0.01)
    started_count = 0
    cancelled_count = 0
    sync_calls = 0
    expired_attempt_checks = 0
    all_started = asyncio.Event()
    maintenance_ran = asyncio.Event()
    never_release = asyncio.Event()

    class FakeSession:
        def __enter__(self):
            return self

        def __exit__(self, *_exc_info):
            return False

    class FakeRepository:
        def __init__(self, _session):
            pass

        def synchronize_all(self):
            nonlocal sync_calls
            sync_calls += 1
            return 0

        def fail_expired_final_attempts(self):
            nonlocal expired_attempt_checks
            expired_attempt_checks += 1
            if expired_attempt_checks >= 2:
                maintenance_ran.set()
            return 0

    monkeypatch.setattr(embedding_tasks, "SessionLocal", FakeSession)
    monkeypatch.setattr(embedding_tasks, "MemoryEmbeddingRepository", FakeRepository)

    async def blocking_process():
        nonlocal started_count, cancelled_count
        started_count += 1
        if started_count == 2:
            all_started.set()
        try:
            await never_release.wait()
        except asyncio.CancelledError:
            cancelled_count += 1
            raise
        return False

    monkeypatch.setattr(embedding_tasks, "process_memory_embedding", blocking_process)
    worker = asyncio.create_task(embedding_tasks.run_memory_embedding_worker())
    await asyncio.wait_for(all_started.wait(), timeout=2)
    await asyncio.wait_for(maintenance_ran.wait(), timeout=2)
    worker.cancel()
    with pytest.raises(asyncio.CancelledError):
        await worker

    assert started_count == 2
    assert cancelled_count == 2
    assert sync_calls == 1
    assert expired_attempt_checks >= 2
