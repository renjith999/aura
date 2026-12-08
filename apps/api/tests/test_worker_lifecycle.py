import asyncio
from threading import Event

from fastapi.testclient import TestClient

from app.main import app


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
