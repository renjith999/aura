from types import SimpleNamespace

import pytest

from app.core.config import settings
from app.services.embedding_service import EmbeddingProviderError, EmbeddingService


class FakeLocalModel:
    def __init__(self, values):
        self.values = values

    def encode(self, _text, **_kwargs):
        return SimpleNamespace(tolist=lambda: self.values)


@pytest.mark.asyncio
async def test_local_embedding_checks_configured_dimensions(monkeypatch):
    monkeypatch.setattr(settings, "embedding_provider", "sentence-transformers")
    monkeypatch.setattr(settings, "sentence_transformers_model", "local-test")
    monkeypatch.setattr(settings, "sentence_transformers_dimensions", 3)
    service = EmbeddingService()
    service._local_model = FakeLocalModel([0.1, 0.2, 0.3])

    result = await service.embed("test input")

    assert result.dimensions == 3
    assert result.vector == [0.1, 0.2, 0.3]


@pytest.mark.asyncio
async def test_local_embedding_rejects_wrong_configured_dimensions(monkeypatch):
    monkeypatch.setattr(settings, "embedding_provider", "sentence-transformers")
    monkeypatch.setattr(settings, "sentence_transformers_model", "local-test")
    monkeypatch.setattr(settings, "sentence_transformers_dimensions", 3)
    service = EmbeddingService()
    service._local_model = FakeLocalModel([0.1, 0.2])

    with pytest.raises(EmbeddingProviderError, match="unexpected dimension"):
        await service.embed("test input")
