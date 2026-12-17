from decimal import Decimal

import pytest

from app.core.config import OpenAIEmbeddingPricing
from app.services.embedding_cost import calculate_embedding_cost


def test_embedding_cost_uses_decimal_and_versions_snapshot():
    estimate = calculate_embedding_cost(
        "text-embedding-test",
        1250,
        {"text-embedding-test": OpenAIEmbeddingPricing(input_per_million="0.02")},
        "rates-2026-12-v1",
    )

    assert estimate.amount == Decimal("0.000025")
    assert estimate.currency == "USD"
    assert estimate.pricing_version == "rates-2026-12-v1"
    assert estimate.input_per_million == Decimal("0.02")


@pytest.mark.parametrize(
    ("model", "tokens", "pricing"),
    [
        ("missing", 10, {}),
        ("model", None, {"model": OpenAIEmbeddingPricing(input_per_million="1")}),
        ("model", -1, {"model": OpenAIEmbeddingPricing(input_per_million="1")}),
    ],
)
def test_embedding_cost_unknown_inputs_stay_null(model, tokens, pricing):
    estimate = calculate_embedding_cost(model, tokens, pricing, "v1")
    assert estimate.amount is None


def test_embedding_cost_requires_configured_pricing_version():
    pricing = {"model": OpenAIEmbeddingPricing(input_per_million="1.25")}

    estimate = calculate_embedding_cost("model", 1000, pricing, "unconfigured")

    assert estimate.amount is None
    assert estimate.input_per_million == Decimal("1.25")
