import asyncio
import math
from dataclasses import dataclass
from functools import lru_cache
from typing import Any

from openai import (
    APIConnectionError,
    APIStatusError,
    APITimeoutError,
    AsyncOpenAI,
    OpenAIError,
    RateLimitError,
)

from app.core.config import settings


class EmbeddingConfigurationError(RuntimeError):
    """Raised when the selected embedding provider is not configured."""


class EmbeddingProviderError(RuntimeError):
    """Raised when an embedding provider fails."""

    def __init__(
        self,
        message: str,
        retryable: bool = False,
        request_id: str | None = None,
        provider_succeeded: bool = False,
        returned_model: str | None = None,
        input_tokens: int | None = None,
        total_tokens: int | None = None,
        dimensions: int | None = None,
    ) -> None:
        super().__init__(message)
        self.retryable = retryable
        self.request_id = request_id
        self.provider_succeeded = provider_succeeded
        self.returned_model = returned_model
        self.input_tokens = input_tokens
        self.total_tokens = total_tokens
        self.dimensions = dimensions


@lru_cache(maxsize=4)
def _load_sentence_transformer(model_name: str) -> Any:
    try:
        from sentence_transformers import SentenceTransformer
    except ImportError as exc:
        raise EmbeddingConfigurationError(
            "Local embeddings require the optional dependency. "
            "Install with `uv sync --extra local-embeddings`."
        ) from exc

    return SentenceTransformer(model_name)


@dataclass(frozen=True)
class EmbeddingResult:
    vector: list[float]
    provider: str
    model: str
    dimensions: int
    input_tokens: int | None = None
    total_tokens: int | None = None
    request_id: str | None = None


class EmbeddingService:
    """Create embeddings with the configured remote or local provider."""

    def __init__(self, client: AsyncOpenAI | None = None) -> None:
        self.provider = settings.embedding_provider
        self._client: Any = client
        self._owns_client = client is None
        self._local_model: Any | None = None

        if self.provider == "openai" and self._client is None:
            api_key = settings.openai_api_key.get_secret_value()
            if not api_key:
                raise EmbeddingConfigurationError(
                    "OPENAI_API_KEY is required when EMBEDDING_PROVIDER=openai."
                )
            self._client = AsyncOpenAI(
                api_key=api_key,
                timeout=40.0,
                max_retries=0,
            )

    async def aclose(self) -> None:
        """Close the async provider client when this service created it."""
        if self._owns_client and self._client is not None:
            await self._client.close()

    async def embed(self, text: str) -> EmbeddingResult:
        if not text or not text.strip():
            raise ValueError("Embedding input must not be empty.")

        if self.provider == "openai":
            return await self._embed_openai(text)

        try:
            return await asyncio.to_thread(self._embed_local, text)
        except EmbeddingConfigurationError:
            raise
        except EmbeddingProviderError:
            raise
        except Exception as exc:
            raise EmbeddingProviderError(
                "Local sentence-transformers embedding failed.",
                retryable=False,
            ) from exc

    async def _embed_openai(self, text: str) -> EmbeddingResult:
        try:
            response = await self._client.embeddings.create(
                input=text,
                model=settings.openai_embedding_model,
                dimensions=settings.openai_embedding_dimensions,
            )
        except OpenAIError as exc:
            raise EmbeddingProviderError(
                "OpenAI embedding request failed.",
                retryable=self._is_retryable_provider_error(exc),
                request_id=getattr(exc, "request_id", None),
            ) from exc

        usage = getattr(response, "usage", None)
        input_tokens = getattr(usage, "prompt_tokens", None)
        total_tokens = getattr(usage, "total_tokens", None)
        if (
            not isinstance(input_tokens, int)
            or isinstance(input_tokens, bool)
            or input_tokens < 0
        ):
            input_tokens = None
        if (
            not isinstance(total_tokens, int)
            or isinstance(total_tokens, bool)
            or total_tokens < 0
        ):
            total_tokens = None
        returned_model = getattr(response, "model", settings.openai_embedding_model)
        request_id = getattr(response, "_request_id", None)

        if not response.data:
            raise EmbeddingProviderError(
                "OpenAI returned no embedding data.",
                retryable=False,
                request_id=request_id,
                provider_succeeded=True,
                returned_model=returned_model,
                input_tokens=input_tokens,
                total_tokens=total_tokens,
                dimensions=settings.openai_embedding_dimensions,
            )

        try:
            vector = self._validate_vector(
                response.data[0].embedding,
                expected_dimensions=settings.openai_embedding_dimensions,
            )
        except EmbeddingProviderError as exc:
            raise EmbeddingProviderError(
                str(exc),
                retryable=False,
                request_id=request_id,
                provider_succeeded=True,
                returned_model=returned_model,
                input_tokens=input_tokens,
                total_tokens=total_tokens,
                dimensions=settings.openai_embedding_dimensions,
            ) from exc

        return EmbeddingResult(
            vector=vector,
            provider="openai",
            model=returned_model,
            dimensions=len(vector),
            input_tokens=input_tokens,
            total_tokens=total_tokens,
            request_id=request_id,
        )

    def _embed_local(self, text: str) -> EmbeddingResult:
        if self._local_model is None:
            self._local_model = _load_sentence_transformer(
                settings.sentence_transformers_model
            )

        encoded = self._local_model.encode(
            text,
            normalize_embeddings=True,
            convert_to_numpy=True,
        )
        vector = self._validate_vector(
            encoded.tolist(),
            expected_dimensions=settings.sentence_transformers_dimensions,
        )
        return EmbeddingResult(
            vector=vector,
            provider="sentence-transformers",
            model=settings.sentence_transformers_model,
            dimensions=len(vector),
        )

    @staticmethod
    def _validate_vector(
        values: Any,
        expected_dimensions: int | None = None,
    ) -> list[float]:
        try:
            vector = [float(value) for value in values]
        except (TypeError, ValueError, OverflowError) as exc:
            raise EmbeddingProviderError(
                "Embedding provider returned an invalid vector.", retryable=False
            ) from exc

        if not vector or (expected_dimensions and len(vector) != expected_dimensions):
            raise EmbeddingProviderError(
                "Embedding provider returned a vector with an unexpected dimension.",
                retryable=False,
            )
        if any(not math.isfinite(value) for value in vector):
            raise EmbeddingProviderError(
                "Embedding provider returned a non-finite vector value.",
                retryable=False,
            )
        return vector

    @staticmethod
    def _is_retryable_provider_error(error: OpenAIError) -> bool:
        if isinstance(error, (APIConnectionError, APITimeoutError, RateLimitError)):
            return True
        if isinstance(error, APIStatusError):
            return error.status_code in {408, 409, 429} or error.status_code >= 500
        return getattr(error, "status_code", None) is None
