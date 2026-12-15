import json
import socket
from contextlib import contextmanager
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock

import pytest
from sqlalchemy.engine import make_url

import app.commands.aura78_vector_benchmark as benchmark
from app.commands.aura78_vector_benchmark import (
    DIMENSIONS,
    _cleanup_schema,
    _create_schema,
    _run_query_scenarios,
    _schema_create_sql,
    _schema_drop_sql,
    _schema_name,
    _table_name,
    _validate_output_dir,
    _write_report_files,
    compare_ann_results,
    generate_index_configurations,
    generate_rows,
    index_ddl,
    latency_summary,
    plan_uses_index,
    query_vector_for,
    recall_at_k,
    render_markdown,
    resolve_exact_reference,
    result_underfill,
    run_benchmark,
    source_control_metadata,
    summarize_index_usage,
    tenant_for,
    validate_database_url,
)


class _RunnerResult:
    def __init__(self, *, mapping=None, scalar=0):
        self._mapping = mapping
        self._scalar = scalar

    def mappings(self):
        return self

    def one(self):
        return self._mapping

    def scalar_one(self):
        return self._scalar


class _RunnerConnection:
    def __init__(self, engine):
        self.engine = engine

    def execute(self, statement, _parameters=None):
        sql = str(statement)
        self.engine.statements.append(sql)
        if "current_database() AS database" in sql:
            return _RunnerResult(
                mapping={
                    "database": "aura_aura78_bench",
                    "server_version": "PostgreSQL 18.6",
                    "pgvector_version": "0.8.7",
                    "shared_buffers": "128MB",
                    "work_mem": "4MB",
                    "maintenance_work_mem": "64MB",
                }
            )
        if "pg_database_size" in sql:
            return _RunnerResult(scalar=100_000)
        if "pg_relation_size" in sql:
            return _RunnerResult(scalar=4096)
        return _RunnerResult()


class _RunnerEngine:
    def __init__(self):
        self.statements = []
        self.connection = _RunnerConnection(self)
        self.disposed = False

    @contextmanager
    def begin(self):
        yield self.connection

    def dispose(self):
        self.disposed = True


class _FakeTransaction:
    def __init__(self):
        self.committed = False
        self.rolled_back = False

    def commit(self):
        self.committed = True

    def rollback(self):
        self.rolled_back = True


class _TransactionConnection:
    def __init__(self):
        self.transaction = _FakeTransaction()

    def begin(self):
        return self.transaction


class _TransactionEngine:
    def __init__(self):
        self.connection = _TransactionConnection()

    @contextmanager
    def connect(self):
        yield self.connection


class _PlanResult:
    def __init__(self, plan):
        self.plan = plan

    def scalar_one(self):
        return self.plan


class _PlanConnection:
    def __init__(self, expected_index=None):
        self.expected_index = expected_index

    def execute(self, statement, _parameters=None):
        del _parameters
        if "EXPLAIN" in str(statement) and self.expected_index:
            return _PlanResult(
                [
                    {
                        "Plan": {
                            "Node Type": "Index Scan",
                            "Index Name": self.expected_index,
                        }
                    }
                ]
            )
        return _PlanResult([{"Plan": {"Node Type": "Seq Scan"}}])


class _PlanEngine:
    def __init__(self, expected_index=None):
        self.connection = _PlanConnection(expected_index)

    @contextmanager
    def connect(self):
        yield self.connection


def _install_runner_fakes(
    monkeypatch,
    *,
    fail_after_schema=False,
    interruption=False,
    cleanup_failure=False,
    write_reports=False,
    failure_exception=None,
):
    engine = _RunnerEngine()
    events = []
    exact_mapping = {}
    insert_seeds = []
    query_seeds = []
    monkeypatch.setenv(
        "AURA78_BENCHMARK_DATABASE_URL",
        "postgresql+psycopg://user:secret@localhost:5432/aura_aura78_bench",
    )
    monkeypatch.setenv("AURA78_BENCHMARK_PORT", "5432")
    monkeypatch.setattr(
        benchmark.socket,
        "getaddrinfo",
        lambda *_args, **_kwargs: [
            (socket.AF_INET, socket.SOCK_STREAM, 6, "", ("127.0.0.1", 5432))
        ],
    )
    monkeypatch.setattr(benchmark, "create_engine", lambda *_args, **_kwargs: engine)
    monkeypatch.setattr(
        benchmark,
        "source_control_metadata",
        lambda: {
            "git_metadata_available": True,
            "source_revision": "test-revision",
            "working_tree_modified": True,
        },
    )
    monkeypatch.setattr(
        benchmark, "_create_schema", lambda *_args: events.append("create_schema")
    )

    def fake_cleanup(*_args):
        events.append("cleanup_schema")
        if cleanup_failure:
            raise RuntimeError("synthetic cleanup failure")

    monkeypatch.setattr(benchmark, "_cleanup_schema", fake_cleanup)
    if not write_reports:
        monkeypatch.setattr(
            benchmark, "_write_report_files", lambda *_args, **_kwargs: None
        )
    monkeypatch.setattr(benchmark, "_tenant_distribution", lambda *_args: [])

    def fake_insert(_connection, table, count, seed):
        del table, count
        insert_seeds.append(seed)
        return 0.25

    def fake_insert_sample(_connection, table, row_count, seed):
        del table, row_count, seed
        return 0.05

    def fake_vector_update(_connection, table, row_count):
        del table, row_count
        return {
            "backup_seconds": 0.01,
            "update_execution_seconds": 0.02,
            "restore_seconds": 0.03,
        }

    monkeypatch.setattr(benchmark, "_insert_batches", fake_insert)
    monkeypatch.setattr(benchmark, "_measure_insert_sample", fake_insert_sample)
    monkeypatch.setattr(benchmark, "_measure_vector_update_sample", fake_vector_update)
    monkeypatch.setattr(
        benchmark,
        "_run_transaction",
        lambda _engine, operation: (operation(engine.connection), 0.004),
    )

    def fake_query_scenarios(
        _engine,
        _table,
        index_name,
        _row_count,
        _repeats,
        _concurrency,
        _setting=None,
        ground_truth=None,
        *,
        query_seed,
        on_progress=None,
    ):
        query_seeds.append(query_seed)
        if index_name == "exact":
            assert not any("CREATE INDEX" in sql for sql in engine.statements)
            events.append("exact_baseline")
            exact_mapping.update({(1, "tenant-large", "unfiltered"): (1, 2)})
            exact_result = {
                "index": "exact",
                "execution_mode": "exact_baseline",
                "scenario": "unfiltered",
                "index_usage": summarize_index_usage("exact", []),
            }
            if on_progress:
                on_progress(
                    "ground_truth",
                    {
                        "query_id": 1,
                        "user_id": "tenant-large",
                        "scenario": "unfiltered",
                        "memory_ids": [1, 2],
                    },
                )
                on_progress("result", exact_result)
            return (
                [exact_result],
                [],
                exact_mapping,
            )
        assert ground_truth is exact_mapping
        assert (1, "tenant-large", "unfiltered") in ground_truth
        if on_progress:
            on_progress(
                "query_sample",
                {
                    "index": index_name,
                    "scenario": "unfiltered",
                    "query_id": 1,
                    "kind": "measured",
                    "elapsed_ms": 1.25,
                    "result_count": 2,
                },
            )
        if fail_after_schema:
            if interruption:
                raise KeyboardInterrupt("synthetic interrupt")
            raise failure_exception or RuntimeError(
                "synthetic failure after schema creation"
            )
        events.append(index_name)
        index_was_used = not index_name.endswith("hnsw_m16_efc64_efs40")
        plan = {"index_used": index_was_used}
        usage = summarize_index_usage(index_name, [plan])
        result = {
            "index": index_name,
            "execution_mode": "ann",
            "scenario": "unfiltered",
            "index_usage": usage,
        }
        if on_progress:
            on_progress("plan", plan)
            on_progress("result", result)
        return (
            [result],
            [],
            ground_truth,
        )

    monkeypatch.setattr(benchmark, "_run_query_scenarios", fake_query_scenarios)
    return engine, events, insert_seeds, query_seeds


def test_synthetic_rows_are_deterministic_normalized_and_multi_tenant():
    first = list(generate_rows(45, seed=44, dimensions=8))
    second = list(generate_rows(45, seed=44, dimensions=8))

    assert first == second
    assert len({row.user_id for row in first}) > 1
    assert {tenant_for(0), tenant_for(10), tenant_for(40)} == {
        "tenant-large",
        "tenant-medium-00",
        "tenant-small-040",
    }
    assert all(
        sum(value * value for value in row.vector) == pytest.approx(1.0)
        for row in first
    )
    assert first[0].vector == query_vector_for(0, seed=44, dimensions=8)


def test_simplified_benchmark_filter_scenarios_are_explicit_and_scoped():
    assert benchmark.SCENARIOS == (
        "unfiltered",
        "category",
        "category_tags",
        "small_tenant",
    )
    assert "category='work'" in benchmark._scenario_sql("category_tags")
    assert "tag-00" in benchmark._scenario_sql("category_tags")
    assert "importance" not in benchmark._scenario_sql("category_tags")
    assert benchmark._scenario_query_ids(10_000, "small_tenant") == [40]
    assert benchmark.tenant_for(40) == "tenant-small-040"
    with pytest.raises(ValueError, match="at least 41 vectors"):
        benchmark._scenario_query_ids(40, "small_tenant")


def test_category_and_tag_filter_has_deterministic_eligible_rows():
    rows = list(generate_rows(64, seed=5, dimensions=8))
    assert any(row.category == "work" and "tag-00" in row.tags for row in rows)


def test_search_keeps_vector_order_inside_ann_limited_subquery():
    sql = benchmark._nearest_query_sql('"aura78_test"."vectors"', "category_tags")
    assert "WITH nearest AS MATERIALIZED" in sql
    assert "WHERE user_id=:user_id AND category='work'" in sql
    assert "tags @> '[\"tag-00\"]'::jsonb" in sql
    assert "ORDER BY embedding <=> CAST(:query_vector AS vector) LIMIT :limit" in sql
    assert sql.endswith("SELECT id FROM nearest ORDER BY distance, id")


def test_generator_supports_deterministic_nonzero_start_id():
    rows = list(generate_rows(2, seed=2, dimensions=4, start_id=10))
    assert [row.id for row in rows] == [10, 11]
    assert rows == list(generate_rows(2, seed=2, dimensions=4, start_id=10))


def test_dataset_and_query_seeds_are_independent_and_deterministic():
    dataset_a = list(generate_rows(2, seed=101, dimensions=8))
    dataset_a_repeat = list(generate_rows(2, seed=101, dimensions=8))
    dataset_b = list(generate_rows(2, seed=102, dimensions=8))
    query_a = query_vector_for(3, seed=201, dimensions=8)
    query_a_repeat = query_vector_for(3, seed=201, dimensions=8)
    query_b = query_vector_for(3, seed=202, dimensions=8)

    assert dataset_a == dataset_a_repeat
    assert dataset_a[0].vector != dataset_b[0].vector
    assert query_a == query_a_repeat
    assert query_a != query_b


@pytest.mark.parametrize(
    "url",
    [
        None,
        "sqlite:///aura78_bench",
        "postgresql://localhost/aura",
        "postgresql://localhost/aura_test",
    ],
)
def test_database_target_validation_fails_closed(url):
    with pytest.raises(ValueError):
        validate_database_url(url)


def test_database_target_validation_accepts_only_benchmark_database_name():
    result = validate_database_url(
        "postgresql+psycopg://user:secret@127.0.0.1:5432/aura_aura78_bench"
    )
    assert isinstance(
        result, type(make_url("postgresql://localhost/aura_aura78_bench"))
    )
    assert result.database == "aura_aura78_bench"
    assert result.host == "127.0.0.1"
    assert result.port == 5432


def test_database_url_accepts_explicit_alternate_loopback_port(monkeypatch):
    resolved = []

    def resolve(host, port, **_kwargs):
        resolved.append((host, port))
        return [
            (
                socket.AF_INET,
                socket.SOCK_STREAM,
                socket.IPPROTO_TCP,
                "",
                ("127.0.0.1", port),
            )
        ]

    monkeypatch.setenv("AURA78_BENCHMARK_PORT", "55433")
    monkeypatch.setattr(benchmark.socket, "getaddrinfo", resolve)

    result = validate_database_url(
        "postgresql+psycopg://user:secret@127.0.0.1:55433/aura_aura78_bench"
    )

    assert result.port == 55433
    assert resolved == [("127.0.0.1", 55433)]


@pytest.mark.parametrize("port", ["0", "80", "65536", "five", " 55433"])
def test_database_port_configuration_rejects_invalid_values(monkeypatch, port):
    monkeypatch.setenv("AURA78_BENCHMARK_PORT", port)
    with pytest.raises(ValueError, match="AURA78_BENCHMARK_PORT"):
        validate_database_url(
            "postgresql+psycopg://user:secret@localhost:55433/aura_aura78_bench"
        )


@pytest.mark.parametrize(
    ("host", "address", "family"),
    [
        ("127.0.0.1", "127.0.0.1", socket.AF_INET),
        ("::1", "::1", socket.AF_INET6),
        ("localhost", "127.0.0.1", socket.AF_INET),
    ],
)
def test_database_url_accepts_resolved_loopback_addresses(
    monkeypatch, host, address, family
):
    monkeypatch.setattr(
        benchmark.socket,
        "getaddrinfo",
        lambda *_args, **_kwargs: [
            (family, socket.SOCK_STREAM, socket.IPPROTO_TCP, "", (address, 5432))
        ],
    )
    result = validate_database_url(
        f"postgresql+psycopg://user:secret@{f'[{host}]' if ':' in host else host}:5432/"
        "aura_aura78_bench"
    )
    assert result.host == address


@pytest.mark.parametrize(
    "addresses",
    [
        ["203.0.113.9"],
        ["127.0.0.1", "203.0.113.9"],
    ],
)
def test_database_url_rejects_non_loopback_or_mixed_resolution(monkeypatch, addresses):
    def resolve(*_args, **_kwargs):
        return [
            (
                socket.AF_INET,
                socket.SOCK_STREAM,
                socket.IPPROTO_TCP,
                "",
                (address, 5432),
            )
            for address in addresses
        ]

    monkeypatch.setattr(benchmark.socket, "getaddrinfo", resolve)
    with pytest.raises(ValueError, match="(?i)every resolved.*loopback"):
        validate_database_url(
            "postgresql+psycopg://user:secret@localhost:5432/aura_aura78_bench"
        )


def test_database_url_fails_closed_when_dns_resolution_fails(monkeypatch):
    def fail_resolution(*_args, **_kwargs):
        raise socket.gaierror("synthetic resolver failure")

    monkeypatch.setattr(benchmark.socket, "getaddrinfo", fail_resolution)
    with pytest.raises(ValueError, match="could not be resolved"):
        validate_database_url(
            "postgresql+psycopg://user:secret@localhost:5432/aura_aura78_bench"
        )


@pytest.mark.parametrize(
    "url",
    [
        "postgresql+psycopg://user:secret@db.example:5432/aura_aura78_bench",
        "postgresql+psycopg://user:secret@localhost:5433/aura_aura78_bench",
        "postgresql+psycopg://user:secret@localhost:5432/aura_aura78_bench ",
        "postgresql+psycopg://user:secret@localhost:5432/aura_aura78_bench#fragment",
    ],
)
def test_database_url_rejects_invalid_hostname_port_and_formatting(url):
    with pytest.raises(ValueError):
        validate_database_url(url)


@pytest.mark.parametrize(
    "url",
    [
        "postgresql+psycopg://user:secret@db.example:5432/aura_aura78_bench",
        "postgresql+psycopg://user:secret@localhost:5433/aura_aura78_bench",
        "postgresql+psycopg://user:secret@localhost:5432/aura_prod",
        "postgresql+psycopg://user:secret@localhost:5432/aura_aura78_bench?sslmode=disable",
    ],
)
def test_database_target_validation_rejects_unapproved_host_port_or_url_options(url):
    with pytest.raises(ValueError):
        validate_database_url(url)


def test_high_volume_run_is_refused_before_engine_creation(monkeypatch, tmp_path):
    monkeypatch.setenv(
        "AURA78_BENCHMARK_DATABASE_URL",
        "postgresql://user:secret@localhost:5432/aura_aura78_bench",
    )
    with pytest.raises(ValueError, match="capacity review"):
        run_benchmark(sizes=[500_000], output_dir=tmp_path)


def test_cli_passes_approved_concurrency_levels_to_runner(monkeypatch, capsys):
    captured = {}

    def fake_run_benchmark(**kwargs):
        captured.update(kwargs)
        return {"datasets": [], "environment": {}}

    monkeypatch.setattr(benchmark, "run_benchmark", fake_run_benchmark)

    assert benchmark.main(["--sizes", "10000", "--concurrency", "1", "4"]) == 0
    capsys.readouterr()
    assert captured["sizes"] == [10_000]
    assert captured["concurrency"] == [1, 4]


def test_runner_ignores_application_database_url(monkeypatch, tmp_path):
    monkeypatch.delenv("AURA78_BENCHMARK_DATABASE_URL", raising=False)
    monkeypatch.setenv(
        "DATABASE_URL", "postgresql://user:secret@localhost/aura_aura78_bench"
    )
    with pytest.raises(ValueError, match="AURA78_BENCHMARK_DATABASE_URL"):
        run_benchmark(sizes=[10_000], output_dir=tmp_path)


def test_schema_is_unique_and_creation_cleanup_are_confined_to_it():
    first = _schema_name()
    second = _schema_name()

    assert first != second
    assert _schema_create_sql(first) == f'CREATE SCHEMA "{first}"'
    assert _schema_drop_sql(first) == f'DROP SCHEMA IF EXISTS "{first}" CASCADE'
    assert _table_name(first) == f'"{first}"."vectors"'
    with pytest.raises(ValueError):
        _schema_drop_sql('public" CASCADE; DROP DATABASE aura')


class _FakeConnection:
    def __init__(self, engine):
        self.engine = engine

    def execute(self, statement):
        sql = str(statement)
        self.engine.statements.append(sql)
        if self.engine.fail_drop and sql.startswith("DROP SCHEMA"):
            raise RuntimeError("synthetic cleanup failure")


class _FakeEngine:
    def __init__(self, *, fail_drop=False):
        self.fail_drop = fail_drop
        self.statements = []
        self.connection = _FakeConnection(self)

    @contextmanager
    def begin(self):
        yield self.connection


def test_schema_cleanup_runs_after_success_and_failure_without_masking_original():
    schema = _schema_name()
    engine = _FakeEngine()
    _create_schema(engine, schema)
    original = RuntimeError("failure after schema creation")
    _cleanup_schema(engine, schema, original)
    assert engine.statements == [
        f'CREATE SCHEMA "{schema}"',
        f'DROP SCHEMA IF EXISTS "{schema}" CASCADE',
    ]
    assert getattr(original, "__notes__", []) == []

    failing_engine = _FakeEngine(fail_drop=True)
    _create_schema(failing_engine, schema)
    _cleanup_schema(failing_engine, schema, original)
    assert any(
        "cleanup also failed" in note for note in getattr(original, "__notes__", [])
    )
    with pytest.raises(RuntimeError, match="cleanup failure"):
        _cleanup_schema(failing_engine, schema)


def test_metrics_handle_recall_underfill_and_latency_percentiles():
    assert recall_at_k([1, 3, 2], [1, 2, 4], 3) == pytest.approx(2 / 3)
    assert recall_at_k([4], [], 10) is None
    assert recall_at_k([1], [1, 2, 3], 3) == pytest.approx(1 / 3)
    assert recall_at_k([1, 3], [1, 2], 2) == pytest.approx(0.5)
    assert result_underfill(7, 10) == 3
    assert result_underfill(12, 10) == 0
    assert result_underfill(3, 10, eligible_count=3) == 0
    assert latency_summary([1.0, 2.0, 3.0, 4.0])["p50_ms"] == pytest.approx(2.5)
    assert latency_summary([])["p99_ms"] is None


def test_report_generation_is_machine_readable_and_markdown():
    report = {
        "generated_at": "fixed-time",
        "environment": {"server": "PostgreSQL 18"},
        "datasets": [
            {
                "row_count": 10_000,
                "results": [
                    {
                        "index": "hnsw",
                        "scenario": "unfiltered",
                        "recall_at_10": 0.9,
                        "mean_underfill": 0.0,
                        "latency_ms": {"p50_ms": 1.0, "p95_ms": 2.0, "p99_ms": 3.0},
                    }
                ],
                "index_details": [{"build_seconds": 2.0}],
            }
        ],
    }

    encoded = json.dumps(report)
    markdown = render_markdown(report)

    assert json.loads(encoded) == report
    assert "10,000 vectors" in markdown
    assert "Recall@10" in markdown
    assert "hnsw" in markdown
    assert "1.0000" in markdown


def test_production_vector_dimensions_are_fixed_at_1536():
    assert DIMENSIONS == 1536


def test_default_vector_is_1536_dimensional_and_normalized():
    vector = next(generate_rows(1, seed=9)).vector
    assert len(vector) == 1536
    assert sum(value * value for value in vector) == pytest.approx(1.0)


def test_ann_reference_uses_persisted_ground_truth_without_running_search(monkeypatch):
    key = (42, "tenant-small-042", "category")
    ground_truth = {}
    exact_calls = []

    exact = resolve_exact_reference("exact", key, ground_truth, lambda: [4, 5])
    assert exact == (4, 5)

    def unexpected_exact_search():
        exact_calls.append(True)
        raise AssertionError("ANN path attempted to regenerate exact ground truth")

    candidate_reference = resolve_exact_reference(
        "aura78_hnsw_m16_efc64_efs40",
        key,
        ground_truth,
        unexpected_exact_search,
    )
    assert candidate_reference == (4, 5)
    assert exact_calls == []
    assert compare_ann_results([5, 4], ground_truth, key) == 1.0


def test_ann_plan_detection_recurses_through_explain_json():
    plan = [
        {
            "Plan": {
                "Node Type": "Limit",
                "Plans": [
                    {
                        "Node Type": "Index Scan",
                        "Index Name": "aura78_hnsw_m16_efc64_efs40",
                    }
                ],
            }
        }
    ]
    assert plan_uses_index(plan, "aura78_hnsw_m16_efc64_efs40")
    assert not plan_uses_index(plan, "aura78_ivfflat_lists10_probes4")


def test_exact_index_usage_is_na_and_missing_ann_index_is_invalid():
    exact = summarize_index_usage("exact", [{"index_used": None}])
    missing_hnsw = summarize_index_usage(
        "aura78_hnsw_m16_efc64_efs40", [{"index_used": False}]
    )
    used_ivfflat = summarize_index_usage(
        "aura78_ivfflat_lists10_probes4", [{"index_used": True}]
    )

    assert exact == {
        "status": "not_applicable",
        "expected_index": None,
        "used_for_all_plans": None,
        "non_using_plan_count": None,
        "valid": None,
    }
    assert missing_hnsw["valid"] is False
    assert missing_hnsw["status"] == "invalid"
    assert used_ivfflat["valid"] is True

    markdown = render_markdown(
        {
            "dataset_seed": 101,
            "query_seed": 201,
            "datasets": [
                {
                    "row_count": 10_000,
                    "results": [
                        {
                            "index": "exact",
                            "index_usage": exact,
                            "scenario": "unfiltered",
                        }
                    ],
                }
            ],
        }
    )
    assert "Exact baseline" in markdown
    assert "N/A (exact baseline)" in markdown
    assert "Dataset seed: `101`; query seed: `201`." in markdown


def test_query_scenario_reports_exact_as_na_and_ann_as_index_verified(monkeypatch):
    mode = {"value": "exact"}
    search_calls = []
    progress_events = []
    monkeypatch.setattr(benchmark, "_query_ids", lambda _count: [1])
    monkeypatch.setattr(benchmark, "_assert_result_scope", lambda *_args: None)
    monkeypatch.setattr(benchmark, "_filter_population", lambda *_args: (10, 5))

    def fake_search(_connection, _table, vector, user, scenario, _limit):
        search_calls.append((vector, user, scenario))
        return [1, 2] if mode["value"] == "exact" else [2, 1]

    monkeypatch.setattr(benchmark, "_search", fake_search)
    exact_results, exact_plans, ground_truth = _run_query_scenarios(
        _PlanEngine(),
        '"aura78_test"."vectors"',
        "exact",
        10_000,
        1,
        (1,),
        query_seed=202,
        on_progress=lambda event, data: progress_events.append((event, data)),
    )
    assert exact_plans[0]["execution_mode"] == "exact_baseline"
    assert exact_plans[0]["index_used"] is None
    assert exact_results[0]["index_usage"]["status"] == "not_applicable"
    assert any(event == "query_sample" for event, _data in progress_events)
    assert any(event == "throughput_sample" for event, _data in progress_events)
    exact_first_search = search_calls[0]

    mode["value"] = "ann"
    search_calls.clear()
    index_name = "aura78_hnsw_m16_efc64_efs40"
    ann_results, ann_plans, reused = _run_query_scenarios(
        _PlanEngine(index_name),
        '"aura78_test"."vectors"',
        index_name,
        10_000,
        1,
        (1,),
        "SET hnsw.ef_search = 40",
        ground_truth,
        query_seed=202,
        on_progress=lambda event, data: progress_events.append((event, data)),
    )

    assert reused == ground_truth
    assert search_calls[0] == exact_first_search
    assert ann_plans[0]["index_used"] is True
    assert ann_results[0]["index_usage"]["status"] == "valid"
    assert ann_results[0]["recall_at_10"] == 1.0


def test_query_failure_keeps_completed_warmup_and_repeat_samples(monkeypatch):
    monkeypatch.setattr(benchmark, "_query_ids", lambda _count: [1])
    monkeypatch.setattr(benchmark, "_assert_result_scope", lambda *_args: None)
    monkeypatch.setattr(benchmark, "_filter_population", lambda *_args: (10, 5))
    calls = 0

    def fail_on_second_timed_query(*_args):
        nonlocal calls
        calls += 1
        if calls == 4:
            raise RuntimeError("synthetic second repeat failure")
        return [1, 2]

    monkeypatch.setattr(benchmark, "_search", fail_on_second_timed_query)
    events = []

    with pytest.raises(RuntimeError, match="second repeat failure"):
        _run_query_scenarios(
            _PlanEngine(),
            '"aura78_test"."vectors"',
            "exact",
            10_000,
            2,
            (1,),
            query_seed=202,
            on_progress=lambda event, data: events.append((event, data)),
        )

    samples = [data for event, data in events if event == "query_sample"]
    assert [sample["kind"] for sample in samples] == ["warmup", "measured"]
    assert samples[1]["repeat"] == 0
    assert samples[1]["elapsed_ms"] >= 0


def test_parameter_sweeps_are_bounded_unique_and_report_every_setting():
    configs = generate_index_configurations(10_000)
    assert len(configs) == 4
    assert len({config["identity"] for config in configs}) == 4
    assert configs[0]["parameters"] == {
        "m": 16,
        "ef_construction": 64,
        "ef_search": 40,
    }
    assert configs[-1]["parameters"] == {"lists": 10, "probes": 8}
    ddl, setting = index_ddl('"aura78_test"."vectors"', configs[0])
    assert "m=16, ef_construction=64" in ddl
    assert setting == "SET hnsw.ef_search = 40"
    with pytest.raises(ValueError, match="At most four"):
        generate_index_configurations(10_000, hnsw_configs=[(16, 64, 40)] * 5)


def test_report_files_are_written_with_complete_metadata(tmp_path):
    report = {
        "report_version": 3,
        "run_id": "a" * 32,
        "measurement_kind": "measured",
        "estimated_values_included": False,
        "dataset_seed": 13,
        "query_seed": 29,
        "source_control": {
            "git_metadata_available": True,
            "source_revision": "fixture-revision",
            "working_tree_modified": False,
        },
        "environment": {
            "client_platform": "test client",
            "database_server_cpu_count": None,
            "database_server_memory_bytes": None,
            "database_server_free_disk_bytes": None,
        },
        "datasets": [],
    }
    json_path, markdown_path = _write_report_files(report, tmp_path)
    stored = json.loads(json_path.read_text(encoding="utf-8"))
    markdown = markdown_path.read_text(encoding="utf-8")
    assert stored["measurement_kind"] == "measured"
    assert stored["estimated_values_included"] is False
    assert stored["dataset_seed"] == 13
    assert stored["query_seed"] == 29
    assert stored["source_control"]["source_revision"] == "fixture-revision"
    assert stored["environment"]["database_server_memory_bytes"] is None
    assert "measured values" in markdown
    assert "Dataset seed: `13`; query seed: `29`." in markdown
    assert "fixture-revision" in markdown


def test_successful_report_is_not_overwritten_for_same_run_id(tmp_path):
    report = {
        "run_id": "b" * 32,
        "status": "completed",
        "datasets": [],
    }
    json_path, markdown_path = _write_report_files(report, tmp_path)
    original_json = json_path.read_bytes()
    original_markdown = markdown_path.read_bytes()

    with pytest.raises(FileExistsError):
        _write_report_files(report, tmp_path)

    assert json_path.read_bytes() == original_json
    assert markdown_path.read_bytes() == original_markdown


def test_git_metadata_is_reported_when_available(monkeypatch, tmp_path):
    calls = iter(
        [
            SimpleNamespace(stdout="abc123\n"),
            SimpleNamespace(stdout=" M README.md\n"),
        ]
    )
    run = Mock(side_effect=lambda *_args, **_kwargs: next(calls))
    monkeypatch.setattr(benchmark.subprocess, "run", run)

    metadata = source_control_metadata(tmp_path)

    assert metadata == {
        "git_metadata_available": True,
        "source_revision": "abc123",
        "working_tree_modified": True,
    }
    assert run.call_count == 2


def test_git_metadata_unavailable_does_not_raise(monkeypatch, tmp_path):
    monkeypatch.setattr(
        benchmark.subprocess,
        "run",
        Mock(side_effect=FileNotFoundError("git unavailable")),
    )

    assert source_control_metadata(tmp_path) == {
        "git_metadata_available": False,
        "source_revision": None,
        "working_tree_modified": None,
    }


def test_git_revision_is_kept_when_worktree_status_is_unavailable(
    monkeypatch, tmp_path
):
    calls = iter(
        [
            SimpleNamespace(stdout="def456\n"),
            FileNotFoundError("git status unavailable"),
        ]
    )

    def fake_run(*_args, **_kwargs):
        result = next(calls)
        if isinstance(result, Exception):
            raise result
        return result

    monkeypatch.setattr(benchmark.subprocess, "run", fake_run)
    assert source_control_metadata(tmp_path) == {
        "git_metadata_available": True,
        "source_revision": "def456",
        "working_tree_modified": None,
    }


def test_run_transaction_reports_operation_and_commit_separately(monkeypatch):
    engine = _TransactionEngine()
    clock_values = iter([10.0, 10.25])
    monkeypatch.setattr(benchmark.time, "perf_counter", lambda: next(clock_values))

    result, commit_seconds = benchmark._run_transaction(engine, lambda _conn: 2.5)

    assert result == 2.5
    assert commit_seconds == pytest.approx(0.25)
    assert engine.connection.transaction.committed
    assert not engine.connection.transaction.rolled_back


def test_runner_orders_exact_capture_before_indexes_and_reuses_it_for_both_ann_families(
    monkeypatch, tmp_path
):
    engine, events, insert_seeds, query_seeds = _install_runner_fakes(monkeypatch)

    report = run_benchmark(
        sizes=[10_000],
        dataset_seed=101,
        query_seed=202,
        repeats=1,
        concurrency=(1,),
        hnsw_configs=((16, 64, 40),),
        ivfflat_configs=((10, 4),),
        output_dir=tmp_path,
    )

    assert events[0] == "create_schema"
    assert events[1] == "exact_baseline"
    assert events[-1] == "cleanup_schema"
    assert len([event for event in events if event.startswith("aura78_")]) == 2
    assert insert_seeds == [101]
    assert query_seeds == [202, 202, 202]
    assert report["dataset_seed"] == 101
    assert report["query_seed"] == 202
    assert report["source_control"] == {
        "git_metadata_available": True,
        "source_revision": "test-revision",
        "working_tree_modified": True,
    }
    index_details = report["datasets"][0]["index_details"]
    assert report["datasets"][0]["results"][0]["execution_mode"] == "exact_baseline"
    assert (
        report["datasets"][0]["results"][0]["index_usage"]["status"] == "not_applicable"
    )
    assert index_details[0]["valid"] is False
    assert index_details[1]["valid"] is True
    assert index_details[0]["configuration_status"] == "completed"
    assert report["status"] == "completed"
    assert report["cleanup"]["schema_cleanup_attempted"] is True
    assert report["cleanup"]["schema_cleanup_succeeded"] is True
    assert len(report["progress"]["completed_index_configurations"]) == 2
    assert report["datasets"][0]["initial_load_commit_seconds"] == 0.004
    assert index_details[0]["build_commit_seconds"] == 0.004
    assert index_details[0]["indexed_vector_update_1000_rows"] == {
        "backup_seconds": 0.01,
        "update_execution_seconds": 0.02,
        "restore_seconds": 0.03,
        "commit_seconds": 0.004,
    }
    assert engine.disposed


def test_runner_cleans_created_schema_after_post_creation_failure(
    monkeypatch, tmp_path
):
    original_error = RuntimeError("synthetic failure after schema creation")
    engine, events, _insert_seeds, _query_seeds = _install_runner_fakes(
        monkeypatch,
        fail_after_schema=True,
        write_reports=True,
        failure_exception=original_error,
    )
    with pytest.raises(RuntimeError, match="synthetic failure") as raised:
        run_benchmark(
            sizes=[10_000],
            repeats=1,
            concurrency=(1,),
            hnsw_configs=((16, 64, 40),),
            ivfflat_configs=((10, 4),),
            output_dir=tmp_path,
        )

    assert raised.value is original_error
    assert events[0] == "create_schema"
    assert events[-1] == "cleanup_schema"
    assert engine.disposed
    incomplete_reports = list(tmp_path.glob("*-incomplete.json"))
    assert len(incomplete_reports) == 1
    incomplete = json.loads(incomplete_reports[0].read_text(encoding="utf-8"))
    incomplete_markdown = next(tmp_path.glob("*-incomplete.md")).read_text(
        encoding="utf-8"
    )
    assert incomplete["status"] == "failed"
    assert incomplete["failure"]["stage"] == "query_execution"
    assert len(incomplete["datasets"][0]["results"]) == 1
    assert incomplete["progress"]["query_samples"][0]["elapsed_ms"] == 1.25
    assert "Execution progress" in incomplete_markdown
    assert "synthetic failure after schema creation" in incomplete_markdown
    assert incomplete["datasets"][0]["initial_load_execution_seconds"] == 0.25
    assert (
        incomplete["datasets"][0]["index_details"][0]["configuration_status"]
        == "index_built"
    )
    assert incomplete["cleanup"]["schema_cleanup_succeeded"] is True


def test_setup_failure_writes_safe_incomplete_report_without_creating_engine(
    monkeypatch, tmp_path
):
    engine, _events, _insert_seeds, _query_seeds = _install_runner_fakes(
        monkeypatch, write_reports=True
    )
    monkeypatch.setenv(
        "AURA78_BENCHMARK_DATABASE_URL",
        "postgresql+psycopg://user:secret@localhost:5432/wrong_database",
    )

    with pytest.raises(ValueError, match="Database name"):
        run_benchmark(sizes=[10_000], output_dir=tmp_path)

    incomplete = json.loads(
        next(tmp_path.glob("*-incomplete.json")).read_text(encoding="utf-8")
    )
    assert incomplete["status"] == "failed"
    assert incomplete["failure"]["stage"] == "setup"
    assert "secret" not in json.dumps(incomplete)
    assert incomplete["cleanup"]["schema_cleanup_attempted"] is False
    assert not engine.disposed


def test_index_creation_failure_writes_progress_and_cleans_schema(
    monkeypatch, tmp_path
):
    engine, events, _insert_seeds, _query_seeds = _install_runner_fakes(
        monkeypatch, write_reports=True
    )
    index_error = RuntimeError("synthetic index build failure")
    monkeypatch.setattr(
        benchmark,
        "_build_index",
        Mock(side_effect=index_error),
    )

    with pytest.raises(RuntimeError) as raised:
        run_benchmark(
            sizes=[10_000],
            repeats=1,
            concurrency=(1,),
            hnsw_configs=((16, 64, 40),),
            ivfflat_configs=((10, 4),),
            output_dir=tmp_path,
        )

    assert raised.value is index_error
    incomplete = json.loads(
        next(tmp_path.glob("*-incomplete.json")).read_text(encoding="utf-8")
    )
    assert incomplete["failure"]["stage"] == "index_creation"
    assert incomplete["progress"]["current_index_configuration"]["kind"] == "hnsw"
    assert incomplete["datasets"][0]["results"]
    assert (
        incomplete["datasets"][0]["index_details"][0]["configuration_status"]
        == "index_creation_started"
    )
    assert events[-1] == "cleanup_schema"
    assert engine.disposed


def test_cleanup_failure_is_recorded_without_hiding_benchmark_exception(
    monkeypatch, tmp_path
):
    original_error = RuntimeError("query execution failed")
    _engine, _events, _insert_seeds, _query_seeds = _install_runner_fakes(
        monkeypatch,
        fail_after_schema=True,
        cleanup_failure=True,
        write_reports=True,
        failure_exception=original_error,
    )

    with pytest.raises(RuntimeError) as raised:
        run_benchmark(
            sizes=[10_000],
            repeats=1,
            concurrency=(1,),
            hnsw_configs=((16, 64, 40),),
            ivfflat_configs=((10, 4),),
            output_dir=tmp_path,
        )

    assert raised.value is original_error
    incomplete = json.loads(
        next(tmp_path.glob("*-incomplete.json")).read_text(encoding="utf-8")
    )
    assert incomplete["status"] == "failed"
    assert incomplete["failure"]["exception_type"] == "RuntimeError"
    assert incomplete["failure"]["description"] == "query execution failed"
    assert incomplete["cleanup"]["schema_cleanup_succeeded"] is False
    assert (
        "synthetic cleanup failure"
        in incomplete["cleanup"]["schema_cleanup_error"]["description"]
    )
    assert any("cleanup also failed" in note for note in raised.value.__notes__)


def test_keyboard_interrupt_writes_interrupted_report_and_propagates(
    monkeypatch, tmp_path
):
    _install_runner_fakes(
        monkeypatch,
        fail_after_schema=True,
        interruption=True,
        write_reports=True,
    )

    with pytest.raises(KeyboardInterrupt, match="synthetic interrupt"):
        run_benchmark(
            sizes=[10_000],
            repeats=1,
            concurrency=(1,),
            hnsw_configs=((16, 64, 40),),
            ivfflat_configs=((10, 4),),
            output_dir=tmp_path,
        )

    incomplete = json.loads(
        next(tmp_path.glob("*-incomplete.json")).read_text(encoding="utf-8")
    )
    assert incomplete["status"] == "interrupted"
    assert incomplete["failure"]["stage"] == "query_execution"


def test_report_write_failure_is_raised_and_fallback_report_is_failed(
    monkeypatch, tmp_path
):
    _install_runner_fakes(monkeypatch)
    real_writer = _write_report_files
    calls = 0
    write_error = OSError("synthetic report disk failure")

    def fail_once(report, output_dir, *, suffix=""):
        nonlocal calls
        calls += 1
        if calls == 1:
            raise write_error
        return real_writer(report, output_dir, suffix=suffix)

    monkeypatch.setattr(benchmark, "_write_report_files", fail_once)
    with pytest.raises(OSError) as raised:
        run_benchmark(
            sizes=[10_000],
            repeats=1,
            concurrency=(1,),
            hnsw_configs=((16, 64, 40),),
            ivfflat_configs=((10, 4),),
            output_dir=tmp_path,
        )

    assert raised.value is write_error
    fallback = json.loads(
        next(tmp_path.glob("*-failed.json")).read_text(encoding="utf-8")
    )
    assert fallback["status"] == "failed"
    assert fallback["failure"]["stage"] == "report_writing"
    assert fallback["report_writing"]["succeeded"] is True
    assert (
        "synthetic report disk failure"
        in fallback["report_writing"]["error"]["description"]
    )
    assert calls == 2


def test_report_path_cannot_target_aura77_evaluation_files():
    evaluation_dir = Path(__file__).parents[1] / "evaluation" / "semantic_retrieval"
    with pytest.raises(ValueError, match="AURA-77"):
        _validate_output_dir(evaluation_dir)
