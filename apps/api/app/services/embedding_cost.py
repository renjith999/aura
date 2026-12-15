from dataclasses import dataclass
from decimal import Decimal

from app.core.config import OpenAIEmbeddingPricing

TOKENS_PER_MILLION = Decimal(1_000_000)


@dataclass(frozen=True)
class EmbeddingCostEstimate:
    amount: Decimal | None
    currency: str
    pricing_version: str
    input_per_million: Decimal | None


def calculate_embedding_cost(
    model: str,
    input_tokens: int | None,
    pricing: dict[str, OpenAIEmbeddingPricing],
    pricing_version: str,
) -> EmbeddingCostEstimate:
    rate = pricing.get(model)
    amount = None
    pricing_is_versioned = bool(pricing_version.strip()) and (
        pricing_version.strip().lower() != "unconfigured"
    )
    if (
        rate is not None
        and pricing_is_versioned
        and input_tokens is not None
        and input_tokens >= 0
    ):
        amount = Decimal(input_tokens) * rate.input_per_million / TOKENS_PER_MILLION
    return EmbeddingCostEstimate(
        amount, "USD", pricing_version, rate.input_per_million if rate else None
    )
