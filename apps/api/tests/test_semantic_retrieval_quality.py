import json
import math
from pathlib import Path

import pytest

from app.evaluation.semantic_retrieval import (
    cosine_similarity,
    evaluate,
    ndcg_at_k,
    rank_memories,
    recall_at_k,
    reciprocal_rank_at_k,
    render_memory,
)


def test_cosine_ranking_uses_exact_similarity_and_stable_id_ties():
    ranking = rank_memories(
        [1.0, 0.0],
        {"mem-z": [1.0, 0.0], "mem-b": [0.0, 1.0], "mem-a": [1.0, 0.0]},
    )

    assert ranking == [("mem-a", 1.0), ("mem-z", 1.0), ("mem-b", 0.0)]
    assert cosine_similarity([1.0, 1.0], [1.0, 0.0]) == pytest.approx(1 / math.sqrt(2))


@pytest.mark.parametrize(
    ("left", "right"),
    [([1.0], [1.0, 0.0]), ([0.0, 0.0], [1.0, 0.0]), ([math.nan], [1.0])],
)
def test_cosine_rejects_invalid_vectors(left, right):
    with pytest.raises(ValueError):
        cosine_similarity(left, right)


def test_recall_mrr_and_graded_ndcg_have_expected_values():
    relevance = {"mem-a": 3, "mem-b": 1, "mem-c": 0}
    ranking = ["mem-x", "mem-b", "mem-a"]

    assert recall_at_k(ranking, relevance, 1) == 0.0
    assert recall_at_k(ranking, relevance, 3) == 1.0
    assert reciprocal_rank_at_k(ranking, relevance, 1) == 0.0
    assert reciprocal_rank_at_k(ranking, relevance, 2) == 0.5
    expected = (1 / math.log2(3) + 7 / math.log2(4)) / (7 + 1 / math.log2(3))
    assert ndcg_at_k(ranking, relevance, 3) == pytest.approx(expected)


def test_missing_relevant_results_score_zero_and_negative_has_no_positive_metrics():
    relevance = {"mem-target": 2}
    assert recall_at_k([], relevance, 3) == 0.0
    assert reciprocal_rank_at_k(["mem-other"], relevance, 10) == 0.0
    assert ndcg_at_k(["mem-other"], relevance, 10) == 0.0
    with pytest.raises(ValueError, match="positive integer"):
        recall_at_k(["mem-target"], relevance, 0)
    assert recall_at_k(["mem-other"], {}, 5) is None
    assert reciprocal_rank_at_k(["mem-other"], {}, 5) is None
    assert ndcg_at_k(["mem-other"], {}, 5) is None


def test_input_strategies_are_distinct_and_versioned():
    memory = {
        "title": "Synthetic title",
        "content": "Synthetic detailed content",
        "effective_summary": "Synthetic concise summary",
    }

    full = render_memory(memory, "memory-v1")
    ablation = render_memory(memory, "title-content-v1")
    summary = render_memory(memory, "title-summary-v1")

    assert "Format: memory-v1" in full
    assert "Summary:\nSynthetic concise summary" in full
    assert "Summary:" not in ablation
    assert "Synthetic detailed content" in ablation
    assert "Format: evaluation-summary-v1" in summary
    assert "Synthetic detailed content" not in summary
    assert "Summary:\nSynthetic concise summary" in summary


def test_evaluator_separates_negatives_and_aggregates_positive_kinds():
    dataset = {
        "dataset_version": "test-v1",
        "memories": [{"id": "mem-a"}, {"id": "mem-b"}],
        "queries": [
            {"id": "q-positive", "kind": "paraphrase", "relevance": {"mem-a": 3}},
            {"id": "q-negative", "kind": "negative", "relevance": {}},
        ],
    }
    memory_vectors = {"mem-a": [1.0, 0.0], "mem-b": [0.0, 1.0]}
    vectors = {
        "dataset_version": "test-v1",
        "provider": "test",
        "model": "fixed",
        "dimensions": 2,
        "query_vectors": {"q-positive": [1.0, 0.0], "q-negative": [0.0, 1.0]},
        "strategies": {
            strategy: memory_vectors
            for strategy in ("memory-v1", "title-content-v1", "title-summary-v1")
        },
    }

    report = evaluate(dataset, vectors)
    strategy = report["strategies"]["memory-v1"]

    assert strategy["positive_query_count"] == 1
    assert strategy["aggregate"]["recall@3"] == 1.0
    assert strategy["aggregate"]["mrr@10"] == 1.0
    assert strategy["by_query_kind"]["paraphrase"]["ndcg@5"] == 1.0
    assert strategy["negative_queries"][0]["top_results"][0]["memory_id"] == "mem-b"
    assert strategy["negative_top1_similarity"]["max"] == 1.0


def test_unjudged_empty_positive_query_is_reported_as_negative():
    dataset = {
        "dataset_version": "test-v1",
        "memories": [{"id": "mem-a"}],
        "queries": [{"id": "q-unjudged", "kind": "ambiguous", "relevance": {}}],
    }
    vectors = {
        "dataset_version": "test-v1",
        "provider": "test",
        "model": "fixed",
        "dimensions": 2,
        "query_vectors": {"q-unjudged": [1.0, 0.0]},
        "strategies": {
            strategy: {"mem-a": [1.0, 0.0]}
            for strategy in ("memory-v1", "title-content-v1", "title-summary-v1")
        },
    }

    report = evaluate(dataset, vectors)["strategies"]["memory-v1"]
    assert report["positive_query_count"] == 0
    assert report["negative_queries"][0]["query_id"] == "q-unjudged"


def test_evaluator_rejects_wrong_dataset_version_and_unknown_judgments():
    dataset = {
        "dataset_version": "test-v1",
        "memories": [{"id": "mem-a"}],
        "queries": [{"id": "q", "kind": "exact_match", "relevance": {"missing": 3}}],
    }
    vectors = {
        "dataset_version": "other-v1",
        "provider": "test",
        "model": "fixed",
        "dimensions": 2,
        "query_vectors": {"q": [1.0, 0.0]},
        "strategies": {},
    }
    with pytest.raises(ValueError, match="dataset version"):
        evaluate(dataset, vectors)

    vectors["dataset_version"] = "test-v1"
    vectors["strategies"] = {
        strategy: {"mem-a": [1.0, 0.0]}
        for strategy in ("memory-v1", "title-content-v1", "title-summary-v1")
    }
    with pytest.raises(ValueError, match="unknown memories"):
        evaluate(dataset, vectors)


def test_versioned_dataset_covers_required_query_kinds_and_valid_judgments():
    dataset_path = (
        Path(__file__).parents[1] / "evaluation" / "semantic_retrieval" / "v1.json"
    )
    dataset = json.loads(dataset_path.read_text(encoding="utf-8"))
    memory_ids = {memory["id"] for memory in dataset["memories"]}

    assert dataset["dataset_version"] == "semantic-retrieval-v1"
    assert {
        "exact_match",
        "paraphrase",
        "related_concept",
        "ambiguous",
        "negative",
    } <= {query["kind"] for query in dataset["queries"]}
    assert all(set(query["relevance"]) <= memory_ids for query in dataset["queries"])
    assert all(
        grade in {0, 1, 2, 3}
        for query in dataset["queries"]
        for grade in query["relevance"].values()
    )


def test_frozen_input_hashes_detect_dataset_text_changes():
    dataset = {
        "dataset_version": "test-v1",
        "memories": [
            {"id": "mem-a", "title": "A", "content": "B", "effective_summary": "C"}
        ],
        "queries": [
            {"id": "q", "kind": "exact_match", "text": "A", "relevance": {"mem-a": 3}}
        ],
    }
    vectors = {
        "dataset_version": "test-v1",
        "provider": "test",
        "model": "fixed",
        "dimensions": 2,
        "query_vectors": {"q": [1.0, 0.0]},
        "strategies": {
            strategy: {"mem-a": [1.0, 0.0]}
            for strategy in ("memory-v1", "title-content-v1", "title-summary-v1")
        },
        "input_sha256": {
            strategy: {"mem-a": "stale"}
            for strategy in ("memory-v1", "title-content-v1", "title-summary-v1")
        },
    }

    with pytest.raises(ValueError, match="Frozen memory inputs"):
        evaluate(dataset, vectors)
