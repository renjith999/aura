"""Isolated synthetic pgvector benchmark for AURA-78.

This command is opt-in and never uses the application DATABASE_URL. It requires
the dedicated PostgreSQL 18 database ``aura_aura78_bench`` and
an already installed pgvector 0.8.7 extension. It creates one private schema,
then drops only that schema when the run finishes.
"""

from __future__ import annotations

import argparse
import ipaddress
import json
import math
import os
import platform
import random
import re
import socket
import statistics
import subprocess
import sys
import time
from collections.abc import Callable, Iterable, Mapping, Sequence
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from datetime import UTC, datetime
from functools import partial
from pathlib import Path
from typing import Any
from uuid import uuid4

from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL, make_url

DIMENSIONS = 1536
TOP_K = 10
REQUIRED_SIZES = (10_000, 100_000, 500_000)
OPTIONAL_SIZE = 1_000_000
DATABASE_NAME = "aura_aura78_bench"
APPROVED_DATABASE_HOSTS = frozenset({"localhost", "127.0.0.1", "::1"})
DEFAULT_DATABASE_PORT = 5432
DATABASE_PORT_ENV = "AURA78_BENCHMARK_PORT"
DEFAULT_DATASET_SEED = 7801
DEFAULT_QUERY_SEED = 7801
SCHEMA_RE = re.compile(r"aura78_[0-9a-f]{32}\Z")


@dataclass(frozen=True)
class VectorRow:
    id: int
    user_id: str
    vector: tuple[float, ...]
    category: str
    tags: tuple[str, ...]
    entities: tuple[str, ...]
    importance: int


def tenant_for(row_id: int) -> str:
    bucket = row_id % 100
    if bucket < 10:
        return "tenant-large"
    if bucket < 40:
        return f"tenant-medium-{row_id % 10:02d}"
    return f"tenant-small-{row_id % 600:03d}"


def validate_database_url(raw_url: str | None) -> URL:
    """Fail closed before connecting unless this is the dedicated bench DB."""
    if not raw_url:
        raise ValueError("Set AURA78_BENCHMARK_DATABASE_URL to a disposable database.")
    if (
        raw_url != raw_url.strip()
        or any(character.isspace() or ord(character) < 32 for character in raw_url)
        or "\\" in raw_url
        or "#" in raw_url
    ):
        raise ValueError("Benchmark database URL contains unsupported formatting.")
    url = make_url(raw_url)
    if url.get_backend_name() != "postgresql":
        raise ValueError("AURA78_BENCHMARK_DATABASE_URL must use PostgreSQL.")
    if url.drivername not in {"postgresql", "postgresql+psycopg"}:
        raise ValueError(
            "The benchmark runner requires the project's psycopg 3 driver."
        )
    host = (url.host or "").lower()
    if host not in APPROVED_DATABASE_HOSTS:
        raise ValueError("Benchmark database host must be an approved loopback host.")
    expected_port = configured_database_port()
    if url.port != expected_port:
        raise ValueError(
            f"Benchmark database URL port must match {DATABASE_PORT_ENV} "
            f"({expected_port})."
        )
    if url.query:
        raise ValueError("Benchmark database URL must not include query options.")
    if url.database != DATABASE_NAME:
        raise ValueError(
            f"Database name must be exactly {DATABASE_NAME!r}; refusing to connect."
        )
    resolved_host = _resolve_loopback_host(host, expected_port)
    return url.set(drivername="postgresql+psycopg", host=resolved_host)


def configured_database_port() -> int:
    """Return the explicitly configured local port, defaulting to PostgreSQL."""
    raw_port = os.getenv(DATABASE_PORT_ENV)
    if raw_port is None:
        return DEFAULT_DATABASE_PORT
    if not raw_port.isdecimal():
        raise ValueError(f"{DATABASE_PORT_ENV} must be a decimal TCP port.")
    port = int(raw_port)
    if not 1024 <= port <= 65535:
        raise ValueError(f"{DATABASE_PORT_ENV} must be between 1024 and 65535.")
    return port


def _resolve_loopback_host(host: str, port: int) -> str:
    """Resolve an approved host, require all answers loopback, then pin one IP."""
    try:
        addresses = socket.getaddrinfo(host, port, type=socket.SOCK_STREAM)
    except OSError as exc:
        raise ValueError("Benchmark database host could not be resolved.") from exc
    if not addresses:
        raise ValueError("Benchmark database host resolved to no addresses.")

    resolved: list[ipaddress.IPv4Address | ipaddress.IPv6Address] = []
    for address_info in addresses:
        sockaddr = address_info[4]
        raw_address = sockaddr[0]
        address = ipaddress.ip_address(raw_address.split("%", maxsplit=1)[0])
        if not address.is_loopback:
            raise ValueError(
                "Every resolved benchmark database address must be loopback."
            )
        resolved.append(address)
    return resolved[0].compressed


def source_control_metadata(repo_root: Path | None = None) -> dict[str, Any]:
    """Report Git provenance when Git is available, without making it mandatory."""
    root = repo_root or Path(__file__).resolve().parents[3]
    unavailable = {
        "git_metadata_available": False,
        "source_revision": None,
        "working_tree_modified": None,
    }
    try:
        revision_result = subprocess.run(
            ["git", "rev-parse", "--verify", "HEAD"],
            cwd=root,
            check=True,
            capture_output=True,
            text=True,
            timeout=5,
        )
    except (OSError, subprocess.SubprocessError):
        return unavailable
    revision = revision_result.stdout.strip()
    if not revision:
        return unavailable
    try:
        status_result = subprocess.run(
            ["git", "status", "--porcelain", "--untracked-files=normal"],
            cwd=root,
            check=True,
            capture_output=True,
            text=True,
            timeout=5,
        )
    except (OSError, subprocess.SubprocessError):
        return {
            "git_metadata_available": True,
            "source_revision": revision,
            "working_tree_modified": None,
        }
    return {
        "git_metadata_available": True,
        "source_revision": revision,
        "working_tree_modified": bool(status_result.stdout.strip()),
    }


def safe_error_description(
    error: BaseException, raw_database_url: str | None = None
) -> str:
    """Keep useful error context while redacting database credentials and URLs."""
    try:
        description = str(error)
    except Exception:
        return "Exception details were unavailable."
    if raw_database_url:
        description = description.replace(
            raw_database_url, "[redacted benchmark database URL]"
        )
        try:
            parsed = make_url(raw_database_url)
        except Exception:
            parsed = None
        if parsed is not None:
            for secret in (parsed.password, parsed.username):
                if secret:
                    description = description.replace(secret, "[redacted]")
    description = re.sub(
        r"(?i)(postgres(?:ql)?(?:\+[^:/\s]+)?://)[^/@\s]+@",
        r"\1[redacted]@",
        description,
    )
    description = re.sub(
        r"(?i)\b(password|passwd|token|secret|api[_-]?key)=([^\s,;]+)",
        r"\1=[redacted]",
        description,
    )
    return description[:1000] or "No exception description was provided."


def _unit_vector(rng: random.Random, dimensions: int = DIMENSIONS) -> tuple[float, ...]:
    values = [rng.gauss(0.0, 1.0) for _ in range(dimensions)]
    norm = math.sqrt(sum(value * value for value in values))
    return tuple(value / norm for value in values)


def generate_rows(
    count: int, *, seed: int = 7801, dimensions: int = DIMENSIONS, start_id: int = 0
) -> Iterable[VectorRow]:
    """Yield stable normalized vectors and deterministic multi-tenant metadata."""
    if isinstance(count, bool) or not isinstance(count, int) or count < 1:
        raise ValueError("count must be a positive integer")
    if isinstance(start_id, bool) or not isinstance(start_id, int) or start_id < 0:
        raise ValueError("start_id must be a nonnegative integer")
    for row_id in range(start_id, start_id + count):
        rng = random.Random((seed << 32) ^ row_id)
        # One large tenant, ten medium tenants, and six hundred small tenants.
        user_id = tenant_for(row_id)
        ordinal = row_id % 20
        yield VectorRow(
            id=row_id,
            user_id=user_id,
            vector=_unit_vector(rng, dimensions),
            category=("work", "personal", "learning", "project")[row_id % 4],
            tags=(f"tag-{row_id % 16:02d}", f"group-{row_id % 4}"),
            entities=(f"entity-{row_id % 32:02d}",),
            importance=1 + (ordinal % 5),
        )


def query_vector_for(
    row_id: int, *, seed: int = DEFAULT_QUERY_SEED, dimensions: int = DIMENSIONS
) -> tuple[float, ...]:
    """Return the exact vector used for a deterministic synthetic row."""
    if isinstance(row_id, bool) or not isinstance(row_id, int) or row_id < 0:
        raise ValueError("row_id must be a nonnegative integer")
    rng = random.Random((seed << 32) ^ row_id)
    return _unit_vector(rng, dimensions)


def recall_at_k(
    approximate: Sequence[int], exact: Sequence[int], k: int = TOP_K
) -> float | None:
    if isinstance(k, bool) or k < 1:
        raise ValueError("k must be a positive integer")
    expected = set(exact[:k])
    if not expected:
        return None
    return len(set(approximate[:k]) & expected) / len(expected)


GroundTruthKey = tuple[int, str, str]


def compare_ann_results(
    approximate: Sequence[int],
    ground_truth: Mapping[GroundTruthKey, Sequence[int]],
    key: GroundTruthKey,
    k: int = TOP_K,
) -> float | None:
    """Compare ANN rows only against previously captured exact results."""
    try:
        exact = ground_truth[key]
    except KeyError:
        raise ValueError(
            f"Missing exact ground truth for query case {key!r}."
        ) from None
    return recall_at_k(approximate, exact, k)


def exact_reference_for_ann(
    ground_truth: Mapping[GroundTruthKey, Sequence[int]], key: GroundTruthKey
) -> Sequence[int]:
    """Fetch a frozen exact result; ANN comparison paths never execute search."""
    try:
        return ground_truth[key]
    except KeyError:
        raise ValueError(f"Missing exact ground truth for ANN case {key!r}.") from None


def resolve_exact_reference(
    index_name: str,
    key: GroundTruthKey,
    ground_truth: dict[GroundTruthKey, tuple[int, ...]],
    exact_search: Callable[[], Sequence[int]],
) -> Sequence[int]:
    """Capture once for the exact pass; indexed passes only read the frozen map."""
    if index_name == "exact":
        exact = tuple(exact_search())
        ground_truth[key] = exact
        return exact
    return exact_reference_for_ann(ground_truth, key)


def used_index_names(plan: Any) -> set[str]:
    """Collect index names recursively from PostgreSQL EXPLAIN JSON."""
    names: set[str] = set()
    if isinstance(plan, dict):
        index_name = plan.get("Index Name")
        if isinstance(index_name, str):
            names.add(index_name)
        for value in plan.values():
            names.update(used_index_names(value))
    elif isinstance(plan, list):
        for value in plan:
            names.update(used_index_names(value))
    return names


def plan_uses_index(plan: Any, expected_index: str) -> bool:
    return expected_index in used_index_names(plan)


def summarize_index_usage(
    index_name: str, plans: Sequence[Mapping[str, Any]]
) -> dict[str, Any]:
    """Keep exact-baseline status separate from ANN index validation."""
    if index_name == "exact":
        return {
            "status": "not_applicable",
            "expected_index": None,
            "used_for_all_plans": None,
            "non_using_plan_count": None,
            "valid": None,
        }
    non_using = sum(not bool(plan["index_used"]) for plan in plans)
    used_for_all = non_using == 0
    return {
        "status": "valid" if used_for_all else "invalid",
        "expected_index": index_name,
        "used_for_all_plans": used_for_all,
        "non_using_plan_count": non_using,
        "valid": used_for_all,
    }


def generate_index_configurations(
    row_count: int,
    *,
    hnsw_configs: Sequence[Sequence[int]] | None = None,
    ivfflat_configs: Sequence[Sequence[int]] | None = None,
) -> list[dict[str, Any]]:
    """Build a bounded, explicit HNSW/IVFFlat sweep with unique identities."""
    base_lists = max(1, row_count // 1000)
    defaults_hnsw = ((16, 64, 40), (16, 64, 100))
    root_probes = max(1, math.ceil(math.sqrt(base_lists)))
    defaults_ivfflat = (
        (
            max(1, row_count // 2000),
            max(1, math.ceil(math.sqrt(max(1, row_count // 2000)))),
        ),
        (base_lists, min(base_lists, root_probes * 2)),
    )
    selected_hnsw = hnsw_configs if hnsw_configs is not None else defaults_hnsw
    selected_ivfflat = (
        ivfflat_configs if ivfflat_configs is not None else defaults_ivfflat
    )
    if not selected_hnsw or not selected_ivfflat:
        raise ValueError("At least one HNSW and IVFFlat configuration is required.")
    if len(selected_hnsw) > 4 or len(selected_ivfflat) > 4:
        raise ValueError("At most four configurations per index family are allowed.")

    configs: list[dict[str, Any]] = []
    for m, ef_construction, ef_search in selected_hnsw:
        if (
            not 2 <= m <= 100
            or not 4 <= ef_construction <= 1000
            or not 1 <= ef_search <= 1000
        ):
            raise ValueError("Invalid HNSW parameters (m 2-100, ef values 1-1000).")
        identity = f"hnsw_m{m}_efc{ef_construction}_efs{ef_search}"
        configs.append(
            {
                "kind": "hnsw",
                "identity": identity,
                "index_name": f"aura78_{identity}",
                "parameters": {
                    "m": m,
                    "ef_construction": ef_construction,
                    "ef_search": ef_search,
                },
            }
        )
    for lists, probes in selected_ivfflat:
        if not 1 <= lists <= min(row_count, 1000) or not 1 <= probes <= lists:
            raise ValueError("Invalid IVFFlat parameters (probes must be 1..lists).")
        identity = f"ivfflat_lists{lists}_probes{probes}"
        configs.append(
            {
                "kind": "ivfflat",
                "identity": identity,
                "index_name": f"aura78_{identity}",
                "parameters": {"lists": lists, "probes": probes},
            }
        )
    if len({config["identity"] for config in configs}) != len(configs):
        raise ValueError("Index configuration identities must be unique.")
    return configs


def index_ddl(table: str, config: Mapping[str, Any]) -> tuple[str, str]:
    index_name = str(config["index_name"])
    if not re.fullmatch(r"aura78_(?:hnsw|ivfflat)_[a-z0-9_]+", index_name):
        raise ValueError("Invalid generated index identifier")
    parameters = config["parameters"]
    if config["kind"] == "hnsw":
        ddl = (
            f'CREATE INDEX "{index_name}" ON {table} USING hnsw '
            "(embedding vector_cosine_ops) "
            f"WITH (m={parameters['m']}, "
            f"ef_construction={parameters['ef_construction']})"
        )
        setting = f"SET hnsw.ef_search = {parameters['ef_search']}"
    elif config["kind"] == "ivfflat":
        ddl = (
            f'CREATE INDEX "{index_name}" ON {table} USING ivfflat '
            "(embedding vector_cosine_ops) "
            f"WITH (lists={parameters['lists']})"
        )
        setting = f"SET ivfflat.probes = {parameters['probes']}"
    else:
        raise ValueError("Unsupported vector index kind")
    return ddl, setting


def result_underfill(
    result_count: int, k: int = TOP_K, eligible_count: int | None = None
) -> int:
    if result_count < 0 or k < 1 or (eligible_count is not None and eligible_count < 0):
        raise ValueError("result_count must be nonnegative and k must be positive")
    expected_count = k if eligible_count is None else min(k, eligible_count)
    return max(0, expected_count - result_count)


def percentile(values: Sequence[float], quantile: float) -> float | None:
    if not values:
        return None
    if not 0 <= quantile <= 1:
        raise ValueError("quantile must be between zero and one")
    ordered = sorted(values)
    position = (len(ordered) - 1) * quantile
    low = math.floor(position)
    high = math.ceil(position)
    if low == high:
        return ordered[low]
    return ordered[low] + (ordered[high] - ordered[low]) * (position - low)


def latency_summary(milliseconds: Sequence[float]) -> dict[str, float | int | None]:
    return {
        "samples": len(milliseconds),
        "p50_ms": percentile(milliseconds, 0.50),
        "p95_ms": percentile(milliseconds, 0.95),
        "p99_ms": percentile(milliseconds, 0.99),
        "mean_ms": statistics.fmean(milliseconds) if milliseconds else None,
    }


def render_markdown(report: dict[str, Any]) -> str:
    lines = [
        "# AURA-78 vector search benchmark",
        "",
        f"Generated: {report.get('generated_at', 'unknown')}",
        f"Run ID: `{report.get('run_id', 'unknown')}`; "
        f"status: **{report.get('status', 'unknown')}**",
        f"Started: `{report.get('started_at', 'unknown')}`; "
        f"ended: `{report.get('ended_at', 'unknown')}`",
        f"Environment: `{json.dumps(report.get('environment', {}), sort_keys=True)}`",
        f"Measurement kind: `{report.get('measurement_kind', 'unknown')}`; "
        "estimated values included: "
        f"`{report.get('estimated_values_included', 'unknown')}`.",
        f"Dataset seed: `{report.get('dataset_seed', 'unknown')}`; "
        f"query seed: `{report.get('query_seed', 'unknown')}`.",
        "Source control: `"
        + json.dumps(report.get("source_control", {}), sort_keys=True)
        + "`",
        "",
        "This report contains measured values from this run. "
        "No acceptance threshold is applied.",
        "",
    ]
    progress = report.get("progress", {})
    lines.extend(
        [
            "Last completed stage: "
            f"`{progress.get('last_successfully_completed_stage')}`",
            "",
        ]
    )
    if report.get("failure"):
        lines.extend(
            [
                "## Failure",
                "",
                "```json",
                json.dumps(report["failure"], indent=2),
                "```",
                "",
            ]
        )
    if report.get("cleanup"):
        lines.extend(
            [
                "## Cleanup",
                "",
                "```json",
                json.dumps(report["cleanup"], indent=2),
                "```",
                "",
            ]
        )
    if progress:
        lines.extend(
            [
                "## Execution progress",
                "",
                "```json",
                json.dumps(progress, indent=2, default=str),
                "```",
                "",
            ]
        )
    for dataset in report.get("datasets", []):
        lines.extend([f"## {dataset['row_count']:,} vectors", ""])
        lines.extend(
            [
                "| Execution | ANN index check | Scenario | Empty exact | "
                "Filter selectivity | "
                "Recall@10 | Underfill | p50 ms | p95 ms | p99 ms | Throughput QPS |",
                "| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | "
                "---: | --- |",
            ]
        )
        for result in dataset.get("results", []):
            latency = result.get("latency_ms", {})
            index_usage = result.get("index_usage", {})
            if index_usage.get("status") == "not_applicable":
                index_validity = "N/A (exact baseline)"
            else:
                index_validity = "yes" if index_usage.get("valid") else "NO"
            lines.append(
                "| {index} | {valid} | {scenario} | {empty} | {selectivity} | "
                "{recall} | {underfill} | {p50} | {p95} | {p99} | "
                "{throughput} |".format(
                    index=(
                        "Exact baseline"
                        if result.get("index") == "exact"
                        else result.get("index", "unknown")
                    ),
                    valid=index_validity,
                    scenario=result.get("scenario", "unfiltered"),
                    empty=result.get("empty_ground_truth_queries", 0),
                    selectivity=_display(result.get("mean_filter_selectivity")),
                    recall=_display(result.get("recall_at_10")),
                    underfill=_display(result.get("mean_underfill")),
                    p50=_display(latency.get("p50_ms")),
                    p95=_display(latency.get("p95_ms")),
                    p99=_display(latency.get("p99_ms")),
                    throughput="; ".join(
                        f"{item['workers']}c={_display(item['throughput_qps'])}"
                        for item in result.get("throughput", [])
                    ),
                )
            )
        lines.append("")
        lines.append(
            "Write overhead: `"
            + json.dumps(dataset.get("write_overhead", {}), sort_keys=True)
            + "`"
        )
        lines.append(
            "Warmup executions are reported separately from measured query latency; "
            "execution and transaction commit timings are separate. Vector update "
            "reports separate backup, update execution, restore and commit times."
        )
        lines.append("")
        lines.append(
            "```json\n"
            + json.dumps(dataset.get("index_details", []), indent=2)
            + "\n```"
        )
        lines.append("")
    return "\n".join(lines)


def _display(value: Any) -> str:
    return (
        "—"
        if value is None
        else f"{value:.4f}"
        if isinstance(value, float)
        else str(value)
    )


def _schema_name() -> str:
    return f"aura78_{uuid4().hex}"


def _schema_create_sql(schema: str) -> str:
    if not SCHEMA_RE.fullmatch(schema):
        raise ValueError("Invalid generated benchmark schema identifier")
    return f'CREATE SCHEMA "{schema}"'


def _schema_drop_sql(schema: str) -> str:
    if not SCHEMA_RE.fullmatch(schema):
        raise ValueError("Invalid generated benchmark schema identifier")
    return f'DROP SCHEMA IF EXISTS "{schema}" CASCADE'


def _create_schema(engine: Any, schema: str) -> None:
    with engine.begin() as connection:
        connection.execute(text(_schema_create_sql(schema)))


def _cleanup_schema(
    engine: Any, schema: str, primary_error: BaseException | None = None
) -> None:
    try:
        with engine.begin() as connection:
            connection.execute(text(_schema_drop_sql(schema)))
    except Exception as cleanup_error:
        if primary_error is None:
            raise
        primary_error.add_note(
            f"Benchmark schema cleanup also failed for {schema}: {cleanup_error}"
        )


def _write_report_files(
    report: dict[str, Any], output_dir: Path, *, suffix: str = ""
) -> tuple[Path, Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    run_id = str(report["run_id"])
    if not re.fullmatch(r"[0-9a-f]{32}", run_id):
        raise ValueError("Invalid AURA-78 report run ID")
    stem = f"aura78-{run_id}{suffix}"
    json_path = output_dir / f"{stem}.json"
    markdown_path = output_dir / f"{stem}.md"
    if json_path.exists() or markdown_path.exists():
        raise FileExistsError("A report for this benchmark run already exists.")
    report["report_files"] = {
        "json": json_path.name,
        "markdown": markdown_path.name,
    }
    report.setdefault(
        "report_writing", {"attempted": True, "succeeded": None, "error": None}
    )
    report["report_writing"]["attempted"] = True
    report["report_writing"]["succeeded"] = True
    created: list[Path] = []
    try:
        with json_path.open("x", encoding="utf-8") as stream:
            created.append(json_path)
            json.dump(report, stream, indent=2, default=str)
        with markdown_path.open("x", encoding="utf-8") as stream:
            created.append(markdown_path)
            stream.write(render_markdown(report))
    except BaseException:
        for path in created:
            try:
                path.unlink(missing_ok=True)
            except OSError:
                pass
        raise
    return json_path, markdown_path


def _validate_output_dir(output_dir: Path) -> Path:
    target = output_dir.resolve()
    evaluation_dir = Path(__file__).parents[2] / "evaluation" / "semantic_retrieval"
    evaluation_dir = evaluation_dir.resolve()
    if target == evaluation_dir or evaluation_dir in target.parents:
        raise ValueError(
            "Benchmark reports cannot be written into AURA-77 evaluation files."
        )
    return target


def _vector_literal(vector: Sequence[float]) -> str:
    return "[" + ",".join(format(value, ".8g") for value in vector) + "]"


def _table_name(schema: str) -> str:
    if not SCHEMA_RE.fullmatch(schema):
        raise ValueError("Invalid generated benchmark schema identifier")
    return f'"{schema}"."vectors"'


def _insert_batches(
    connection: Any,
    table: str,
    count: int,
    seed: int,
    batch_size: int = 250,
    *,
    start_id: int = 0,
) -> float:
    statement = text(
        f"INSERT INTO {table} (id,user_id,embedding,category,tags,entities,importance) "
        "VALUES (:id,:user_id,CAST(:embedding AS vector),:category,"
        "CAST(:tags AS jsonb),CAST(:entities AS jsonb),:importance)"
    )
    started = time.perf_counter()
    batch: list[dict[str, Any]] = []
    for row in generate_rows(count, seed=seed, start_id=start_id):
        batch.append(
            {
                "id": row.id,
                "user_id": row.user_id,
                "embedding": _vector_literal(row.vector),
                "category": row.category,
                "tags": json.dumps(row.tags),
                "entities": json.dumps(row.entities),
                "importance": row.importance,
            }
        )
        if len(batch) == batch_size:
            connection.execute(statement, batch)
            batch.clear()
    if batch:
        connection.execute(statement, batch)
    return time.perf_counter() - started


def _measure_insert_sample(
    connection: Any, table: str, row_count: int, seed: int, sample_size: int = 100
) -> float:
    duration = _insert_batches(connection, table, sample_size, seed, start_id=row_count)
    connection.execute(
        text(f"DELETE FROM {table} WHERE id >= :start_id"),
        {"start_id": row_count},
    )
    return duration


def _run_transaction(engine: Any, operation: Callable[[Any], Any]) -> tuple[Any, float]:
    """Measure operation execution and commit separately on one connection."""
    with engine.connect() as connection:
        transaction = connection.begin()
        try:
            result = operation(connection)
            commit_started = time.perf_counter()
            transaction.commit()
            commit_seconds = time.perf_counter() - commit_started
            return result, commit_seconds
        except BaseException:
            transaction.rollback()
            raise


def _build_index(
    connection: Any,
    *,
    schema: str,
    table: str,
    active_index_name: str | None,
    index_name: str,
    ddl: str,
) -> tuple[float, int]:
    if active_index_name is not None:
        if not re.fullmatch(r"aura78_(?:hnsw|ivfflat)_[a-z0-9_]+", active_index_name):
            raise RuntimeError("Refusing to drop an unexpected index name")
        connection.execute(
            text(f'DROP INDEX IF EXISTS "{schema}"."{active_index_name}"')
        )
    started = time.perf_counter()
    connection.execute(text(ddl))
    build_seconds = time.perf_counter() - started
    connection.execute(text(f"ANALYZE {table}"))
    size_bytes = connection.execute(
        text("SELECT pg_relation_size(CAST(:index_name AS regclass))"),
        {"index_name": f'"{schema}"."{index_name}"'},
    ).scalar_one()
    return build_seconds, size_bytes


def _measure_vector_update_sample(
    connection: Any, table: str, row_count: int, sample_size: int = 1000
) -> dict[str, float]:
    rows_to_update = min(sample_size, max(0, row_count - sample_size))
    if rows_to_update == 0:
        return {
            "backup_seconds": 0.0,
            "update_execution_seconds": 0.0,
            "restore_seconds": 0.0,
        }
    backup_started = time.perf_counter()
    connection.execute(
        text(
            "CREATE TEMP TABLE aura78_write_backup ON COMMIT DROP AS "
            f"SELECT id, embedding FROM {table} WHERE id < :sample_size"
        ),
        {"sample_size": rows_to_update},
    )
    backup_seconds = time.perf_counter() - backup_started
    started = time.perf_counter()
    connection.execute(
        text(
            f"UPDATE {table} AS target SET embedding = source.embedding "
            f"FROM {table} AS source WHERE target.id < :sample_size "
            "AND source.id = target.id + :sample_size"
        ),
        {"sample_size": rows_to_update},
    )
    update_seconds = time.perf_counter() - started
    restore_started = time.perf_counter()
    connection.execute(
        text(
            f"UPDATE {table} AS target SET embedding = backup.embedding "
            "FROM aura78_write_backup AS backup WHERE target.id = backup.id"
        )
    )
    return {
        "backup_seconds": backup_seconds,
        "update_execution_seconds": update_seconds,
        "restore_seconds": time.perf_counter() - restore_started,
    }


def _scenario_sql(scenario: str) -> str:
    return {
        "unfiltered": "",
        "category": " AND category='work'",
        "category_tags": " AND category='work' AND tags @> '[\"tag-00\"]'::jsonb",
        # Tenant restriction is applied separately in the user_id predicate.
        "small_tenant": "",
    }[scenario]


SCENARIOS = ("unfiltered", "category", "category_tags", "small_tenant")


def _query_ids(row_count: int) -> list[int]:
    return sorted(
        {0, 10, 40}
        | {min(row_count - 1, row_count * fraction // 12) for fraction in range(1, 12)}
    )


def _scenario_query_ids(row_count: int, scenario: str) -> list[int]:
    if scenario == "small_tenant":
        if row_count <= 40:
            raise ValueError("Small-tenant benchmark requires at least 41 vectors.")
        return [40]
    return _query_ids(row_count)


def _search(
    connection: Any, table: str, vector: str, user_id: str, scenario: str, k: int
) -> list[int]:
    statement = text(_nearest_query_sql(table, scenario))
    return list(
        connection.execute(
            statement, {"user_id": user_id, "query_vector": vector, "limit": k}
        ).scalars()
    )


def _nearest_query_sql(table: str, scenario: str) -> str:
    """Keep the ANN-supported distance order inside LIMIT, tie-sort its top K."""
    distance = "embedding <=> CAST(:query_vector AS vector)"
    return (
        "WITH nearest AS MATERIALIZED ("
        f"SELECT id, {distance} AS distance FROM {table} "
        f"WHERE user_id=:user_id{_scenario_sql(scenario)} "
        f"ORDER BY {distance} LIMIT :limit"
        ") SELECT id FROM nearest ORDER BY distance, id"
    )


def _assert_result_scope(
    connection: Any, table: str, ids: Sequence[int], user_id: str, scenario: str
) -> None:
    if not ids:
        return
    rows = (
        connection.execute(
            text(
                f"SELECT id FROM {table} "
                "WHERE id = ANY(CAST(:ids AS bigint[])) "
                f"AND user_id=:user_id{_scenario_sql(scenario)}"
            ),
            {"ids": list(ids), "user_id": user_id},
        )
        .scalars()
        .all()
    )
    if set(rows) != set(ids):
        raise RuntimeError(
            "Benchmark query returned a row outside the requested user/filter scope."
        )


def _filter_population(
    connection: Any, table: str, user_id: str, scenario: str
) -> tuple[int, int]:
    result = connection.execute(
        text(
            f"SELECT count(*) AS user_rows, "
            "count(*) FILTER (WHERE TRUE"
            f"{_scenario_sql(scenario)}) AS eligible_rows "
            f"FROM {table} WHERE user_id=:user_id"
        ),
        {"user_id": user_id},
    ).one()
    return int(result.user_rows), int(result.eligible_rows)


def _tenant_distribution(connection: Any, table: str) -> list[dict[str, Any]]:
    rows = connection.execute(
        text(
            "SELECT tenant_size, count(*) AS tenant_count, "
            "sum(memory_count) AS vector_count, min(memory_count) AS min_per_tenant, "
            "percentile_cont(0.5) WITHIN GROUP (ORDER BY memory_count) "
            "AS median_per_tenant, max(memory_count) AS max_per_tenant "
            "FROM (SELECT user_id, count(*) AS memory_count, "
            "CASE WHEN user_id='tenant-large' THEN 'large' "
            "WHEN user_id LIKE 'tenant-medium-%' THEN 'medium' ELSE 'small' END "
            "AS tenant_size FROM "
            f"{table} GROUP BY user_id) tenants "
            "GROUP BY tenant_size ORDER BY tenant_size"
        )
    ).mappings()
    return [dict(row) for row in rows]


def _run_query_scenarios(
    engine: Any,
    table: str,
    index_name: str,
    row_count: int,
    repeats: int,
    concurrency: Sequence[int],
    setting: str | None = None,
    ground_truth: Mapping[GroundTruthKey, Sequence[int]] | None = None,
    *,
    query_seed: int = DEFAULT_QUERY_SEED,
    on_progress: Callable[[str, Mapping[str, Any]], None] | None = None,
) -> tuple[
    list[dict[str, Any]], list[dict[str, Any]], dict[GroundTruthKey, tuple[int, ...]]
]:
    if index_name == "exact":
        if ground_truth is not None:
            raise ValueError("Exact baseline must capture a new ground-truth mapping.")
        captured_ground_truth: dict[GroundTruthKey, tuple[int, ...]] = {}
    else:
        if ground_truth is None:
            raise ValueError("ANN comparisons require pre-index exact ground truth.")
        captured_ground_truth = dict(ground_truth)
    results: list[dict[str, Any]] = []
    plans: list[dict[str, Any]] = []
    for scenario in SCENARIOS:
        query_ids = _scenario_query_ids(row_count, scenario)
        recalls: list[float] = []
        underfills: list[int] = []
        elapsed: list[float] = []
        scope_audits: list[tuple[list[int], str, str]] = []
        eligible_counts: list[int] = []
        selectivities: list[float] = []
        empty_ground_truth_cases = 0
        undefined_recall_samples = 0
        scenario_plans: list[dict[str, Any]] = []
        warmup_elapsed: list[float] = []
        for query_id in query_ids:
            query = _vector_literal(query_vector_for(query_id, seed=query_seed))
            # Select the tenant from the query row's deterministic bucket.
            user = tenant_for(query_id)
            key = (query_id, user, scenario)

            def exact_search(
                query_vector: str = query,
                query_user: str = user,
                query_scenario: Mapping[str, Any] = scenario,
            ) -> Sequence[int]:
                with engine.connect() as connection:
                    return _search(
                        connection,
                        table,
                        query_vector,
                        query_user,
                        query_scenario,
                        TOP_K,
                    )

            exact = list(
                resolve_exact_reference(
                    index_name, key, captured_ground_truth, exact_search
                )
            )
            if index_name == "exact" and on_progress is not None:
                on_progress(
                    "ground_truth",
                    {
                        "query_id": query_id,
                        "user_id": user,
                        "scenario": scenario,
                        "memory_ids": exact,
                    },
                )
            if not exact:
                empty_ground_truth_cases += 1
            scope_audits.append((exact, user, scenario))

            def run_one(
                _: int, query_vector: str, query_user: str, query_scenario: str
            ) -> tuple[list[int], float]:
                with engine.connect() as connection:
                    if setting:
                        connection.execute(text(setting))
                    start = time.perf_counter()
                    ids = _search(
                        connection,
                        table,
                        query_vector,
                        query_user,
                        query_scenario,
                        TOP_K,
                    )
                    elapsed_ms = (time.perf_counter() - start) * 1000
                    return ids, elapsed_ms

            _warmup_ids, warmup_ms = run_one(-1, query, user, scenario)
            warmup_elapsed.append(warmup_ms)
            if on_progress is not None:
                on_progress(
                    "query_sample",
                    {
                        "index": index_name,
                        "scenario": scenario,
                        "query_id": query_id,
                        "user_id": user,
                        "kind": "warmup",
                        "elapsed_ms": warmup_ms,
                        "result_count": len(_warmup_ids),
                    },
                )
            timed_candidates = []
            for repeat_index in range(repeats):
                ids, duration = run_one(repeat_index, query, user, scenario)
                timed_candidates.append((ids, duration))
                elapsed.append(duration)
                if on_progress is not None:
                    on_progress(
                        "query_sample",
                        {
                            "index": index_name,
                            "scenario": scenario,
                            "query_id": query_id,
                            "user_id": user,
                            "kind": "measured",
                            "repeat": repeat_index,
                            "elapsed_ms": duration,
                            "result_count": len(ids),
                            "memory_ids": ids,
                        },
                    )
                recall = compare_ann_results(ids, captured_ground_truth, key)
                if recall is None:
                    undefined_recall_samples += 1
                else:
                    recalls.append(recall)
            scope_audits.extend(
                (ids, user, scenario) for ids, _duration in timed_candidates
            )
            underfills.extend(
                result_underfill(len(ids), TOP_K, len(exact))
                for ids, _duration in timed_candidates
            )
            with engine.connect() as connection:
                if setting:
                    connection.execute(text(setting))
                plan = connection.execute(
                    text(
                        "EXPLAIN (ANALYZE, BUFFERS, SETTINGS, FORMAT JSON) "
                        + _nearest_query_sql(table, scenario)
                    ),
                    {"user_id": user, "query_vector": query, "limit": TOP_K},
                ).scalar_one()
                actual_indexes = sorted(used_index_names(plan))
                expected_index = None if index_name == "exact" else index_name
                used = (
                    None if expected_index is None else expected_index in actual_indexes
                )
                plan_record = {
                    "index": index_name,
                    "execution_mode": (
                        "exact_baseline" if index_name == "exact" else "ann"
                    ),
                    "scenario": scenario,
                    "query_id": query_id,
                    "expected_index": expected_index,
                    "index_used": used,
                    "actual_indexes": actual_indexes,
                    "plan": plan,
                }
                plans.append(plan_record)
                scenario_plans.append(plan_record)
                if on_progress is not None:
                    on_progress("plan", plan_record)
        concurrency_results = []
        for workers in concurrency:
            workload = [
                query_ids[index % len(query_ids)]
                for index in range(max(workers, repeats * len(query_ids)))
            ]
            started = time.perf_counter()
            with ThreadPoolExecutor(max_workers=workers) as pool:
                concurrent_results = list(
                    pool.map(
                        lambda item, current_scenario=scenario: run_concurrent_query(
                            engine,
                            table,
                            item,
                            current_scenario,
                            setting,
                            query_seed,
                        ),
                        workload,
                    )
                )
            duration = time.perf_counter() - started
            with engine.connect() as connection:
                for query_id, ids in zip(workload, concurrent_results, strict=True):
                    _assert_result_scope(
                        connection,
                        table,
                        ids,
                        tenant_for(query_id),
                        scenario,
                    )
                for ids, user, requested_scenario in scope_audits:
                    _assert_result_scope(
                        connection, table, ids, user, requested_scenario
                    )
                for query_id in query_ids:
                    total, eligible = _filter_population(
                        connection, table, tenant_for(query_id), scenario
                    )
                    eligible_counts.append(eligible)
                    selectivities.append(eligible / total if total else 0.0)
            concurrency_results.append(
                {
                    "workers": workers,
                    "queries": len(workload),
                    "elapsed_seconds": duration,
                    "throughput_qps": len(workload) / duration if duration else None,
                }
            )
            if on_progress is not None:
                on_progress(
                    "throughput_sample",
                    {
                        "index": index_name,
                        "scenario": scenario,
                        "workers": workers,
                        "queries": len(workload),
                        "elapsed_seconds": duration,
                        "throughput_qps": len(workload) / duration
                        if duration
                        else None,
                    },
                )
        result_record = {
            "index": index_name,
            "execution_mode": ("exact_baseline" if index_name == "exact" else "ann"),
            "scenario": scenario,
            "query_count": len(query_ids),
            "recall_at_10": statistics.fmean(recalls) if recalls else None,
            "empty_ground_truth_queries": empty_ground_truth_cases,
            "undefined_recall_samples": undefined_recall_samples,
            "mean_underfill": statistics.fmean(underfills) if underfills else None,
            "underfilled_query_rate": sum(value > 0 for value in underfills)
            / len(underfills)
            if underfills
            else None,
            "eligible_rows_min": min(eligible_counts) if eligible_counts else None,
            "eligible_rows_median": statistics.median(eligible_counts)
            if eligible_counts
            else None,
            "eligible_rows_max": max(eligible_counts) if eligible_counts else None,
            "mean_filter_selectivity": statistics.fmean(selectivities)
            if selectivities
            else None,
            "warmup": {
                "samples": len(warmup_elapsed),
                "total_ms": sum(warmup_elapsed),
                "included_in_latency_percentiles": False,
            },
            "latency_ms": latency_summary(elapsed),
            "throughput": concurrency_results,
            "index_usage": summarize_index_usage(index_name, scenario_plans),
        }
        results.append(result_record)
        if on_progress is not None:
            on_progress("result", result_record)
    return results, plans, captured_ground_truth


def run_concurrent_query(
    engine: Any,
    table: str,
    query_id: int,
    scenario: str,
    setting: str | None,
    query_seed: int = DEFAULT_QUERY_SEED,
) -> list[int]:
    query = _vector_literal(query_vector_for(query_id, seed=query_seed))
    user = tenant_for(query_id)
    with engine.connect() as connection:
        if setting:
            connection.execute(text(setting))
        return _search(connection, table, query, user, scenario, TOP_K)


def _set_run_stage(report: dict[str, Any], stage: str) -> None:
    report["progress"]["current_stage"] = stage


def _complete_run_stage(report: dict[str, Any], stage: str) -> None:
    report["progress"]["last_successfully_completed_stage"] = stage


def _record_failure(
    report: dict[str, Any], error: BaseException, raw_database_url: str | None
) -> None:
    status = "interrupted" if isinstance(error, KeyboardInterrupt) else "failed"
    report["status"] = status
    report["failure"] = {
        "stage": report["progress"].get("current_stage", "unknown"),
        "exception_type": type(error).__name__,
        "description": safe_error_description(error, raw_database_url),
    }


def _attach_secondary_error(
    primary: BaseException,
    secondary: BaseException,
    description: str,
) -> None:
    try:
        primary.add_note(description)
    except Exception:
        pass


def _record_query_progress(
    report: dict[str, Any],
    dataset_report: dict[str, Any],
    event: str,
    data: Mapping[str, Any],
) -> None:
    if event == "ground_truth":
        report["progress"]["exact_ground_truth"].append(dict(data))
    elif event == "plan":
        report["plans"].append(dict(data))
    elif event == "result":
        dataset_report["results"].append(dict(data))
    elif event in {"query_sample", "throughput_sample"}:
        report["progress"][event + "s"].append(dict(data))


def run_benchmark(
    *,
    sizes: Sequence[int] = REQUIRED_SIZES[:2],
    include_million: bool = False,
    allow_high_volume: bool = False,
    dataset_seed: int = DEFAULT_DATASET_SEED,
    query_seed: int = DEFAULT_QUERY_SEED,
    repeats: int = 2,
    concurrency: Sequence[int] = (1, 4),
    hnsw_configs: Sequence[Sequence[int]] | None = None,
    ivfflat_configs: Sequence[Sequence[int]] | None = None,
    output_dir: Path = Path("benchmark-results/aura78"),
) -> dict[str, Any]:
    started_at = datetime.now(UTC).isoformat()
    run_id = uuid4().hex
    requested_sizes = list(sizes)
    raw_database_url = os.getenv("AURA78_BENCHMARK_DATABASE_URL")
    report: dict[str, Any] = {
        "report_version": 3,
        "run_id": run_id,
        "status": "running",
        "started_at": started_at,
        "ended_at": None,
        "dataset_sizes": requested_sizes,
        "measurement_kind": "measured",
        "estimated_values_included": False,
        "generated_at": started_at,
        "dataset_seed": dataset_seed,
        "query_seed": query_seed,
        "source_control": {
            "git_metadata_available": False,
            "source_revision": None,
            "working_tree_modified": None,
        },
        "dimensions": DIMENSIONS,
        "top_k": TOP_K,
        "concurrency_levels": list(concurrency),
        "environment": {
            "client_platform": platform.platform(),
            "python_version": sys.version.split()[0],
            "client_cpu_count": os.cpu_count(),
            "database_server_cpu_count": None,
            "database_server_memory_bytes": None,
            "database_server_free_disk_bytes": None,
        },
        "datasets": [],
        "plans": [],
        "progress": {
            "current_stage": "setup",
            "last_successfully_completed_stage": None,
            "current_dataset_size": None,
            "current_index_configuration": None,
            "completed_dataset_configurations": [],
            "completed_index_configurations": [],
            "exact_ground_truth": [],
            "query_samples": [],
            "throughput_samples": [],
        },
        "cleanup": {
            "schema_cleanup_attempted": False,
            "schema_cleanup_succeeded": None,
            "schema_cleanup_error": None,
            "engine_dispose_attempted": False,
            "engine_dispose_succeeded": None,
            "engine_dispose_error": None,
        },
        "report_writing": {"attempted": False, "succeeded": None, "error": None},
    }
    try:
        report["source_control"] = source_control_metadata()
    except Exception:
        # Git metadata is useful provenance but must never prevent a benchmark.
        pass

    engine: Any | None = None
    schema: str | None = None
    schema_creation_attempted = False
    validated_output_dir: Path | None = None
    primary_error: BaseException | None = None
    primary_traceback = None

    try:
        validated_output_dir = _validate_output_dir(output_dir)
        url = validate_database_url(raw_database_url)
        selected_sizes = list(requested_sizes)
        if OPTIONAL_SIZE in selected_sizes and not include_million:
            raise ValueError("The 1M dataset requires include_million=True.")
        if include_million and OPTIONAL_SIZE not in selected_sizes:
            selected_sizes.append(OPTIONAL_SIZE)
        if not selected_sizes or any(
            size not in (*REQUIRED_SIZES, OPTIONAL_SIZE) for size in selected_sizes
        ):
            raise ValueError("Dataset sizes must be 10K, 100K, 500K, or optional 1M.")
        report["dataset_sizes"] = selected_sizes
        if any(size > 100_000 for size in selected_sizes) and not allow_high_volume:
            raise ValueError(
                "500K/1M runs require separate capacity review and "
                "allow_high_volume=True."
            )
        if repeats < 1 or any(value < 1 for value in concurrency):
            raise ValueError("repeats and concurrency values must be positive")
        engine = create_engine(url, pool_pre_ping=True)
        schema = _schema_name()
        if not SCHEMA_RE.fullmatch(schema):
            raise RuntimeError("Refusing to create an invalid benchmark schema")
        with engine.begin() as connection:
            env = (
                connection.execute(
                    text(
                        "SELECT current_database() AS database, "
                        "version() AS server_version, "
                        "(SELECT extversion FROM pg_extension "
                        "WHERE extname='vector') AS pgvector_version, "
                        "current_setting('shared_buffers') AS shared_buffers, "
                        "current_setting('work_mem') AS work_mem, "
                        "current_setting('maintenance_work_mem') "
                        "AS maintenance_work_mem"
                    )
                )
                .mappings()
                .one()
            )
            report["environment"].update(dict(env))
            report["environment"].update(
                {
                    "database_size_bytes": connection.execute(
                        text("SELECT pg_database_size(current_database())")
                    ).scalar_one(),
                }
            )
            if env["database"] != DATABASE_NAME:
                raise RuntimeError(
                    "Connected database name differs from the approved "
                    "benchmark database."
                )
            if "PostgreSQL 18" not in env["server_version"]:
                raise RuntimeError(
                    "Benchmark requires PostgreSQL 18; refusing to continue."
                )
            if env["pgvector_version"] != "0.8.7":
                raise RuntimeError(
                    "Benchmark requires the pre-installed pgvector 0.8.7 extension."
                )
        _complete_run_stage(report, "environment_validation")
        _set_run_stage(report, "setup")
        schema_creation_attempted = True
        _create_schema(engine, schema)
        _complete_run_stage(report, "schema_creation")
        table = _table_name(schema)
        for row_count in selected_sizes:
            report["progress"]["current_dataset_size"] = row_count
            report["progress"]["current_index_configuration"] = None
            dataset_report: dict[str, Any] = {
                "row_count": row_count,
                "repeats": repeats,
                "query_ids": _query_ids(row_count),
                "results": [],
                "index_details": [],
                "write_overhead": {},
            }
            report["datasets"].append(dataset_report)
            _set_run_stage(report, "setup")
            with engine.begin() as connection:
                connection.execute(
                    text(
                        f"CREATE TABLE {table} (id bigint PRIMARY KEY, "
                        "user_id text NOT NULL, embedding vector(1536) NOT NULL, "
                        "category text NOT NULL, tags jsonb NOT NULL, "
                        "entities jsonb NOT NULL, importance smallint NOT NULL)"
                    )
                )
            _complete_run_stage(report, "dataset_table_creation")
            _set_run_stage(report, "measurement")
            load_seconds, load_commit_seconds = _run_transaction(
                engine,
                partial(
                    _insert_batches,
                    table=table,
                    count=row_count,
                    seed=dataset_seed,
                ),
            )
            dataset_report.update(
                {
                    "initial_load_execution_seconds": load_seconds,
                    "initial_load_commit_seconds": load_commit_seconds,
                    "initial_load_rows_per_second_execution_only": row_count
                    / load_seconds
                    if load_seconds
                    else None,
                }
            )
            with engine.begin() as connection:
                connection.execute(text(f"ANALYZE {table}"))
                tenant_distribution = _tenant_distribution(connection, table)
            dataset_report.update(
                {
                    "tenant_distribution": tenant_distribution,
                }
            )
            _set_run_stage(report, "query_execution")
            _, _, ground_truth = _run_query_scenarios(
                engine,
                table,
                "exact",
                row_count,
                repeats,
                concurrency,
                query_seed=query_seed,
                on_progress=partial(_record_query_progress, report, dataset_report),
            )
            _complete_run_stage(report, "exact_query_execution")
            _set_run_stage(report, "measurement")
            no_index_insert_seconds, no_index_insert_commit_seconds = _run_transaction(
                engine,
                partial(
                    _measure_insert_sample,
                    table=table,
                    row_count=row_count,
                    seed=dataset_seed,
                ),
            )
            dataset_report["write_overhead"]["no_ann_index_insert_100_rows"] = {
                "execution_seconds": no_index_insert_seconds,
                "commit_seconds": no_index_insert_commit_seconds,
            }
            (
                no_index_update_timings,
                no_index_update_commit_seconds,
            ) = _run_transaction(
                engine,
                partial(
                    _measure_vector_update_sample,
                    table=table,
                    row_count=row_count,
                ),
            )
            dataset_report["write_overhead"]["no_ann_index_vector_update_1000_rows"] = {
                **no_index_update_timings,
                "commit_seconds": no_index_update_commit_seconds,
            }

            active_index_name: str | None = None
            configurations = generate_index_configurations(
                row_count,
                hnsw_configs=hnsw_configs,
                ivfflat_configs=ivfflat_configs,
            )
            dataset_report["index_configurations"] = configurations
            for config in configurations:
                kind = str(config["kind"])
                index_name = str(config["index_name"])
                report["progress"]["current_index_configuration"] = {
                    "kind": kind,
                    "identity": config["identity"],
                    "parameters": config["parameters"],
                }
                ddl, settings = index_ddl(table, config)
                index_detail: dict[str, Any] = {
                    "index": kind,
                    "identity": config["identity"],
                    "index_name": index_name,
                    "parameters": config["parameters"],
                    "configuration_status": "index_creation_started",
                }
                dataset_report["index_details"].append(index_detail)
                _set_run_stage(report, "index_creation")
                (build_seconds, size_bytes), build_commit_seconds = _run_transaction(
                    engine,
                    partial(
                        _build_index,
                        schema=schema,
                        table=table,
                        active_index_name=active_index_name,
                        index_name=index_name,
                        ddl=ddl,
                    ),
                )
                active_index_name = index_name
                index_detail.update(
                    {
                        "configuration_status": "index_built",
                        "build_execution_seconds": build_seconds,
                        "build_commit_seconds": build_commit_seconds,
                        "size_bytes": size_bytes,
                    }
                )
                _complete_run_stage(report, "index_creation")
                _set_run_stage(report, "query_execution")
                _, _, _ = _run_query_scenarios(
                    engine,
                    table,
                    index_name,
                    row_count,
                    repeats,
                    concurrency,
                    settings,
                    ground_truth,
                    query_seed=query_seed,
                    on_progress=partial(_record_query_progress, report, dataset_report),
                )
                index_detail["configuration_status"] = "ann_queries_completed"
                _complete_run_stage(report, f"{kind}_query_execution")
                _set_run_stage(report, "measurement")
                indexed_insert_seconds, indexed_insert_commit_seconds = (
                    _run_transaction(
                        engine,
                        partial(
                            _measure_insert_sample,
                            table=table,
                            row_count=row_count,
                            seed=dataset_seed,
                        ),
                    )
                )
                index_detail["indexed_insert_100_rows"] = {
                    "execution_seconds": indexed_insert_seconds,
                    "commit_seconds": indexed_insert_commit_seconds,
                }
                (
                    indexed_update_timings,
                    indexed_update_commit_seconds,
                ) = _run_transaction(
                    engine,
                    partial(
                        _measure_vector_update_sample,
                        table=table,
                        row_count=row_count,
                    ),
                )
                index_detail["indexed_vector_update_1000_rows"] = {
                    **indexed_update_timings,
                    "commit_seconds": indexed_update_commit_seconds,
                }
                scenario_results = [
                    row
                    for row in dataset_report["results"]
                    if row.get("index") == index_name
                ]
                index_detail.update(
                    {
                        "configuration_status": "completed",
                        "valid": all(
                            row["index_usage"]["valid"] for row in scenario_results
                        ),
                        "invalid_scenarios": [
                            row["scenario"]
                            for row in scenario_results
                            if not row["index_usage"]["valid"]
                        ],
                    }
                )
                report["progress"]["completed_index_configurations"].append(
                    {
                        "dataset_size": row_count,
                        "kind": kind,
                        "identity": config["identity"],
                    }
                )
                _complete_run_stage(report, f"{kind}_measurement")
            _set_run_stage(report, "cleanup")
            with engine.begin() as connection:
                connection.execute(text(f"DROP TABLE {table}"))
            report["progress"]["completed_dataset_configurations"].append(row_count)
            report["progress"]["current_index_configuration"] = None
            _complete_run_stage(report, f"dataset_{row_count}_completed")
        report["progress"]["current_dataset_size"] = None
        _complete_run_stage(report, "all_datasets_completed")
    except BaseException as exc:
        primary_error = exc
        primary_traceback = exc.__traceback__
        _record_failure(report, exc, raw_database_url)

    if engine is not None:
        if schema_creation_attempted and schema is not None:
            report["cleanup"]["schema_cleanup_attempted"] = True
            _set_run_stage(report, "cleanup")
            try:
                _cleanup_schema(engine, schema)
                report["cleanup"]["schema_cleanup_succeeded"] = True
                _complete_run_stage(report, "schema_cleanup")
            except BaseException as exc:
                report["cleanup"]["schema_cleanup_succeeded"] = False
                report["cleanup"]["schema_cleanup_error"] = {
                    "exception_type": type(exc).__name__,
                    "description": safe_error_description(exc, raw_database_url),
                }
                if primary_error is None:
                    primary_error = exc
                    primary_traceback = exc.__traceback__
                    _record_failure(report, exc, raw_database_url)
                else:
                    _attach_secondary_error(
                        primary_error,
                        exc,
                        "Benchmark schema cleanup also failed: "
                        + safe_error_description(exc, raw_database_url),
                    )
        report["cleanup"]["engine_dispose_attempted"] = True
        try:
            engine.dispose()
            report["cleanup"]["engine_dispose_succeeded"] = True
        except BaseException as exc:
            report["cleanup"]["engine_dispose_succeeded"] = False
            report["cleanup"]["engine_dispose_error"] = {
                "exception_type": type(exc).__name__,
                "description": safe_error_description(exc, raw_database_url),
            }
            if primary_error is None:
                primary_error = exc
                primary_traceback = exc.__traceback__
                _set_run_stage(report, "cleanup")
                _record_failure(report, exc, raw_database_url)
            else:
                _attach_secondary_error(
                    primary_error,
                    exc,
                    "Database engine disposal also failed: "
                    + safe_error_description(exc, raw_database_url),
                )

    report["ended_at"] = datetime.now(UTC).isoformat()
    if primary_error is None:
        report["status"] = "completed"
    else:
        report["status"] = (
            "interrupted" if isinstance(primary_error, KeyboardInterrupt) else "failed"
        )

    if validated_output_dir is not None:
        report["report_writing"]["attempted"] = True
        try:
            _write_report_files(
                report,
                validated_output_dir,
                suffix="" if primary_error is None else "-incomplete",
            )
            report["report_writing"]["succeeded"] = True
        except BaseException as exc:
            report["report_writing"]["succeeded"] = False
            report["report_writing"]["error"] = {
                "exception_type": type(exc).__name__,
                "description": safe_error_description(exc, raw_database_url),
            }
            if primary_error is None:
                primary_error = exc
                primary_traceback = exc.__traceback__
                _set_run_stage(report, "report_writing")
                _record_failure(report, exc, raw_database_url)
                report["ended_at"] = datetime.now(UTC).isoformat()
                try:
                    _write_report_files(report, validated_output_dir, suffix="-failed")
                except BaseException as fallback_error:
                    _attach_secondary_error(
                        primary_error,
                        fallback_error,
                        "Failed to write fallback incomplete report: "
                        + safe_error_description(fallback_error, raw_database_url),
                    )
            elif primary_error is not exc:
                _attach_secondary_error(
                    primary_error,
                    exc,
                    "Failed to write incomplete benchmark report: "
                    + safe_error_description(exc, raw_database_url),
                )

    if primary_error is not None:
        raise primary_error.with_traceback(primary_traceback)
    return report


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--sizes",
        nargs="+",
        type=int,
        choices=(*REQUIRED_SIZES, OPTIONAL_SIZE),
        default=list(REQUIRED_SIZES[:2]),
    )
    parser.add_argument(
        "--include-million",
        action="store_true",
        help="Include the optional 1M dataset.",
    )
    parser.add_argument(
        "--allow-high-volume",
        action="store_true",
        help="Explicitly confirm capacity was reviewed for 500K/1M data.",
    )
    parser.add_argument(
        "--dataset-seed",
        "--seed",
        dest="dataset_seed",
        type=int,
        default=DEFAULT_DATASET_SEED,
        help="Seed for deterministic dataset vectors (legacy alias: --seed).",
    )
    parser.add_argument(
        "--query-seed",
        type=int,
        default=DEFAULT_QUERY_SEED,
        help="Seed for deterministic query vectors.",
    )
    parser.add_argument("--repeats", type=int, default=2)
    parser.add_argument(
        "--concurrency",
        nargs="+",
        type=int,
        default=[1, 4],
        help="Client concurrency levels (default: 1 and 4).",
    )
    parser.add_argument(
        "--hnsw-config",
        action="append",
        nargs=3,
        type=int,
        metavar=("M", "EF_CONSTRUCTION", "EF_SEARCH"),
        help=(
            "Repeatable HNSW configuration; at most four "
            "(default: 16 64 40 and 16 64 100)."
        ),
    )
    parser.add_argument(
        "--ivfflat-config",
        action="append",
        nargs=2,
        type=int,
        metavar=("LISTS", "PROBES"),
        help=(
            "Repeatable IVFFlat configuration; at most four "
            "(defaults are row-count based)."
        ),
    )
    parser.add_argument(
        "--output-dir", type=Path, default=Path("benchmark-results/aura78")
    )
    args = parser.parse_args(argv)
    if OPTIONAL_SIZE in args.sizes and not args.include_million:
        parser.error("1M is optional; pass --include-million explicitly.")
    if (
        500_000 in args.sizes or OPTIONAL_SIZE in args.sizes
    ) and not args.allow_high_volume:
        parser.error("500K/1M requires capacity review and --allow-high-volume.")
    try:
        report = run_benchmark(
            sizes=args.sizes,
            include_million=args.include_million,
            allow_high_volume=args.allow_high_volume,
            dataset_seed=args.dataset_seed,
            query_seed=args.query_seed,
            repeats=args.repeats,
            concurrency=args.concurrency,
            hnsw_configs=args.hnsw_config,
            ivfflat_configs=args.ivfflat_config,
            output_dir=args.output_dir,
        )
    except Exception as exc:
        print(f"AURA-78 benchmark refused or failed: {exc}", file=sys.stderr)
        for note in getattr(exc, "__notes__", ()):
            print(f"AURA-78 additional diagnostic: {note}", file=sys.stderr)
        return 2
    print(
        json.dumps(
            {
                "datasets": [item["row_count"] for item in report["datasets"]],
                "environment": report["environment"],
            },
            indent=2,
            default=str,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
