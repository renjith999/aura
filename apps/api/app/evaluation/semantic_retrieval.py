"""Offline synthetic semantic-retrieval evaluation and explicit refresh command.

Normal evaluation reads frozen vectors and never contacts an embedding provider.
"""

import argparse
import asyncio
import hashlib
import json
import math
import statistics
import subprocess
import unicodedata
from collections import defaultdict
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from app.core.config import settings
from app.services.embedding_input import build_embedding_input
from app.services.embedding_service import EmbeddingService

K_VALUES = (3, 5, 10)
STRATEGIES = ("memory-v1", "title-content-v1", "title-summary-v1")
DEFAULT_DIR = Path(__file__).resolve().parents[2] / "evaluation" / "semantic_retrieval"


def render_memory(memory: dict[str, str], strategy: str) -> str:
    title = memory["title"]
    content = memory["content"]
    summary = memory["effective_summary"]
    if strategy == "memory-v1":
        return build_embedding_input(title, content, summary).text
    if strategy == "title-content-v1":
        return build_embedding_input(title, content, None).text
    if strategy == "title-summary-v1":
        title = unicodedata.normalize(
            "NFC", title.replace("\r\n", "\n").replace("\r", "\n")
        ).strip()
        summary = unicodedata.normalize(
            "NFC", summary.replace("\r\n", "\n").replace("\r", "\n")
        ).strip()
        return (
            "Aura memory embedding\nFormat: evaluation-summary-v1\n"
            f"Title:\n{title}\nSummary:\n{summary}"
        )
    raise ValueError(f"Unknown embedding input strategy: {strategy}")


def _valid_vector(vector: list[float], *, label: str) -> list[float]:
    if not vector or any(not math.isfinite(value) for value in vector):
        raise ValueError(f"{label} must contain finite vector values.")
    if not any(value != 0.0 for value in vector):
        raise ValueError(f"{label} must have nonzero norm.")
    return vector


def cosine_similarity(left: list[float], right: list[float]) -> float:
    _valid_vector(left, label="left vector")
    _valid_vector(right, label="right vector")
    if len(left) != len(right):
        raise ValueError("Vectors must have matching dimensions.")
    dot = sum(a * b for a, b in zip(left, right, strict=True))
    left_norm = math.sqrt(sum(value * value for value in left))
    right_norm = math.sqrt(sum(value * value for value in right))
    return dot / (left_norm * right_norm)


def rank_memories(
    query_vector: list[float], memory_vectors: dict[str, list[float]]
) -> list[tuple[str, float]]:
    ranked = [
        (memory_id, cosine_similarity(query_vector, vector))
        for memory_id, vector in memory_vectors.items()
    ]
    return sorted(ranked, key=lambda pair: (-pair[1], pair[0]))


def _validate_k(k: int) -> None:
    if not isinstance(k, int) or isinstance(k, bool) or k < 1:
        raise ValueError("K must be a positive integer.")


def recall_at_k(ranking: list[str], relevance: dict[str, int], k: int) -> float | None:
    _validate_k(k)
    relevant = {memory_id for memory_id, grade in relevance.items() if grade > 0}
    if not relevant:
        return None
    return len(relevant.intersection(ranking[:k])) / len(relevant)


def reciprocal_rank_at_k(
    ranking: list[str], relevance: dict[str, int], k: int
) -> float | None:
    _validate_k(k)
    if not any(grade > 0 for grade in relevance.values()):
        return None
    for rank, memory_id in enumerate(ranking[:k], start=1):
        if relevance.get(memory_id, 0) > 0:
            return 1.0 / rank
    return 0.0


def ndcg_at_k(ranking: list[str], relevance: dict[str, int], k: int) -> float | None:
    _validate_k(k)
    grades = [grade for grade in relevance.values() if grade > 0]
    if not grades:
        return None
    dcg = sum(
        (2 ** relevance.get(memory_id, 0) - 1) / math.log2(rank + 1)
        for rank, memory_id in enumerate(ranking[:k], start=1)
    )
    ideal = sorted(grades, reverse=True)[:k]
    idcg = sum(
        (2**grade - 1) / math.log2(rank + 1)
        for rank, grade in enumerate(ideal, start=1)
    )
    return dcg / idcg if idcg else 0.0


def _mean(values: list[float]) -> float | None:
    return statistics.fmean(values) if values else None


def _distribution(values: list[float]) -> dict[str, float | int | None]:
    if not values:
        return {"count": 0, "min": None, "median": None, "max": None, "mean": None}
    return {
        "count": len(values),
        "min": min(values),
        "median": statistics.median(values),
        "max": max(values),
        "mean": statistics.fmean(values),
    }


def evaluate(dataset: dict[str, Any], vectors: dict[str, Any]) -> dict[str, Any]:
    if vectors.get("dataset_version") != dataset.get("dataset_version"):
        raise ValueError("Frozen vectors do not match the dataset version.")
    if vectors.get("strategies") is None:
        raise ValueError("Frozen vector artifact has no strategy vectors.")
    query_vectors = vectors.get("query_vectors", {})
    query_ids = {query["id"] for query in dataset["queries"]}
    if len(query_ids) != len(dataset["queries"]):
        raise ValueError("Dataset query IDs must be unique.")
    if query_ids != set(query_vectors):
        raise ValueError("Frozen query vector IDs do not match the dataset.")

    report: dict[str, Any] = {
        "dataset_version": dataset["dataset_version"],
        "provider": vectors["provider"],
        "model": vectors["model"],
        "dimensions": vectors["dimensions"],
        "strategies": {},
    }
    memory_ids = [memory["id"] for memory in dataset["memories"]]
    if len(memory_ids) != len(set(memory_ids)):
        raise ValueError("Dataset memory IDs must be unique.")
    expected_memory_ids = set(memory_ids)
    for query in dataset["queries"]:
        unknown = set(query["relevance"]) - expected_memory_ids
        if unknown:
            raise ValueError(
                f"Query {query['id']} judges unknown memories: {sorted(unknown)}"
            )
    for query in dataset["queries"]:
        if any(
            not isinstance(grade, int)
            or isinstance(grade, bool)
            or grade not in range(4)
            for grade in query["relevance"].values()
        ):
            raise ValueError(
                f"Query {query['id']} relevance grades must be integers 0-3."
            )
    kinds = sorted(
        {
            query["kind"]
            for query in dataset["queries"]
            if query["kind"] != "negative"
            and any(grade > 0 for grade in query["relevance"].values())
        }
    )

    for strategy in STRATEGIES:
        strategy_vectors = vectors["strategies"].get(strategy)
        if strategy_vectors is None or set(strategy_vectors) != expected_memory_ids:
            raise ValueError(f"Missing or mismatched memory vectors for {strategy}.")
        recorded_hashes = vectors.get("input_sha256", {}).get(strategy)
        if recorded_hashes is not None:
            current_hashes = {
                memory["id"]: hashlib.sha256(
                    render_memory(memory, strategy).encode("utf-8")
                ).hexdigest()
                for memory in dataset["memories"]
            }
            if recorded_hashes != current_hashes:
                raise ValueError(f"Frozen memory inputs do not match {strategy}.")
        recorded_query_hashes = vectors.get("query_input_sha256")
        if recorded_query_hashes is not None:
            current_query_hashes = {
                query["id"]: hashlib.sha256(query["text"].encode("utf-8")).hexdigest()
                for query in dataset["queries"]
            }
            if recorded_query_hashes != current_query_hashes:
                raise ValueError("Frozen query inputs do not match the dataset.")
        per_kind: dict[str, list[dict[str, Any]]] = defaultdict(list)
        positive_rows = []
        negative_rows = []
        for query in dataset["queries"]:
            ranked = rank_memories(query_vectors[query["id"]], strategy_vectors)
            relevance = query["relevance"]
            top = [
                {"memory_id": memory_id, "similarity": score}
                for memory_id, score in ranked[:10]
            ]
            if query["kind"] == "negative" or not any(
                grade > 0 for grade in relevance.values()
            ):
                negative_rows.append({"query_id": query["id"], "top_results": top})
                continue
            metrics = {
                f"recall@{k}": recall_at_k([row[0] for row in ranked], relevance, k)
                for k in K_VALUES
            }
            metrics.update(
                {
                    f"mrr@{k}": reciprocal_rank_at_k(
                        [row[0] for row in ranked], relevance, k
                    )
                    for k in K_VALUES
                }
            )
            metrics.update(
                {
                    f"ndcg@{k}": ndcg_at_k([row[0] for row in ranked], relevance, k)
                    for k in K_VALUES
                }
            )
            row = {"query_id": query["id"], "kind": query["kind"], **metrics}
            positive_rows.append(row)
            per_kind[query["kind"]].append(row)

        metric_names = [
            f"{metric}@{k}" for metric in ("recall", "mrr", "ndcg") for k in K_VALUES
        ]
        aggregate = {
            metric: _mean([row[metric] for row in positive_rows])
            for metric in metric_names
        }
        by_kind = {
            kind: {
                metric: _mean([row[metric] for row in per_kind[kind]])
                for metric in metric_names
            }
            for kind in kinds
        }
        negative_top_scores = [
            result["top_results"][0]["similarity"]
            for result in negative_rows
            if result["top_results"]
        ]
        report["strategies"][strategy] = {
            "positive_query_count": len(positive_rows),
            "aggregate": aggregate,
            "by_query_kind": by_kind,
            "queries": positive_rows,
            "negative_queries": negative_rows,
            "negative_top1_similarity": _distribution(negative_top_scores),
        }
    return report


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _revision() -> str:
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "HEAD"],
            cwd=DEFAULT_DIR.parents[2],
            text=True,
            stderr=subprocess.DEVNULL,
        ).strip()
    except (OSError, subprocess.CalledProcessError):
        return "unknown"


async def refresh_vectors(dataset: dict[str, Any]) -> dict[str, Any]:
    service = EmbeddingService()
    try:
        if service.provider != settings.embedding_provider:
            raise ValueError("Embedding provider changed during refresh.")
        strategy_vectors: dict[str, dict[str, list[float]]] = {}
        input_hashes: dict[str, dict[str, str]] = {}
        query_vectors: dict[str, list[float]] = {}
        query_input_hashes: dict[str, str] = {}
        identity: tuple[str, str, int] | None = None
        for strategy in STRATEGIES:
            values = {}
            strategy_hashes = {}
            for memory in dataset["memories"]:
                rendered = render_memory(memory, strategy)
                result = await service.embed(rendered)
                observed = (result.provider, result.model, result.dimensions)
                if identity is None:
                    identity = observed
                if observed != identity:
                    raise ValueError("Provider identity changed during refresh.")
                values[memory["id"]] = _valid_vector(
                    result.vector, label=f"{strategy}/{memory['id']}"
                )
                strategy_hashes[memory["id"]] = hashlib.sha256(
                    rendered.encode("utf-8")
                ).hexdigest()
            strategy_vectors[strategy] = values
            input_hashes[strategy] = strategy_hashes
        for query in dataset["queries"]:
            result = await service.embed(query["text"])
            query_input_hashes[query["id"]] = hashlib.sha256(
                query["text"].encode("utf-8")
            ).hexdigest()
            observed = (result.provider, result.model, result.dimensions)
            if identity is None:
                identity = observed
            if observed != identity:
                raise ValueError("Provider identity changed during refresh.")
            query_vectors[query["id"]] = _valid_vector(
                result.vector, label=f"query/{query['id']}"
            )
        if identity is None:
            raise ValueError("Dataset has no memories or queries to embed.")
        provider, model, dimensions = identity
        return {
            "dataset_version": dataset["dataset_version"],
            "provider": provider,
            "model": model,
            "dimensions": dimensions,
            "generated_at": datetime.now(UTC).isoformat(),
            "strategies": strategy_vectors,
            "input_sha256": input_hashes,
            "query_vectors": query_vectors,
            "query_input_sha256": query_input_hashes,
        }
    finally:
        await service.aclose()


def _write_new(path: Path, payload: dict[str, Any], overwrite: bool) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and not overwrite:
        raise FileExistsError(
            f"Refusing to replace existing artifact {path}; "
            "pass --overwrite explicitly."
        )
    path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", type=Path, default=DEFAULT_DIR / "v1.json")
    parser.add_argument("--vectors", type=Path, default=DEFAULT_DIR / "vectors-v1.json")
    parser.add_argument("--report", type=Path, help="Optional report JSON output path.")
    parser.add_argument(
        "--refresh-vectors",
        action="store_true",
        help=(
            "Make live calls to the configured embedding provider and create "
            "frozen vectors."
        ),
    )
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Allow replacing an existing vector or report artifact.",
    )
    args = parser.parse_args()
    dataset_bytes = args.dataset.read_bytes()
    dataset = json.loads(dataset_bytes)

    if args.refresh_vectors:
        protected_outputs = [args.vectors, *([args.report] if args.report else [])]
        existing = [path for path in protected_outputs if path.exists()]
        if existing and not args.overwrite:
            parser.error(
                "Refusing to replace existing artifact(s): "
                + ", ".join(str(path) for path in existing)
                + "; pass --overwrite explicitly."
            )
        if settings.embedding_provider != "openai":
            parser.error("--refresh-vectors requires EMBEDDING_PROVIDER=openai.")
        print(
            f"LIVE PROVIDER CALLS: generating synthetic embeddings with configured "
            f"provider=openai, model={settings.openai_embedding_model}, "
            f"dimensions={settings.openai_embedding_dimensions}"
        )
        vectors = asyncio.run(refresh_vectors(dataset))
        vectors["dataset_sha256"] = hashlib.sha256(dataset_bytes).hexdigest()
        vectors["code_revision"] = _revision()
        _write_new(args.vectors, vectors, args.overwrite)
    else:
        vectors = json.loads(args.vectors.read_text(encoding="utf-8"))

    report = evaluate(dataset, vectors)
    report["reproducibility"] = {
        "dataset_sha256": vectors.get("dataset_sha256")
        or hashlib.sha256(dataset_bytes).hexdigest(),
        "vector_artifact_sha256": _sha256(args.vectors),
        "code_revision": vectors.get("code_revision", _revision()),
        "vector_generated_at": vectors.get("generated_at"),
        "input_strategies": list(STRATEGIES),
    }
    serialized = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.report:
        _write_new(args.report, report, args.overwrite)
    print(serialized, end="")


if __name__ == "__main__":
    main()
