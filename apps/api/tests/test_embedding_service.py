from types import SimpleNamespace
from unittest.mock import AsyncMock, Mock

import httpx
import pytest
from openai import APIConnectionError, APIStatusError, APITimeoutError, RateLimitError
from pydantic import SecretStr

from app.core.config import settings
from app.services.embedding_service import (
    EmbeddingConfigurationError,
    EmbeddingProviderError,
    EmbeddingService,
)


class FakeLocalModel:
    def __init__(self, values):
        self.values = values

    def encode(self, _text, **_kwargs):
        return SimpleNamespace(tolist=lambda: self.values)


def _openai_client(result=None, side_effect=None):
    create = AsyncMock(return_value=result, side_effect=side_effect)
    return SimpleNamespace(embeddings=SimpleNamespace(create=create))


def _openai_error_response(status_code):
    request = httpx.Request("POST", "https://api.openai.com/v1/embeddings")
    return httpx.Response(status_code, request=request)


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


@pytest.mark.asyncio
async def test_openai_embedding_uses_injected_client_and_config(monkeypatch):
    monkeypatch.setattr(settings, "embedding_provider", "openai")
    monkeypatch.setattr(settings, "openai_embedding_model", "embedding-test-model")
    monkeypatch.setattr(settings, "openai_embedding_dimensions", 3)
    client = _openai_client(
        SimpleNamespace(
            data=[SimpleNamespace(embedding=[0.1, 0.2, 0.3])],
            model="embedding-test-model",
            usage=SimpleNamespace(prompt_tokens=17, total_tokens=17),
            _request_id="req-embedding-test",
        )
    )

    result = await EmbeddingService(client=client).embed("A test memory")

    client.embeddings.create.assert_awaited_once_with(
        input="A test memory",
        model="embedding-test-model",
        dimensions=3,
    )
    assert result.vector == [0.1, 0.2, 0.3]
    assert result.provider == "openai"
    assert result.model == "embedding-test-model"
    assert result.dimensions == 3
    assert result.input_tokens == 17
    assert result.total_tokens == 17
    assert result.request_id == "req-embedding-test"


@pytest.mark.asyncio
async def test_openai_embedding_uses_configured_model_when_response_omits_it(
    monkeypatch,
):
    monkeypatch.setattr(settings, "embedding_provider", "openai")
    monkeypatch.setattr(settings, "openai_embedding_model", "configured-model")
    monkeypatch.setattr(settings, "openai_embedding_dimensions", 2)
    client = _openai_client(
        SimpleNamespace(data=[SimpleNamespace(embedding=[0.25, 0.75])])
    )

    result = await EmbeddingService(client=client).embed("query")

    assert result.model == "configured-model"
    assert result.input_tokens is None
    assert result.request_id is None


@pytest.mark.asyncio
async def test_openai_client_uses_secret_timeout_and_disables_sdk_retries(
    monkeypatch, caplog
):
    monkeypatch.setattr(settings, "embedding_provider", "openai")
    monkeypatch.setattr(settings, "openai_api_key", SecretStr("test-secret-key"))
    constructor = Mock(return_value=object())
    monkeypatch.setattr("app.services.embedding_service.AsyncOpenAI", constructor)

    EmbeddingService()

    constructor.assert_called_once_with(
        api_key="test-secret-key",
        timeout=40.0,
        max_retries=0,
    )
    assert "test-secret-key" not in caplog.text


@pytest.mark.asyncio
async def test_embedding_service_closes_only_owned_async_openai_client(monkeypatch):
    monkeypatch.setattr(settings, "embedding_provider", "openai")
    monkeypatch.setattr(settings, "openai_api_key", SecretStr("test-secret-key"))
    owned_client = _openai_client()
    owned_client.close = AsyncMock()
    constructor = Mock(return_value=owned_client)
    monkeypatch.setattr("app.services.embedding_service.AsyncOpenAI", constructor)

    service = EmbeddingService()
    await service.aclose()
    owned_client.close.assert_awaited_once()

    injected_client = _openai_client()
    injected_client.close = AsyncMock()
    injected_service = EmbeddingService(client=injected_client)
    await injected_service.aclose()
    injected_client.close.assert_not_awaited()


def test_openai_client_requires_api_key_when_not_injected(monkeypatch):
    monkeypatch.setattr(settings, "embedding_provider", "openai")
    monkeypatch.setattr(settings, "openai_api_key", SecretStr(""))

    with pytest.raises(EmbeddingConfigurationError, match="OPENAI_API_KEY is required"):
        EmbeddingService()


@pytest.mark.asyncio
async def test_openai_embedding_rejects_blank_input(monkeypatch):
    monkeypatch.setattr(settings, "embedding_provider", "openai")
    client = _openai_client()

    with pytest.raises(ValueError, match="must not be empty"):
        await EmbeddingService(client=client).embed("  \n")

    client.embeddings.create.assert_not_awaited()


@pytest.mark.asyncio
async def test_openai_embedding_rejects_empty_response_data(monkeypatch):
    monkeypatch.setattr(settings, "embedding_provider", "openai")
    monkeypatch.setattr(settings, "openai_embedding_dimensions", 2)
    client = _openai_client(SimpleNamespace(data=[]))

    with pytest.raises(EmbeddingProviderError, match="no embedding data") as exc_info:
        await EmbeddingService(client=client).embed("input")

    assert exc_info.value.retryable is False


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "vector",
    [
        [0.1],
        [0.1, float("nan")],
        [0.1, "not-a-number"],
        None,
    ],
)
async def test_openai_embedding_rejects_malformed_vectors(monkeypatch, vector):
    monkeypatch.setattr(settings, "embedding_provider", "openai")
    monkeypatch.setattr(settings, "openai_embedding_dimensions", 2)
    client = _openai_client(SimpleNamespace(data=[SimpleNamespace(embedding=vector)]))

    with pytest.raises(EmbeddingProviderError) as exc_info:
        await EmbeddingService(client=client).embed("input")

    assert exc_info.value.retryable is False


@pytest.mark.asyncio
async def test_malformed_openai_vector_preserves_response_usage_metadata(monkeypatch):
    monkeypatch.setattr(settings, "embedding_provider", "openai")
    monkeypatch.setattr(settings, "openai_embedding_dimensions", 2)
    response = SimpleNamespace(
        data=[SimpleNamespace(embedding=[0.1])],
        model="embedding-test-model",
        usage=SimpleNamespace(prompt_tokens=9, total_tokens=9),
        _request_id="req-malformed-vector",
    )

    with pytest.raises(EmbeddingProviderError) as exc_info:
        await EmbeddingService(client=_openai_client(response)).embed("input")

    assert exc_info.value.provider_succeeded is True
    assert exc_info.value.returned_model == "embedding-test-model"
    assert exc_info.value.input_tokens == 9
    assert exc_info.value.total_tokens == 9
    assert exc_info.value.request_id == "req-malformed-vector"


def _provider_error_cases():
    request = httpx.Request("POST", "https://api.openai.com/v1/embeddings")
    yield "connection", APIConnectionError(request=request), True
    yield "timeout", APITimeoutError(request=request), True
    yield (
        "rate-limit",
        RateLimitError("rate limited", response=_openai_error_response(429), body=None),
        True,
    )
    for status_code in (408, 409, 429, 500, 503):
        yield (
            f"http-{status_code}",
            APIStatusError(
                "provider failed",
                response=_openai_error_response(status_code),
                body=None,
            ),
            True,
        )
    yield (
        "http-400",
        APIStatusError("bad request", response=_openai_error_response(400), body=None),
        False,
    )


@pytest.mark.asyncio
@pytest.mark.parametrize(
    ("case", "provider_error", "retryable"),
    list(_provider_error_cases()),
    ids=lambda value: value if isinstance(value, str) else None,
)
async def test_openai_embedding_normalizes_provider_errors(
    monkeypatch, case, provider_error, retryable
):
    monkeypatch.setattr(settings, "embedding_provider", "openai")
    client = _openai_client(side_effect=provider_error)

    with pytest.raises(EmbeddingProviderError) as exc_info:
        await EmbeddingService(client=client).embed("input")

    assert exc_info.value.retryable is retryable


@pytest.mark.asyncio
async def test_openai_embedding_error_preserves_provider_request_id(monkeypatch):
    monkeypatch.setattr(settings, "embedding_provider", "openai")
    request = httpx.Request("POST", "https://api.openai.com/v1/embeddings")
    response = httpx.Response(
        429,
        headers={"x-request-id": "req-failed-embedding"},
        request=request,
    )
    error = RateLimitError("rate limited", response=response, body=None)
    client = _openai_client(side_effect=error)

    with pytest.raises(EmbeddingProviderError) as exc_info:
        await EmbeddingService(client=client).embed("input")

    assert exc_info.value.request_id == "req-failed-embedding"
