# AURA-78 vector search benchmark

Generated: 2026-12-15T07:11:36.224567+00:00
Run ID: `c58cddab1aa34863bd514f14f4705db8`; status: **failed**
Started: `2026-12-15T07:11:36.224567+00:00`; ended: `2026-12-15T07:28:56.486846+00:00`
Environment: `{"client_cpu_count": 12, "client_platform": "Windows-11-10.0.26300-SP0", "database": "aura_aura78_bench", "database_server_cpu_count": null, "database_server_free_disk_bytes": null, "database_server_memory_bytes": null, "database_size_bytes": 8271551, "maintenance_work_mem": "64MB", "pgvector_version": "0.8.7", "python_version": "3.13.15", "server_version": "PostgreSQL 18.7 (Debian 18.7-1.pgdg12+2) on x86_64-pc-linux-gnu, compiled by gcc (Debian 12.2.0-14+deb12u1) 12.2.0, 64-bit", "shared_buffers": "128MB", "work_mem": "4MB"}`
Measurement kind: `measured`; estimated values included: `False`.
Dataset seed: `7801`; query seed: `7801`.
Source control: `{"git_metadata_available": true, "source_revision": "14dcbd3e669fde71187f0c1e0686287c19a00c33", "working_tree_modified": true}`

This report contains measured values from this run. No acceptance threshold is applied.

Last completed stage: `schema_cleanup`

## Failure

```json
{
  "stage": "index_creation",
  "exception_type": "OperationalError",
  "description": "(psycopg.errors.ProgramLimitExceeded) memory required is 65 MB, maintenance_work_mem is 64 MB\n[SQL: CREATE INDEX \"aura78_ivfflat_lists100_probes20\" ON \"aura78_22c57e7c7df041ae841cfbea9de01de7\".\"vectors\" USING ivfflat (embedding vector_cosine_ops) WITH (lists=100)]\n(Background on this error at: https://sqlalche.me/e/21/e3q8)"
}
```

## Cleanup

```json
{
  "schema_cleanup_attempted": true,
  "schema_cleanup_succeeded": true,
  "schema_cleanup_error": null,
  "engine_dispose_attempted": true,
  "engine_dispose_succeeded": true,
  "engine_dispose_error": null
}
```

## Execution progress

```json
{
  "current_stage": "cleanup",
  "last_successfully_completed_stage": "schema_cleanup",
  "current_dataset_size": 100000,
  "current_index_configuration": {
    "kind": "ivfflat",
    "identity": "ivfflat_lists100_probes20",
    "parameters": {
      "lists": 100,
      "probes": 20
    }
  },
  "completed_dataset_configurations": [],
  "completed_index_configurations": [
    {
      "dataset_size": 100000,
      "kind": "hnsw",
      "identity": "hnsw_m16_efc64_efs40"
    },
    {
      "dataset_size": 100000,
      "kind": "hnsw",
      "identity": "hnsw_m16_efc64_efs100"
    },
    {
      "dataset_size": 100000,
      "kind": "ivfflat",
      "identity": "ivfflat_lists50_probes8"
    }
  ],
  "exact_ground_truth": [
    {
      "query_id": 0,
      "user_id": "tenant-large",
      "scenario": "unfiltered",
      "memory_ids": [
        0,
        21806,
        54004,
        9309,
        57608,
        94005,
        83307,
        30300,
        86808,
        51504
      ]
    },
    {
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "scenario": "unfiltered",
      "memory_ids": [
        10,
        98430,
        58110,
        30210,
        88430,
        43010,
        74210,
        32420,
        99830,
        38210
      ]
    },
    {
      "query_id": 40,
      "user_id": "tenant-small-040",
      "scenario": "unfiltered",
      "memory_ids": [
        40,
        81040,
        39640,
        16840,
        24640,
        32440,
        72040,
        51040,
        51640,
        69640
      ]
    },
    {
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "scenario": "unfiltered",
      "memory_ids": [
        8333,
        36113,
        83033,
        30133,
        80633,
        5523,
        24613,
        84423,
        99833,
        19713
      ]
    },
    {
      "query_id": 16666,
      "user_id": "tenant-small-466",
      "scenario": "unfiltered",
      "memory_ids": [
        16666,
        40666,
        44866,
        82666,
        36466,
        56266,
        73666,
        6466,
        5866,
        35266
      ]
    },
    {
      "query_id": 25000,
      "user_id": "tenant-large",
      "scenario": "unfiltered",
      "memory_ids": [
        25000,
        43703,
        95602,
        39503,
        69108,
        15503,
        32108,
        58906,
        96602,
        92107
      ]
    },
    {
      "query_id": 33333,
      "user_id": "tenant-medium-03",
      "scenario": "unfiltered",
      "memory_ids": [
        33333,
        64023,
        92713,
        86813,
        633,
        28013,
        83023,
        37713,
        54533,
        94033
      ]
    },
    {
      "query_id": 41666,
      "user_id": "tenant-small-266",
      "scenario": "unfiltered",
      "memory_ids": [
        41666,
        97466,
        6266,
        4466,
        56066,
        81866,
        83666,
        82466,
        62666,
        65066
      ]
    },
    {
      "query_id": 50000,
      "user_id": "tenant-large",
      "scenario": "unfiltered",
      "memory_ids": [
        50000,
        52507,
        84800,
        22009,
        93506,
        70406,
        39302,
        50108,
        15401,
        57905
      ]
    },
    {
      "query_id": 58333,
      "user_id": "tenant-medium-03",
      "scenario": "unfiltered",
      "memory_ids": [
        58333,
        42723,
        57123,
        73913,
        3323,
        51533,
        29413,
        81223,
        89523,
        79513
      ]
    },
    {
      "query_id": 66666,
      "user_id": "tenant-small-066",
      "scenario": "unfiltered",
      "memory_ids": [
        66666,
        10266,
        91266,
        36066,
        79866,
        48666,
        67866,
        46266,
        74466,
        12666
      ]
    },
    {
      "query_id": 75000,
      "user_id": "tenant-large",
      "scenario": "unfiltered",
      "memory_ids": [
        75000,
        63108,
        89202,
        18206,
        20402,
        55306,
        36505,
        27802,
        96003,
        63105
      ]
    },
    {
      "query_id": 83333,
      "user_id": "tenant-medium-03",
      "scenario": "unfiltered",
      "memory_ids": [
        83333,
        81223,
        62033,
        57533,
        63913,
        3813,
        82533,
        14913,
        76823,
        62213
      ]
    },
    {
      "query_id": 91666,
      "user_id": "tenant-small-466",
      "scenario": "unfiltered",
      "memory_ids": [
        91666,
        94066,
        62266,
        32266,
        88666,
        40666,
        79066,
        68866,
        86866,
        20266
      ]
    },
    {
      "query_id": 0,
      "user_id": "tenant-large",
      "scenario": "category",
      "memory_ids": [
        0,
        54004,
        57608,
        30300,
        86808,
        51504,
        97600,
        40100,
        60104,
        39208
      ]
    },
    {
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "scenario": "category",
      "memory_ids": [
        32420,
        17420,
        7120,
        32720,
        95520,
        1820,
        69420,
        80120,
        66720,
        21320
      ]
    },
    {
      "query_id": 40,
      "user_id": "tenant-small-040",
      "scenario": "category",
      "memory_ids": [
        40,
        81040,
        39640,
        16840,
        24640,
        32440,
        72040,
        51040,
        51640,
        69640
      ]
    },
    {
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "scenario": "category",
      "memory_ids": []
    },
    {
      "query_id": 16666,
      "user_id": "tenant-small-466",
      "scenario": "category",
      "memory_ids": []
    },
    {
      "query_id": 25000,
      "user_id": "tenant-large",
      "scenario": "category",
      "memory_ids": [
        25000,
        69108,
        32108,
        50108,
        5608,
        42508,
        87308,
        53804,
        23208,
        99008
      ]
    },
    {
      "query_id": 33333,
      "user_id": "tenant-medium-03",
      "scenario": "category",
      "memory_ids": []
    },
    {
      "query_id": 41666,
      "user_id": "tenant-small-266",
      "scenario": "category",
      "memory_ids": []
    },
    {
      "query_id": 50000,
      "user_id": "tenant-large",
      "scenario": "category",
      "memory_ids": [
        50000,
        84800,
        50108,
        47200,
        18300,
        46004,
        23804,
        69400,
        7108,
        4908
      ]
    },
    {
      "query_id": 58333,
      "user_id": "tenant-medium-03",
      "scenario": "category",
      "memory_ids": []
    },
    {
      "query_id": 66666,
      "user_id": "tenant-small-066",
      "scenario": "category",
      "memory_ids": []
    },
    {
      "query_id": 75000,
      "user_id": "tenant-large",
      "scenario": "category",
      "memory_ids": [
        75000,
        63108,
        68800,
        82804,
        45308,
        93704,
        1400,
        18704,
        22600,
        46900
      ]
    },
    {
      "query_id": 83333,
      "user_id": "tenant-medium-03",
      "scenario": "category",
      "memory_ids": []
    },
    {
      "query_id": 91666,
      "user_id": "tenant-small-466",
      "scenario": "category",
      "memory_ids": []
    },
    {
      "query_id": 0,
      "user_id": "tenant-large",
      "scenario": "category_tags",
      "memory_ids": [
        0,
        51504,
        97600,
        73408,
        15200,
        26800,
        75104,
        49904,
        55200,
        89904
      ]
    },
    {
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "scenario": "category_tags",
      "memory_ids": [
        7120,
        32720,
        95520,
        66720,
        70720,
        37920,
        75520,
        9520,
        14320,
        68320
      ]
    },
    {
      "query_id": 40,
      "user_id": "tenant-small-040",
      "scenario": "category_tags",
      "memory_ids": [
        81040,
        24640,
        51040,
        53440,
        45040,
        42640,
        4240,
        57040,
        85840,
        69040
      ]
    },
    {
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "scenario": "category_tags",
      "memory_ids": []
    },
    {
      "query_id": 16666,
      "user_id": "tenant-small-466",
      "scenario": "category_tags",
      "memory_ids": []
    },
    {
      "query_id": 25000,
      "user_id": "tenant-large",
      "scenario": "category_tags",
      "memory_ids": [
        99008,
        76400,
        76208,
        59104,
        86800,
        93904,
        4000,
        55904,
        66704,
        93808
      ]
    },
    {
      "query_id": 33333,
      "user_id": "tenant-medium-03",
      "scenario": "category_tags",
      "memory_ids": []
    },
    {
      "query_id": 41666,
      "user_id": "tenant-small-266",
      "scenario": "category_tags",
      "memory_ids": []
    },
    {
      "query_id": 50000,
      "user_id": "tenant-large",
      "scenario": "category_tags",
      "memory_ids": [
        50000,
        84800,
        47200,
        50800,
        95600,
        304,
        28400,
        95200,
        17600,
        73408
      ]
    },
    {
      "query_id": 58333,
      "user_id": "tenant-medium-03",
      "scenario": "category_tags",
      "memory_ids": []
    },
    {
      "query_id": 66666,
      "user_id": "tenant-small-066",
      "scenario": "category_tags",
      "memory_ids": []
    },
    {
      "query_id": 75000,
      "user_id": "tenant-large",
      "scenario": "category_tags",
      "memory_ids": [
        68800,
        18704,
        41808,
        34704,
        1008,
        85104,
        27600,
        14800,
        4000,
        67904
      ]
    },
    {
      "query_id": 83333,
      "user_id": "tenant-medium-03",
      "scenario": "category_tags",
      "memory_ids": []
    },
    {
      "query_id": 91666,
      "user_id": "tenant-small-466",
      "scenario": "category_tags",
      "memory_ids": []
    },
    {
      "query_id": 40,
      "user_id": "tenant-small-040",
      "scenario": "small_tenant",
      "memory_ids": [
        40,
        81040,
        39640,
        16840,
        24640,
        32440,
        72040,
        51040,
        51640,
        69640
      ]
    }
  ],
  "query_samples": [
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 59.99450001399964,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 59.72359998850152,
      "result_count": 10,
      "memory_ids": [
        0,
        21806,
        54004,
        9309,
        57608,
        94005,
        83307,
        30300,
        86808,
        51504
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 43.247199966572225,
      "result_count": 10,
      "memory_ids": [
        0,
        21806,
        54004,
        9309,
        57608,
        94005,
        83307,
        30300,
        86808,
        51504
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "warmup",
      "elapsed_ms": 18.75689998269081,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 18.19699996849522,
      "result_count": 10,
      "memory_ids": [
        10,
        98430,
        58110,
        30210,
        88430,
        43010,
        74210,
        32420,
        99830,
        38210
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 26.88389999093488,
      "result_count": 10,
      "memory_ids": [
        10,
        98430,
        58110,
        30210,
        88430,
        43010,
        74210,
        32420,
        99830,
        38210
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "warmup",
      "elapsed_ms": 6.9342999486252666,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 9.00510000064969,
      "result_count": 10,
      "memory_ids": [
        40,
        81040,
        39640,
        16840,
        24640,
        32440,
        72040,
        51040,
        51640,
        69640
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 9.277200035285205,
      "result_count": 10,
      "memory_ids": [
        40,
        81040,
        39640,
        16840,
        24640,
        32440,
        72040,
        51040,
        51640,
        69640
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 18.399499997030944,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 20.107799966353923,
      "result_count": 10,
      "memory_ids": [
        8333,
        36113,
        83033,
        30133,
        80633,
        5523,
        24613,
        84423,
        99833,
        19713
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 17.880700004752725,
      "result_count": 10,
      "memory_ids": [
        8333,
        36113,
        83033,
        30133,
        80633,
        5523,
        24613,
        84423,
        99833,
        19713
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 16666,
      "user_id": "tenant-small-466",
      "kind": "warmup",
      "elapsed_ms": 7.012200017925352,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 16666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 8.165999955963343,
      "result_count": 10,
      "memory_ids": [
        16666,
        40666,
        44866,
        82666,
        36466,
        56266,
        73666,
        6466,
        5866,
        35266
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 16666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 7.227499969303608,
      "result_count": 10,
      "memory_ids": [
        16666,
        40666,
        44866,
        82666,
        36466,
        56266,
        73666,
        6466,
        5866,
        35266
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 25000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 54.79720002040267,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 25000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 40.121199970599264,
      "result_count": 10,
      "memory_ids": [
        25000,
        43703,
        95602,
        39503,
        69108,
        15503,
        32108,
        58906,
        96602,
        92107
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 25000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 44.545300013851374,
      "result_count": 10,
      "memory_ids": [
        25000,
        43703,
        95602,
        39503,
        69108,
        15503,
        32108,
        58906,
        96602,
        92107
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 33333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 16.89490000717342,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 33333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 18.737600010354072,
      "result_count": 10,
      "memory_ids": [
        33333,
        64023,
        92713,
        86813,
        633,
        28013,
        83023,
        37713,
        54533,
        94033
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 33333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 16.878900001756847,
      "result_count": 10,
      "memory_ids": [
        33333,
        64023,
        92713,
        86813,
        633,
        28013,
        83023,
        37713,
        54533,
        94033
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 41666,
      "user_id": "tenant-small-266",
      "kind": "warmup",
      "elapsed_ms": 7.775900012347847,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 41666,
      "user_id": "tenant-small-266",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 6.938899983651936,
      "result_count": 10,
      "memory_ids": [
        41666,
        97466,
        6266,
        4466,
        56066,
        81866,
        83666,
        82466,
        62666,
        65066
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 41666,
      "user_id": "tenant-small-266",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 9.981699986383319,
      "result_count": 10,
      "memory_ids": [
        41666,
        97466,
        6266,
        4466,
        56066,
        81866,
        83666,
        82466,
        62666,
        65066
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 50000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 44.04040001099929,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 50000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 36.326900008134544,
      "result_count": 10,
      "memory_ids": [
        50000,
        52507,
        84800,
        22009,
        93506,
        70406,
        39302,
        50108,
        15401,
        57905
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 50000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 40.2361000305973,
      "result_count": 10,
      "memory_ids": [
        50000,
        52507,
        84800,
        22009,
        93506,
        70406,
        39302,
        50108,
        15401,
        57905
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 58333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 16.974099969957024,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 58333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 17.316500016022474,
      "result_count": 10,
      "memory_ids": [
        58333,
        42723,
        57123,
        73913,
        3323,
        51533,
        29413,
        81223,
        89523,
        79513
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 58333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 17.30210002278909,
      "result_count": 10,
      "memory_ids": [
        58333,
        42723,
        57123,
        73913,
        3323,
        51533,
        29413,
        81223,
        89523,
        79513
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 66666,
      "user_id": "tenant-small-066",
      "kind": "warmup",
      "elapsed_ms": 8.088500006124377,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 66666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 8.840499969664961,
      "result_count": 10,
      "memory_ids": [
        66666,
        10266,
        91266,
        36066,
        79866,
        48666,
        67866,
        46266,
        74466,
        12666
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 66666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 10.077600018121302,
      "result_count": 10,
      "memory_ids": [
        66666,
        10266,
        91266,
        36066,
        79866,
        48666,
        67866,
        46266,
        74466,
        12666
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 75000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 45.47219997039065,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 75000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 38.81950001232326,
      "result_count": 10,
      "memory_ids": [
        75000,
        63108,
        89202,
        18206,
        20402,
        55306,
        36505,
        27802,
        96003,
        63105
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 75000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 41.8476999620907,
      "result_count": 10,
      "memory_ids": [
        75000,
        63108,
        89202,
        18206,
        20402,
        55306,
        36505,
        27802,
        96003,
        63105
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 83333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 18.322000047191978,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 83333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 18.88150000013411,
      "result_count": 10,
      "memory_ids": [
        83333,
        81223,
        62033,
        57533,
        63913,
        3813,
        82533,
        14913,
        76823,
        62213
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 83333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 19.970999972429127,
      "result_count": 10,
      "memory_ids": [
        83333,
        81223,
        62033,
        57533,
        63913,
        3813,
        82533,
        14913,
        76823,
        62213
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 91666,
      "user_id": "tenant-small-466",
      "kind": "warmup",
      "elapsed_ms": 8.88229999691248,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 91666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 11.201700021047145,
      "result_count": 10,
      "memory_ids": [
        91666,
        94066,
        62266,
        32266,
        88666,
        40666,
        79066,
        68866,
        86866,
        20266
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 91666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 8.70730000315234,
      "result_count": 10,
      "memory_ids": [
        91666,
        94066,
        62266,
        32266,
        88666,
        40666,
        79066,
        68866,
        86866,
        20266
      ]
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 20.31410002382472,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 17.526299983728677,
      "result_count": 10,
      "memory_ids": [
        0,
        54004,
        57608,
        30300,
        86808,
        51504,
        97600,
        40100,
        60104,
        39208
      ]
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 18.38809996843338,
      "result_count": 10,
      "memory_ids": [
        0,
        54004,
        57608,
        30300,
        86808,
        51504,
        97600,
        40100,
        60104,
        39208
      ]
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "warmup",
      "elapsed_ms": 15.32140001654625,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 11.698600021190941,
      "result_count": 10,
      "memory_ids": [
        32420,
        17420,
        7120,
        32720,
        95520,
        1820,
        69420,
        80120,
        66720,
        21320
      ]
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 11.768300028052181,
      "result_count": 10,
      "memory_ids": [
        32420,
        17420,
        7120,
        32720,
        95520,
        1820,
        69420,
        80120,
        66720,
        21320
      ]
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "warmup",
      "elapsed_ms": 9.115599968936294,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 9.323199978098273,
      "result_count": 10,
      "memory_ids": [
        40,
        81040,
        39640,
        16840,
        24640,
        32440,
        72040,
        51040,
        51640,
        69640
      ]
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 8.323299989569932,
      "result_count": 10,
      "memory_ids": [
        40,
        81040,
        39640,
        16840,
        24640,
        32440,
        72040,
        51040,
        51640,
        69640
      ]
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 7.336399983614683,
      "result_count": 0
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 6.88939995598048,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 7.543899992015213,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 16666,
      "user_id": "tenant-small-466",
      "kind": "warmup",
      "elapsed_ms": 9.182000008877367,
      "result_count": 0
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 16666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 7.982000010088086,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 16666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 8.465100021567196,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 25000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 23.418799974024296,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 25000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 18.27549998415634,
      "result_count": 10,
      "memory_ids": [
        25000,
        69108,
        32108,
        50108,
        5608,
        42508,
        87308,
        53804,
        23208,
        99008
      ]
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 25000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 20.183000015094876,
      "result_count": 10,
      "memory_ids": [
        25000,
        69108,
        32108,
        50108,
        5608,
        42508,
        87308,
        53804,
        23208,
        99008
      ]
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 33333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 10.628900025039911,
      "result_count": 0
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 33333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 6.7554000415839255,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 33333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 7.41260003997013,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 41666,
      "user_id": "tenant-small-266",
      "kind": "warmup",
      "elapsed_ms": 6.726599996909499,
      "result_count": 0
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 41666,
      "user_id": "tenant-small-266",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 7.27920001372695,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 41666,
      "user_id": "tenant-small-266",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 7.145400042645633,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 50000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 19.354699994437397,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 50000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 17.565099988132715,
      "result_count": 10,
      "memory_ids": [
        50000,
        84800,
        50108,
        47200,
        18300,
        46004,
        23804,
        69400,
        7108,
        4908
      ]
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 50000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 25.96800000173971,
      "result_count": 10,
      "memory_ids": [
        50000,
        84800,
        50108,
        47200,
        18300,
        46004,
        23804,
        69400,
        7108,
        4908
      ]
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 58333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 6.898500025272369,
      "result_count": 0
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 58333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 7.534800039138645,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 58333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 7.143099966924638,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 66666,
      "user_id": "tenant-small-066",
      "kind": "warmup",
      "elapsed_ms": 7.671799976378679,
      "result_count": 0
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 66666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 9.240299987141043,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 66666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 7.03320000320673,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 75000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 19.21659999061376,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 75000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 21.986300009302795,
      "result_count": 10,
      "memory_ids": [
        75000,
        63108,
        68800,
        82804,
        45308,
        93704,
        1400,
        18704,
        22600,
        46900
      ]
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 75000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 19.92429996607825,
      "result_count": 10,
      "memory_ids": [
        75000,
        63108,
        68800,
        82804,
        45308,
        93704,
        1400,
        18704,
        22600,
        46900
      ]
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 83333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 13.05740000680089,
      "result_count": 0
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 83333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 7.908800034783781,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 83333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 7.122900045942515,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 91666,
      "user_id": "tenant-small-466",
      "kind": "warmup",
      "elapsed_ms": 7.020500022917986,
      "result_count": 0
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 91666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 6.974399962928146,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 91666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 8.832299965433776,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 20.2104999916628,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 22.381899994798005,
      "result_count": 10,
      "memory_ids": [
        0,
        51504,
        97600,
        73408,
        15200,
        26800,
        75104,
        49904,
        55200,
        89904
      ]
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 20.262699981685728,
      "result_count": 10,
      "memory_ids": [
        0,
        51504,
        97600,
        73408,
        15200,
        26800,
        75104,
        49904,
        55200,
        89904
      ]
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "warmup",
      "elapsed_ms": 17.92159996693954,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 17.896800010930747,
      "result_count": 10,
      "memory_ids": [
        7120,
        32720,
        95520,
        66720,
        70720,
        37920,
        75520,
        9520,
        14320,
        68320
      ]
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 20.205299952067435,
      "result_count": 10,
      "memory_ids": [
        7120,
        32720,
        95520,
        66720,
        70720,
        37920,
        75520,
        9520,
        14320,
        68320
      ]
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "warmup",
      "elapsed_ms": 18.279300013091415,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 16.924800002016127,
      "result_count": 10,
      "memory_ids": [
        81040,
        24640,
        51040,
        53440,
        45040,
        42640,
        4240,
        57040,
        85840,
        69040
      ]
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 18.779000034555793,
      "result_count": 10,
      "memory_ids": [
        81040,
        24640,
        51040,
        53440,
        45040,
        42640,
        4240,
        57040,
        85840,
        69040
      ]
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 17.756099987309426,
      "result_count": 0
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 15.855900011956692,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 20.382800023071468,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 16666,
      "user_id": "tenant-small-466",
      "kind": "warmup",
      "elapsed_ms": 18.61190004274249,
      "result_count": 0
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 16666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 22.141899971757084,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 16666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 16.716099984478205,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 25000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 21.50239999173209,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 25000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 21.844300033990294,
      "result_count": 10,
      "memory_ids": [
        99008,
        76400,
        76208,
        59104,
        86800,
        93904,
        4000,
        55904,
        66704,
        93808
      ]
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 25000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 25.95599996857345,
      "result_count": 10,
      "memory_ids": [
        99008,
        76400,
        76208,
        59104,
        86800,
        93904,
        4000,
        55904,
        66704,
        93808
      ]
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 33333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 16.536700015421957,
      "result_count": 0
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 33333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 19.47300002211705,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 33333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 15.932800015434623,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 41666,
      "user_id": "tenant-small-266",
      "kind": "warmup",
      "elapsed_ms": 15.541600005235523,
      "result_count": 0
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 41666,
      "user_id": "tenant-small-266",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 16.186999971978366,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 41666,
      "user_id": "tenant-small-266",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 16.771399998106062,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 50000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 19.905699999071658,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 50000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 19.72440001554787,
      "result_count": 10,
      "memory_ids": [
        50000,
        84800,
        47200,
        50800,
        95600,
        304,
        28400,
        95200,
        17600,
        73408
      ]
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 50000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 20.580100012011826,
      "result_count": 10,
      "memory_ids": [
        50000,
        84800,
        47200,
        50800,
        95600,
        304,
        28400,
        95200,
        17600,
        73408
      ]
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 58333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 19.501800008583814,
      "result_count": 0
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 58333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 16.372399986721575,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 58333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 19.482399977277964,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 66666,
      "user_id": "tenant-small-066",
      "kind": "warmup",
      "elapsed_ms": 15.782899979967624,
      "result_count": 0
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 66666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 15.855900011956692,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 66666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 16.1390999564901,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 75000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 20.344900025520474,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 75000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 19.300499989185482,
      "result_count": 10,
      "memory_ids": [
        68800,
        18704,
        41808,
        34704,
        1008,
        85104,
        27600,
        14800,
        4000,
        67904
      ]
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 75000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 21.046700014267117,
      "result_count": 10,
      "memory_ids": [
        68800,
        18704,
        41808,
        34704,
        1008,
        85104,
        27600,
        14800,
        4000,
        67904
      ]
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 83333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 20.461500040255487,
      "result_count": 0
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 83333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 15.899399993941188,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 83333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 18.985899980179965,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 91666,
      "user_id": "tenant-small-466",
      "kind": "warmup",
      "elapsed_ms": 17.075300042051822,
      "result_count": 0
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 91666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 16.670499986503273,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 91666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 15.707399987149984,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "small_tenant",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "warmup",
      "elapsed_ms": 7.954199973028153,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "small_tenant",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 10.290000005625188,
      "result_count": 10,
      "memory_ids": [
        40,
        81040,
        39640,
        16840,
        24640,
        32440,
        72040,
        51040,
        51640,
        69640
      ]
    },
    {
      "index": "exact",
      "scenario": "small_tenant",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 8.794899971690029,
      "result_count": 10,
      "memory_ids": [
        40,
        81040,
        39640,
        16840,
        24640,
        32440,
        72040,
        51040,
        51640,
        69640
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 182.9942999756895,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 40.996800002176315,
      "result_count": 10,
      "memory_ids": [
        0,
        21806,
        54004,
        9309,
        57608,
        94005,
        83307,
        30300,
        86808,
        51504
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 43.3760000159964,
      "result_count": 10,
      "memory_ids": [
        0,
        21806,
        54004,
        9309,
        57608,
        94005,
        83307,
        30300,
        86808,
        51504
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "warmup",
      "elapsed_ms": 47.16209997422993,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 17.985999991651624,
      "result_count": 10,
      "memory_ids": [
        10,
        98430,
        58110,
        30210,
        88430,
        43010,
        74210,
        32420,
        99830,
        38210
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 18.708999967202544,
      "result_count": 10,
      "memory_ids": [
        10,
        98430,
        58110,
        30210,
        88430,
        43010,
        74210,
        32420,
        99830,
        38210
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "warmup",
      "elapsed_ms": 9.43929998902604,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 7.357200025580823,
      "result_count": 10,
      "memory_ids": [
        40,
        81040,
        39640,
        16840,
        24640,
        32440,
        72040,
        51040,
        51640,
        69640
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 6.959899968933314,
      "result_count": 10,
      "memory_ids": [
        40,
        81040,
        39640,
        16840,
        24640,
        32440,
        72040,
        51040,
        51640,
        69640
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 42.841099959332496,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 18.02390004741028,
      "result_count": 10,
      "memory_ids": [
        8333,
        36113,
        83033,
        30133,
        80633,
        5523,
        24613,
        84423,
        99833,
        19713
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 16.60410000476986,
      "result_count": 10,
      "memory_ids": [
        8333,
        36113,
        83033,
        30133,
        80633,
        5523,
        24613,
        84423,
        99833,
        19713
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 16666,
      "user_id": "tenant-small-466",
      "kind": "warmup",
      "elapsed_ms": 8.85559996822849,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 16666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 8.545199991203845,
      "result_count": 10,
      "memory_ids": [
        16666,
        40666,
        44866,
        82666,
        36466,
        56266,
        73666,
        6466,
        5866,
        35266
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 16666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 7.1429000236094,
      "result_count": 10,
      "memory_ids": [
        16666,
        40666,
        44866,
        82666,
        36466,
        56266,
        73666,
        6466,
        5866,
        35266
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 25000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 59.72370004747063,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 25000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 38.96170004736632,
      "result_count": 10,
      "memory_ids": [
        25000,
        43703,
        95602,
        39503,
        69108,
        15503,
        32108,
        58906,
        96602,
        92107
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 25000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 39.59850000683218,
      "result_count": 10,
      "memory_ids": [
        25000,
        43703,
        95602,
        39503,
        69108,
        15503,
        32108,
        58906,
        96602,
        92107
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 33333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 21.342799998819828,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 33333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 21.497700014151633,
      "result_count": 10,
      "memory_ids": [
        33333,
        64023,
        92713,
        86813,
        633,
        28013,
        83023,
        37713,
        54533,
        94033
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 33333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 20.25060000596568,
      "result_count": 10,
      "memory_ids": [
        33333,
        64023,
        92713,
        86813,
        633,
        28013,
        83023,
        37713,
        54533,
        94033
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 41666,
      "user_id": "tenant-small-266",
      "kind": "warmup",
      "elapsed_ms": 9.233699995093048,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 41666,
      "user_id": "tenant-small-266",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 7.785700028762221,
      "result_count": 10,
      "memory_ids": [
        41666,
        97466,
        6266,
        4466,
        56066,
        81866,
        83666,
        82466,
        62666,
        65066
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 41666,
      "user_id": "tenant-small-266",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 8.883300004526973,
      "result_count": 10,
      "memory_ids": [
        41666,
        97466,
        6266,
        4466,
        56066,
        81866,
        83666,
        82466,
        62666,
        65066
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 50000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 40.18729995004833,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 50000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 38.02340000402182,
      "result_count": 10,
      "memory_ids": [
        50000,
        52507,
        84800,
        22009,
        93506,
        70406,
        39302,
        50108,
        15401,
        57905
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 50000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 37.78499999316409,
      "result_count": 10,
      "memory_ids": [
        50000,
        52507,
        84800,
        22009,
        93506,
        70406,
        39302,
        50108,
        15401,
        57905
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 58333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 18.772600044030696,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 58333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 18.47730000736192,
      "result_count": 10,
      "memory_ids": [
        58333,
        42723,
        57123,
        73913,
        3323,
        51533,
        29413,
        81223,
        89523,
        79513
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 58333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 19.54810001188889,
      "result_count": 10,
      "memory_ids": [
        58333,
        42723,
        57123,
        73913,
        3323,
        51533,
        29413,
        81223,
        89523,
        79513
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 66666,
      "user_id": "tenant-small-066",
      "kind": "warmup",
      "elapsed_ms": 9.698399982880801,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 66666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 9.44809999782592,
      "result_count": 10,
      "memory_ids": [
        66666,
        10266,
        91266,
        36066,
        79866,
        48666,
        67866,
        46266,
        74466,
        12666
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 66666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 7.9821000108495355,
      "result_count": 10,
      "memory_ids": [
        66666,
        10266,
        91266,
        36066,
        79866,
        48666,
        67866,
        46266,
        74466,
        12666
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 75000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 45.54189997725189,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 75000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 40.38399999262765,
      "result_count": 10,
      "memory_ids": [
        75000,
        63108,
        89202,
        18206,
        20402,
        55306,
        36505,
        27802,
        96003,
        63105
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 75000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 41.8111999752,
      "result_count": 10,
      "memory_ids": [
        75000,
        63108,
        89202,
        18206,
        20402,
        55306,
        36505,
        27802,
        96003,
        63105
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 83333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 21.13639999879524,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 83333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 19.001000036951154,
      "result_count": 10,
      "memory_ids": [
        83333,
        81223,
        62033,
        57533,
        63913,
        3813,
        82533,
        14913,
        76823,
        62213
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 83333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 18.142700020689517,
      "result_count": 10,
      "memory_ids": [
        83333,
        81223,
        62033,
        57533,
        63913,
        3813,
        82533,
        14913,
        76823,
        62213
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 91666,
      "user_id": "tenant-small-466",
      "kind": "warmup",
      "elapsed_ms": 6.827100005466491,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 91666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 8.110499999020249,
      "result_count": 10,
      "memory_ids": [
        91666,
        94066,
        62266,
        32266,
        88666,
        40666,
        79066,
        68866,
        86866,
        20266
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 91666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 6.780299998354167,
      "result_count": 10,
      "memory_ids": [
        91666,
        94066,
        62266,
        32266,
        88666,
        40666,
        79066,
        68866,
        86866,
        20266
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 17.493000021204352,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 17.26209995104,
      "result_count": 10,
      "memory_ids": [
        0,
        54004,
        57608,
        30300,
        86808,
        51504,
        97600,
        40100,
        60104,
        39208
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 17.49769999878481,
      "result_count": 10,
      "memory_ids": [
        0,
        54004,
        57608,
        30300,
        86808,
        51504,
        97600,
        40100,
        60104,
        39208
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "warmup",
      "elapsed_ms": 15.004100045189261,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 11.804299952927977,
      "result_count": 10,
      "memory_ids": [
        32420,
        17420,
        7120,
        32720,
        95520,
        1820,
        69420,
        80120,
        66720,
        21320
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 13.09600000968203,
      "result_count": 10,
      "memory_ids": [
        32420,
        17420,
        7120,
        32720,
        95520,
        1820,
        69420,
        80120,
        66720,
        21320
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "warmup",
      "elapsed_ms": 8.621099987067282,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 7.3167000082321465,
      "result_count": 10,
      "memory_ids": [
        40,
        81040,
        39640,
        16840,
        24640,
        32440,
        72040,
        51040,
        51640,
        69640
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 7.8010999714024365,
      "result_count": 10,
      "memory_ids": [
        40,
        81040,
        39640,
        16840,
        24640,
        32440,
        72040,
        51040,
        51640,
        69640
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 7.813900010660291,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 6.933800003025681,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 6.486400030553341,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 16666,
      "user_id": "tenant-small-466",
      "kind": "warmup",
      "elapsed_ms": 6.527399993501604,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 16666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 6.991500034928322,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 16666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 6.532100029289722,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 25000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 17.67420000396669,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 25000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 18.236399977467954,
      "result_count": 10,
      "memory_ids": [
        25000,
        69108,
        32108,
        50108,
        5608,
        42508,
        87308,
        53804,
        23208,
        99008
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 25000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 17.626999993808568,
      "result_count": 10,
      "memory_ids": [
        25000,
        69108,
        32108,
        50108,
        5608,
        42508,
        87308,
        53804,
        23208,
        99008
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 33333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 6.853100028820336,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 33333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 7.441799971275032,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 33333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 7.5242999591864645,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 41666,
      "user_id": "tenant-small-266",
      "kind": "warmup",
      "elapsed_ms": 7.32049997895956,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 41666,
      "user_id": "tenant-small-266",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 7.310600019991398,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 41666,
      "user_id": "tenant-small-266",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 6.93390000378713,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 50000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 17.13619998190552,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 50000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 19.169999985024333,
      "result_count": 10,
      "memory_ids": [
        50000,
        84800,
        50108,
        47200,
        18300,
        46004,
        23804,
        69400,
        7108,
        4908
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 50000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 18.821600009687245,
      "result_count": 10,
      "memory_ids": [
        50000,
        84800,
        50108,
        47200,
        18300,
        46004,
        23804,
        69400,
        7108,
        4908
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 58333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 7.563300023321062,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 58333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 6.674100004602224,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 58333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 7.164600014220923,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 66666,
      "user_id": "tenant-small-066",
      "kind": "warmup",
      "elapsed_ms": 7.033400004729629,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 66666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 7.823500025551766,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 66666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 6.618999992497265,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 75000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 16.920900030527264,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 75000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 19.58530000410974,
      "result_count": 10,
      "memory_ids": [
        75000,
        63108,
        68800,
        82804,
        45308,
        93704,
        1400,
        18704,
        22600,
        46900
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 75000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 18.467199988663197,
      "result_count": 10,
      "memory_ids": [
        75000,
        63108,
        68800,
        82804,
        45308,
        93704,
        1400,
        18704,
        22600,
        46900
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 83333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 10.907799995038658,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 83333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 9.463900001719594,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 83333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 7.083400036208332,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 91666,
      "user_id": "tenant-small-466",
      "kind": "warmup",
      "elapsed_ms": 6.911899952683598,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 91666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 8.719499979633838,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 91666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 7.26580002810806,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 21.556399995461106,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 24.014600028749555,
      "result_count": 10,
      "memory_ids": [
        0,
        51504,
        97600,
        73408,
        15200,
        26800,
        75104,
        49904,
        55200,
        89904
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 21.063300024252385,
      "result_count": 10,
      "memory_ids": [
        0,
        51504,
        97600,
        73408,
        15200,
        26800,
        75104,
        49904,
        55200,
        89904
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "warmup",
      "elapsed_ms": 17.466099990997463,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 17.2500999760814,
      "result_count": 10,
      "memory_ids": [
        7120,
        32720,
        95520,
        66720,
        70720,
        37920,
        75520,
        9520,
        14320,
        68320
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 17.58210000116378,
      "result_count": 10,
      "memory_ids": [
        7120,
        32720,
        95520,
        66720,
        70720,
        37920,
        75520,
        9520,
        14320,
        68320
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "warmup",
      "elapsed_ms": 17.279700026847422,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 16.41010004095733,
      "result_count": 10,
      "memory_ids": [
        81040,
        24640,
        51040,
        53440,
        45040,
        42640,
        4240,
        57040,
        85840,
        69040
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 16.600899980403483,
      "result_count": 10,
      "memory_ids": [
        81040,
        24640,
        51040,
        53440,
        45040,
        42640,
        4240,
        57040,
        85840,
        69040
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 16.939599998295307,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 15.984700003173202,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 16.042299976106733,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 16666,
      "user_id": "tenant-small-466",
      "kind": "warmup",
      "elapsed_ms": 18.150100018829107,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 16666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 16.9778999988921,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 16666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 18.141100008506328,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 25000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 19.429399981163442,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 25000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 22.904900019057095,
      "result_count": 10,
      "memory_ids": [
        99008,
        76400,
        76208,
        59104,
        86800,
        93904,
        4000,
        55904,
        66704,
        93808
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 25000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 25.00800002599135,
      "result_count": 10,
      "memory_ids": [
        99008,
        76400,
        76208,
        59104,
        86800,
        93904,
        4000,
        55904,
        66704,
        93808
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 33333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 15.620100020896643,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 33333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 15.652000030968338,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 33333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 18.308600003365427,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 41666,
      "user_id": "tenant-small-266",
      "kind": "warmup",
      "elapsed_ms": 15.138000017032027,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 41666,
      "user_id": "tenant-small-266",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 16.007600002922118,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 41666,
      "user_id": "tenant-small-266",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 16.340199974365532,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 50000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 19.21370002673939,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 50000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 22.530300018843263,
      "result_count": 10,
      "memory_ids": [
        50000,
        84800,
        47200,
        50800,
        95600,
        304,
        28400,
        95200,
        17600,
        73408
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 50000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 19.89039999898523,
      "result_count": 10,
      "memory_ids": [
        50000,
        84800,
        47200,
        50800,
        95600,
        304,
        28400,
        95200,
        17600,
        73408
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 58333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 15.884899999946356,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 58333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 16.18769997730851,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 58333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 15.953800000716,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 66666,
      "user_id": "tenant-small-066",
      "kind": "warmup",
      "elapsed_ms": 15.480600006412715,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 66666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 16.418500046711415,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 66666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 15.126699989195913,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 75000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 19.28020000923425,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 75000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 19.89509997656569,
      "result_count": 10,
      "memory_ids": [
        68800,
        18704,
        41808,
        34704,
        1008,
        85104,
        27600,
        14800,
        4000,
        67904
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 75000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 20.092700025998056,
      "result_count": 10,
      "memory_ids": [
        68800,
        18704,
        41808,
        34704,
        1008,
        85104,
        27600,
        14800,
        4000,
        67904
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 83333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 15.97459998447448,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 83333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 16.99249999364838,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 83333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 15.79979999223724,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 91666,
      "user_id": "tenant-small-466",
      "kind": "warmup",
      "elapsed_ms": 15.574799966998398,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 91666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 16.323799965903163,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 91666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 15.381099947262555,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "small_tenant",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "warmup",
      "elapsed_ms": 6.730399967636913,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "small_tenant",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 7.109500002115965,
      "result_count": 10,
      "memory_ids": [
        40,
        81040,
        39640,
        16840,
        24640,
        32440,
        72040,
        51040,
        51640,
        69640
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "small_tenant",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 7.015000039245933,
      "result_count": 10,
      "memory_ids": [
        40,
        81040,
        39640,
        16840,
        24640,
        32440,
        72040,
        51040,
        51640,
        69640
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 111.37079994659871,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 37.18650003429502,
      "result_count": 10,
      "memory_ids": [
        0,
        21806,
        54004,
        9309,
        57608,
        94005,
        83307,
        30300,
        86808,
        51504
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 37.57210000185296,
      "result_count": 10,
      "memory_ids": [
        0,
        21806,
        54004,
        9309,
        57608,
        94005,
        83307,
        30300,
        86808,
        51504
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "warmup",
      "elapsed_ms": 36.36800003005192,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 16.65200002025813,
      "result_count": 10,
      "memory_ids": [
        10,
        98430,
        58110,
        30210,
        88430,
        43010,
        74210,
        32420,
        99830,
        38210
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 16.304699995089322,
      "result_count": 10,
      "memory_ids": [
        10,
        98430,
        58110,
        30210,
        88430,
        43010,
        74210,
        32420,
        99830,
        38210
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "warmup",
      "elapsed_ms": 7.453199999872595,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 6.596199993509799,
      "result_count": 10,
      "memory_ids": [
        40,
        81040,
        39640,
        16840,
        24640,
        32440,
        72040,
        51040,
        51640,
        69640
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 6.291800003964454,
      "result_count": 10,
      "memory_ids": [
        40,
        81040,
        39640,
        16840,
        24640,
        32440,
        72040,
        51040,
        51640,
        69640
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 25.930400006473064,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 18.752100004348904,
      "result_count": 10,
      "memory_ids": [
        8333,
        36113,
        83033,
        30133,
        80633,
        5523,
        24613,
        84423,
        99833,
        19713
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 19.295499951113015,
      "result_count": 10,
      "memory_ids": [
        8333,
        36113,
        83033,
        30133,
        80633,
        5523,
        24613,
        84423,
        99833,
        19713
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 16666,
      "user_id": "tenant-small-466",
      "kind": "warmup",
      "elapsed_ms": 7.225700013805181,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 16666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 7.623000012245029,
      "result_count": 10,
      "memory_ids": [
        16666,
        40666,
        44866,
        82666,
        36466,
        56266,
        73666,
        6466,
        5866,
        35266
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 16666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 6.419299985282123,
      "result_count": 10,
      "memory_ids": [
        16666,
        40666,
        44866,
        82666,
        36466,
        56266,
        73666,
        6466,
        5866,
        35266
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 25000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 65.2979000005871,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 25000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 39.11899996455759,
      "result_count": 10,
      "memory_ids": [
        25000,
        43703,
        95602,
        39503,
        69108,
        15503,
        32108,
        58906,
        96602,
        92107
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 25000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 37.683799979276955,
      "result_count": 10,
      "memory_ids": [
        25000,
        43703,
        95602,
        39503,
        69108,
        15503,
        32108,
        58906,
        96602,
        92107
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 33333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 16.717899998184294,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 33333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 16.828199964948,
      "result_count": 10,
      "memory_ids": [
        33333,
        64023,
        92713,
        86813,
        633,
        28013,
        83023,
        37713,
        54533,
        94033
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 33333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 16.21309999609366,
      "result_count": 10,
      "memory_ids": [
        33333,
        64023,
        92713,
        86813,
        633,
        28013,
        83023,
        37713,
        54533,
        94033
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 41666,
      "user_id": "tenant-small-266",
      "kind": "warmup",
      "elapsed_ms": 8.475499984342605,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 41666,
      "user_id": "tenant-small-266",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 6.198599992785603,
      "result_count": 10,
      "memory_ids": [
        41666,
        97466,
        6266,
        4466,
        56066,
        81866,
        83666,
        82466,
        62666,
        65066
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 41666,
      "user_id": "tenant-small-266",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 6.9679999724030495,
      "result_count": 10,
      "memory_ids": [
        41666,
        97466,
        6266,
        4466,
        56066,
        81866,
        83666,
        82466,
        62666,
        65066
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 50000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 39.76770001463592,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 50000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 41.586600011214614,
      "result_count": 10,
      "memory_ids": [
        50000,
        52507,
        84800,
        22009,
        93506,
        70406,
        39302,
        50108,
        15401,
        57905
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 50000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 37.94230002677068,
      "result_count": 10,
      "memory_ids": [
        50000,
        52507,
        84800,
        22009,
        93506,
        70406,
        39302,
        50108,
        15401,
        57905
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 58333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 17.333800031337887,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 58333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 16.602099989540875,
      "result_count": 10,
      "memory_ids": [
        58333,
        42723,
        57123,
        73913,
        3323,
        51533,
        29413,
        81223,
        89523,
        79513
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 58333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 22.91459997650236,
      "result_count": 10,
      "memory_ids": [
        58333,
        42723,
        57123,
        73913,
        3323,
        51533,
        29413,
        81223,
        89523,
        79513
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 66666,
      "user_id": "tenant-small-066",
      "kind": "warmup",
      "elapsed_ms": 7.37690000096336,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 66666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 7.635700050741434,
      "result_count": 10,
      "memory_ids": [
        66666,
        10266,
        91266,
        36066,
        79866,
        48666,
        67866,
        46266,
        74466,
        12666
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 66666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 7.1696999948471785,
      "result_count": 10,
      "memory_ids": [
        66666,
        10266,
        91266,
        36066,
        79866,
        48666,
        67866,
        46266,
        74466,
        12666
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 75000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 37.19299996737391,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 75000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 42.134599993005395,
      "result_count": 10,
      "memory_ids": [
        75000,
        63108,
        89202,
        18206,
        20402,
        55306,
        36505,
        27802,
        96003,
        63105
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 75000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 38.261699955910444,
      "result_count": 10,
      "memory_ids": [
        75000,
        63108,
        89202,
        18206,
        20402,
        55306,
        36505,
        27802,
        96003,
        63105
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 83333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 16.26350003061816,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 83333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 19.03399999719113,
      "result_count": 10,
      "memory_ids": [
        83333,
        81223,
        62033,
        57533,
        63913,
        3813,
        82533,
        14913,
        76823,
        62213
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 83333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 16.292699961923063,
      "result_count": 10,
      "memory_ids": [
        83333,
        81223,
        62033,
        57533,
        63913,
        3813,
        82533,
        14913,
        76823,
        62213
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 91666,
      "user_id": "tenant-small-466",
      "kind": "warmup",
      "elapsed_ms": 6.760400021448731,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 91666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 6.216000008862466,
      "result_count": 10,
      "memory_ids": [
        91666,
        94066,
        62266,
        32266,
        88666,
        40666,
        79066,
        68866,
        86866,
        20266
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 91666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 7.507200003601611,
      "result_count": 10,
      "memory_ids": [
        91666,
        94066,
        62266,
        32266,
        88666,
        40666,
        79066,
        68866,
        86866,
        20266
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 18.424499954562634,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 20.91269998345524,
      "result_count": 10,
      "memory_ids": [
        0,
        54004,
        57608,
        30300,
        86808,
        51504,
        97600,
        40100,
        60104,
        39208
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 21.678099990822375,
      "result_count": 10,
      "memory_ids": [
        0,
        54004,
        57608,
        30300,
        86808,
        51504,
        97600,
        40100,
        60104,
        39208
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "warmup",
      "elapsed_ms": 14.36999998986721,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 10.374400008004159,
      "result_count": 10,
      "memory_ids": [
        32420,
        17420,
        7120,
        32720,
        95520,
        1820,
        69420,
        80120,
        66720,
        21320
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 12.302999966777861,
      "result_count": 10,
      "memory_ids": [
        32420,
        17420,
        7120,
        32720,
        95520,
        1820,
        69420,
        80120,
        66720,
        21320
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "warmup",
      "elapsed_ms": 9.553499985486269,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 8.86000000173226,
      "result_count": 10,
      "memory_ids": [
        40,
        81040,
        39640,
        16840,
        24640,
        32440,
        72040,
        51040,
        51640,
        69640
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 9.936599992215633,
      "result_count": 10,
      "memory_ids": [
        40,
        81040,
        39640,
        16840,
        24640,
        32440,
        72040,
        51040,
        51640,
        69640
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 7.681299990508705,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 7.948000042233616,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 6.202300020959228,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 16666,
      "user_id": "tenant-small-466",
      "kind": "warmup",
      "elapsed_ms": 9.045599959790707,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 16666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 5.932700005359948,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 16666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 6.849000055808574,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 25000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 20.146199967712164,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 25000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 23.123100050725043,
      "result_count": 10,
      "memory_ids": [
        25000,
        69108,
        32108,
        50108,
        5608,
        42508,
        87308,
        53804,
        23208,
        99008
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 25000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 19.322399981319904,
      "result_count": 10,
      "memory_ids": [
        25000,
        69108,
        32108,
        50108,
        5608,
        42508,
        87308,
        53804,
        23208,
        99008
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 33333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 6.282099988311529,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 33333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 8.757600036915392,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 33333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 5.766599962953478,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 41666,
      "user_id": "tenant-small-266",
      "kind": "warmup",
      "elapsed_ms": 8.26450000749901,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 41666,
      "user_id": "tenant-small-266",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 5.863200000021607,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 41666,
      "user_id": "tenant-small-266",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 11.183700000401586,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 50000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 20.556100003886968,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 50000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 21.80779998889193,
      "result_count": 10,
      "memory_ids": [
        50000,
        84800,
        50108,
        47200,
        18300,
        46004,
        23804,
        69400,
        7108,
        4908
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 50000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 17.671900044661015,
      "result_count": 10,
      "memory_ids": [
        50000,
        84800,
        50108,
        47200,
        18300,
        46004,
        23804,
        69400,
        7108,
        4908
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 58333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 8.71189997997135,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 58333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 6.476700014900416,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 58333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 7.951900013722479,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 66666,
      "user_id": "tenant-small-066",
      "kind": "warmup",
      "elapsed_ms": 9.987099969293922,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 66666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 6.247800018172711,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 66666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 6.378700025379658,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 75000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 18.48299999255687,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 75000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 18.98960000835359,
      "result_count": 10,
      "memory_ids": [
        75000,
        63108,
        68800,
        82804,
        45308,
        93704,
        1400,
        18704,
        22600,
        46900
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 75000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 21.989000029861927,
      "result_count": 10,
      "memory_ids": [
        75000,
        63108,
        68800,
        82804,
        45308,
        93704,
        1400,
        18704,
        22600,
        46900
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 83333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 7.561800011899322,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 83333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 6.7903000162914395,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 83333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 6.120899983216077,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 91666,
      "user_id": "tenant-small-466",
      "kind": "warmup",
      "elapsed_ms": 7.581099984236062,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 91666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 7.282499980647117,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 91666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 9.573500021360815,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 19.49919998878613,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 20.635199965909123,
      "result_count": 10,
      "memory_ids": [
        0,
        51504,
        97600,
        73408,
        15200,
        26800,
        75104,
        49904,
        55200,
        89904
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 23.247100005391985,
      "result_count": 10,
      "memory_ids": [
        0,
        51504,
        97600,
        73408,
        15200,
        26800,
        75104,
        49904,
        55200,
        89904
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "warmup",
      "elapsed_ms": 15.867499983869493,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 16.07420004438609,
      "result_count": 10,
      "memory_ids": [
        7120,
        32720,
        95520,
        66720,
        70720,
        37920,
        75520,
        9520,
        14320,
        68320
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 16.602400050032884,
      "result_count": 10,
      "memory_ids": [
        7120,
        32720,
        95520,
        66720,
        70720,
        37920,
        75520,
        9520,
        14320,
        68320
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "warmup",
      "elapsed_ms": 16.753299976699054,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 17.28440000442788,
      "result_count": 10,
      "memory_ids": [
        81040,
        24640,
        51040,
        53440,
        45040,
        42640,
        4240,
        57040,
        85840,
        69040
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 26.020599994808435,
      "result_count": 10,
      "memory_ids": [
        81040,
        24640,
        51040,
        53440,
        45040,
        42640,
        4240,
        57040,
        85840,
        69040
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 16.170900024008006,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 17.094200011342764,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 17.47389999218285,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 16666,
      "user_id": "tenant-small-466",
      "kind": "warmup",
      "elapsed_ms": 18.741599982604384,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 16666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 15.664400008972734,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 16666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 20.19730000756681,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 25000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 21.01059997221455,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 25000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 19.59989999886602,
      "result_count": 10,
      "memory_ids": [
        99008,
        76400,
        76208,
        59104,
        86800,
        93904,
        4000,
        55904,
        66704,
        93808
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 25000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 18.720699998084456,
      "result_count": 10,
      "memory_ids": [
        99008,
        76400,
        76208,
        59104,
        86800,
        93904,
        4000,
        55904,
        66704,
        93808
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 33333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 17.5186000415124,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 33333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 18.456999969203025,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 33333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 14.879099966492504,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 41666,
      "user_id": "tenant-small-266",
      "kind": "warmup",
      "elapsed_ms": 15.215699968393892,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 41666,
      "user_id": "tenant-small-266",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 14.928899996448308,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 41666,
      "user_id": "tenant-small-266",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 15.716599998995662,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 50000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 19.08759999787435,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 50000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 20.405299961566925,
      "result_count": 10,
      "memory_ids": [
        50000,
        84800,
        47200,
        50800,
        95600,
        304,
        28400,
        95200,
        17600,
        73408
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 50000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 19.402500009164214,
      "result_count": 10,
      "memory_ids": [
        50000,
        84800,
        47200,
        50800,
        95600,
        304,
        28400,
        95200,
        17600,
        73408
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 58333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 15.011799987405539,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 58333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 17.52759999362752,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 58333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 15.393300040159374,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 66666,
      "user_id": "tenant-small-066",
      "kind": "warmup",
      "elapsed_ms": 15.364899998530746,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 66666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 17.9762999759987,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 66666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 20.055599976330996,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 75000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 29.413999989628792,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 75000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 29.557000030763447,
      "result_count": 10,
      "memory_ids": [
        68800,
        18704,
        41808,
        34704,
        1008,
        85104,
        27600,
        14800,
        4000,
        67904
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 75000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 25.789899984374642,
      "result_count": 10,
      "memory_ids": [
        68800,
        18704,
        41808,
        34704,
        1008,
        85104,
        27600,
        14800,
        4000,
        67904
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 83333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 17.787499993573874,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 83333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 22.87169999908656,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 83333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 19.37509997515008,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 91666,
      "user_id": "tenant-small-466",
      "kind": "warmup",
      "elapsed_ms": 14.545600046403706,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 91666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 15.379299991764128,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 91666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 17.82519998960197,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "small_tenant",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "warmup",
      "elapsed_ms": 7.657500042114407,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "small_tenant",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 6.253500003367662,
      "result_count": 10,
      "memory_ids": [
        40,
        81040,
        39640,
        16840,
        24640,
        32440,
        72040,
        51040,
        51640,
        69640
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "small_tenant",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 6.919600011315197,
      "result_count": 10,
      "memory_ids": [
        40,
        81040,
        39640,
        16840,
        24640,
        32440,
        72040,
        51040,
        51640,
        69640
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 43.545099964831024,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 38.13460003584623,
      "result_count": 10,
      "memory_ids": [
        0,
        21806,
        98005,
        87207,
        84207,
        56501,
        6700,
        35309,
        49502,
        43404
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 38.71549997711554,
      "result_count": 10,
      "memory_ids": [
        0,
        21806,
        98005,
        87207,
        84207,
        56501,
        6700,
        35309,
        49502,
        43404
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "warmup",
      "elapsed_ms": 38.28450001310557,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 34.682199999224395,
      "result_count": 10,
      "memory_ids": [
        10,
        74210,
        62210,
        7410,
        60010,
        8130,
        73330,
        56910,
        77930,
        98110
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 36.32700000889599,
      "result_count": 10,
      "memory_ids": [
        10,
        74210,
        62210,
        7410,
        60010,
        8130,
        73330,
        56910,
        77930,
        98110
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "warmup",
      "elapsed_ms": 16.25919999787584,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 6.9494000053964555,
      "result_count": 10,
      "memory_ids": [
        40,
        81040,
        39640,
        16840,
        24640,
        32440,
        72040,
        51040,
        51640,
        69640
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 7.74869997985661,
      "result_count": 10,
      "memory_ids": [
        40,
        81040,
        39640,
        16840,
        24640,
        32440,
        72040,
        51040,
        51640,
        69640
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 43.53580001043156,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 43.48349996143952,
      "result_count": 10,
      "memory_ids": [
        8333,
        99833,
        41513,
        30333,
        25833,
        78323,
        67023,
        39233,
        93033,
        28733
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 36.292700038757175,
      "result_count": 10,
      "memory_ids": [
        8333,
        99833,
        41513,
        30333,
        25833,
        78323,
        67023,
        39233,
        93033,
        28733
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 16666,
      "user_id": "tenant-small-466",
      "kind": "warmup",
      "elapsed_ms": 8.192699984647334,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 16666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 6.018800020683557,
      "result_count": 10,
      "memory_ids": [
        16666,
        40666,
        44866,
        82666,
        36466,
        56266,
        73666,
        6466,
        5866,
        35266
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 16666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 6.366100045852363,
      "result_count": 10,
      "memory_ids": [
        16666,
        40666,
        44866,
        82666,
        36466,
        56266,
        73666,
        6466,
        5866,
        35266
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 25000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 39.47289998177439,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 25000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 43.68679999606684,
      "result_count": 10,
      "memory_ids": [
        25000,
        39503,
        69108,
        32108,
        75807,
        59803,
        34405,
        61001,
        18906,
        94406
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 25000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 44.75749999983236,
      "result_count": 10,
      "memory_ids": [
        25000,
        39503,
        69108,
        32108,
        75807,
        59803,
        34405,
        61001,
        18906,
        94406
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 33333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 45.275500044226646,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 33333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 49.07950002234429,
      "result_count": 10,
      "memory_ids": [
        33333,
        86813,
        28013,
        94033,
        15833,
        8813,
        15133,
        47113,
        14813,
        54423
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 33333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 44.27440004656091,
      "result_count": 10,
      "memory_ids": [
        33333,
        86813,
        28013,
        94033,
        15833,
        8813,
        15133,
        47113,
        14813,
        54423
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 41666,
      "user_id": "tenant-small-266",
      "kind": "warmup",
      "elapsed_ms": 8.887100033462048,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 41666,
      "user_id": "tenant-small-266",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 7.410500023979694,
      "result_count": 10,
      "memory_ids": [
        41666,
        97466,
        6266,
        4466,
        56066,
        81866,
        83666,
        82466,
        62666,
        65066
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 41666,
      "user_id": "tenant-small-266",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 6.300300010479987,
      "result_count": 10,
      "memory_ids": [
        41666,
        97466,
        6266,
        4466,
        56066,
        81866,
        83666,
        82466,
        62666,
        65066
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 50000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 36.24149999814108,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 50000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 40.94310000073165,
      "result_count": 10,
      "memory_ids": [
        50000,
        84800,
        93506,
        70406,
        1807,
        19403,
        39905,
        20807,
        806,
        79206
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 50000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 42.362699983641505,
      "result_count": 10,
      "memory_ids": [
        50000,
        84800,
        93506,
        70406,
        1807,
        19403,
        39905,
        20807,
        806,
        79206
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 58333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 45.746799965854734,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 58333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 39.11249997327104,
      "result_count": 10,
      "memory_ids": [
        58333,
        45013,
        31923,
        57533,
        52223,
        58823,
        53623,
        25313,
        84233,
        94613
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 58333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 37.8892999724485,
      "result_count": 10,
      "memory_ids": [
        58333,
        45013,
        31923,
        57533,
        52223,
        58823,
        53623,
        25313,
        84233,
        94613
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 66666,
      "user_id": "tenant-small-066",
      "kind": "warmup",
      "elapsed_ms": 12.04529998358339,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 66666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 6.514100008644164,
      "result_count": 10,
      "memory_ids": [
        66666,
        10266,
        91266,
        36066,
        79866,
        48666,
        67866,
        46266,
        74466,
        12666
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 66666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 5.973399966023862,
      "result_count": 10,
      "memory_ids": [
        66666,
        10266,
        91266,
        36066,
        79866,
        48666,
        67866,
        46266,
        74466,
        12666
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 75000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 38.5351000004448,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 75000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 42.13279997929931,
      "result_count": 10,
      "memory_ids": [
        75000,
        18206,
        20402,
        55306,
        90006,
        64705,
        77605,
        82804,
        53206,
        49509
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 75000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 41.89729999052361,
      "result_count": 10,
      "memory_ids": [
        75000,
        18206,
        20402,
        55306,
        90006,
        64705,
        77605,
        82804,
        53206,
        49509
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 83333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 55.59559998800978,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 83333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 39.56900001503527,
      "result_count": 10,
      "memory_ids": [
        83333,
        63913,
        14913,
        62213,
        7333,
        39613,
        57623,
        94223,
        90533,
        28813
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 83333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 35.6988999992609,
      "result_count": 10,
      "memory_ids": [
        83333,
        63913,
        14913,
        62213,
        7333,
        39613,
        57623,
        94223,
        90533,
        28813
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 91666,
      "user_id": "tenant-small-466",
      "kind": "warmup",
      "elapsed_ms": 6.435599992983043,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 91666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 5.985800002235919,
      "result_count": 10,
      "memory_ids": [
        91666,
        94066,
        62266,
        32266,
        88666,
        40666,
        79066,
        68866,
        86866,
        20266
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "query_id": 91666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 6.3452000031247735,
      "result_count": 10,
      "memory_ids": [
        91666,
        94066,
        62266,
        32266,
        88666,
        40666,
        79066,
        68866,
        86866,
        20266
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 55.300100008025765,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 44.48340000817552,
      "result_count": 10,
      "memory_ids": [
        0,
        6700,
        43404,
        73408,
        99304,
        96004,
        45108,
        69804,
        1400,
        65208
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 34.1988000436686,
      "result_count": 10,
      "memory_ids": [
        0,
        6700,
        43404,
        73408,
        99304,
        96004,
        45108,
        69804,
        1400,
        65208
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "warmup",
      "elapsed_ms": 30.690699990373105,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 14.103699999395758,
      "result_count": 10,
      "memory_ids": [
        32420,
        17420,
        7120,
        32720,
        95520,
        1820,
        69420,
        80120,
        66720,
        21320
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 10.678799997549504,
      "result_count": 10,
      "memory_ids": [
        32420,
        17420,
        7120,
        32720,
        95520,
        1820,
        69420,
        80120,
        66720,
        21320
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "warmup",
      "elapsed_ms": 8.894900034647435,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 23.11309997458011,
      "result_count": 10,
      "memory_ids": [
        40,
        81040,
        39640,
        16840,
        24640,
        32440,
        72040,
        51040,
        51640,
        69640
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 7.340800017118454,
      "result_count": 10,
      "memory_ids": [
        40,
        81040,
        39640,
        16840,
        24640,
        32440,
        72040,
        51040,
        51640,
        69640
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 6.363200023770332,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 6.059300038032234,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 10.451699956320226,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 16666,
      "user_id": "tenant-small-466",
      "kind": "warmup",
      "elapsed_ms": 6.910399999469519,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 16666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 10.20830002380535,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 16666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 5.814999982248992,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 25000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 35.37649998907,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 25000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 43.12350001418963,
      "result_count": 10,
      "memory_ids": [
        25000,
        69108,
        32108,
        86800,
        55904,
        44804,
        27204,
        24408,
        16400,
        40308
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 25000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 36.85969999060035,
      "result_count": 10,
      "memory_ids": [
        25000,
        69108,
        32108,
        86800,
        55904,
        44804,
        27204,
        24408,
        16400,
        40308
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 33333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 6.24489999609068,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 33333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 9.382700023707002,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 33333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 5.759399966336787,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 41666,
      "user_id": "tenant-small-266",
      "kind": "warmup",
      "elapsed_ms": 5.699100031051785,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 41666,
      "user_id": "tenant-small-266",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 5.815700045786798,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 41666,
      "user_id": "tenant-small-266",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 8.139599987771362,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 50000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 34.82199995778501,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 50000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 34.21469999011606,
      "result_count": 10,
      "memory_ids": [
        50000,
        84800,
        43304,
        18008,
        17600,
        56604,
        73408,
        59408,
        50508,
        900
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 50000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 34.275999991223216,
      "result_count": 10,
      "memory_ids": [
        50000,
        84800,
        43304,
        18008,
        17600,
        56604,
        73408,
        59408,
        50508,
        900
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 58333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 5.76339999679476,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 58333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 6.597800005692989,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 58333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 8.193899993784726,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 66666,
      "user_id": "tenant-small-066",
      "kind": "warmup",
      "elapsed_ms": 5.796700017526746,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 66666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 5.703100003302097,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 66666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 8.132099988870323,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 75000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 37.154999969061464,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 75000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 36.186099983751774,
      "result_count": 10,
      "memory_ids": [
        75000,
        82804,
        1400,
        33908,
        41800,
        15800,
        23300,
        27600,
        23204,
        4000
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 75000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 47.06499999156222,
      "result_count": 10,
      "memory_ids": [
        75000,
        82804,
        1400,
        33908,
        41800,
        15800,
        23300,
        27600,
        23204,
        4000
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 83333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 5.804199958220124,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 83333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 9.192699973937124,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 83333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 5.582699959632009,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 91666,
      "user_id": "tenant-small-466",
      "kind": "warmup",
      "elapsed_ms": 8.603600028436631,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 91666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 5.62860001809895,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "query_id": 91666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 5.806400033179671,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 24.906900012865663,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 25.12489998480305,
      "result_count": 10,
      "memory_ids": [
        0,
        51504,
        97600,
        73408,
        15200,
        26800,
        75104,
        49904,
        55200,
        89904
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 18.476299999747425,
      "result_count": 10,
      "memory_ids": [
        0,
        51504,
        97600,
        73408,
        15200,
        26800,
        75104,
        49904,
        55200,
        89904
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "warmup",
      "elapsed_ms": 19.158100010827184,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 19.636400043964386,
      "result_count": 10,
      "memory_ids": [
        7120,
        32720,
        95520,
        66720,
        70720,
        37920,
        75520,
        9520,
        14320,
        68320
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 23.565599985886365,
      "result_count": 10,
      "memory_ids": [
        7120,
        32720,
        95520,
        66720,
        70720,
        37920,
        75520,
        9520,
        14320,
        68320
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "warmup",
      "elapsed_ms": 15.425699995830655,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 21.66870003566146,
      "result_count": 10,
      "memory_ids": [
        81040,
        24640,
        51040,
        53440,
        45040,
        42640,
        4240,
        57040,
        85840,
        69040
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 15.785199997480959,
      "result_count": 10,
      "memory_ids": [
        81040,
        24640,
        51040,
        53440,
        45040,
        42640,
        4240,
        57040,
        85840,
        69040
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 28.867100016213953,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 25.837199995294213,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 20.116800034884363,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 16666,
      "user_id": "tenant-small-466",
      "kind": "warmup",
      "elapsed_ms": 17.965500010177493,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 16666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 23.457900038920343,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 16666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 21.20010001817718,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 25000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 20.120499946642667,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 25000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 22.880800010170788,
      "result_count": 10,
      "memory_ids": [
        99008,
        76400,
        76208,
        59104,
        86800,
        93904,
        4000,
        55904,
        66704,
        93808
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 25000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 22.834899951703846,
      "result_count": 10,
      "memory_ids": [
        99008,
        76400,
        76208,
        59104,
        86800,
        93904,
        4000,
        55904,
        66704,
        93808
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 33333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 15.323500032536685,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 33333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 19.317800004500896,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 33333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 15.213900012895465,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 41666,
      "user_id": "tenant-small-266",
      "kind": "warmup",
      "elapsed_ms": 14.900800015311688,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 41666,
      "user_id": "tenant-small-266",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 18.526999978348613,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 41666,
      "user_id": "tenant-small-266",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 18.259999982547015,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 50000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 18.85319995926693,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 50000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 25.02279996406287,
      "result_count": 10,
      "memory_ids": [
        50000,
        84800,
        47200,
        50800,
        95600,
        304,
        28400,
        95200,
        17600,
        73408
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 50000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 25.05110000493005,
      "result_count": 10,
      "memory_ids": [
        50000,
        84800,
        47200,
        50800,
        95600,
        304,
        28400,
        95200,
        17600,
        73408
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 58333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 15.034499985631555,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 58333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 16.258100047707558,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 58333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 20.046899968292564,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 66666,
      "user_id": "tenant-small-066",
      "kind": "warmup",
      "elapsed_ms": 15.226100047584623,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 66666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 17.713400011416525,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 66666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 20.266600011382252,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 75000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 21.595300000626594,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 75000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 20.12000000104308,
      "result_count": 10,
      "memory_ids": [
        68800,
        18704,
        41808,
        34704,
        1008,
        85104,
        27600,
        14800,
        4000,
        67904
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 75000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 23.350600036792457,
      "result_count": 10,
      "memory_ids": [
        68800,
        18704,
        41808,
        34704,
        1008,
        85104,
        27600,
        14800,
        4000,
        67904
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 83333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 14.926299976650625,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 83333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 17.95260002836585,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 83333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 14.713499986100942,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 91666,
      "user_id": "tenant-small-466",
      "kind": "warmup",
      "elapsed_ms": 14.72580002155155,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 91666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 17.406700004357845,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "query_id": 91666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 21.347400033846498,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "small_tenant",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "warmup",
      "elapsed_ms": 5.925500008743256,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "small_tenant",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 6.73540000570938,
      "result_count": 10,
      "memory_ids": [
        40,
        81040,
        39640,
        16840,
        24640,
        32440,
        72040,
        51040,
        51640,
        69640
      ]
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "small_tenant",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 5.861999990884215,
      "result_count": 10,
      "memory_ids": [
        40,
        81040,
        39640,
        16840,
        24640,
        32440,
        72040,
        51040,
        51640,
        69640
      ]
    }
  ],
  "throughput_samples": [
    {
      "index": "exact",
      "scenario": "unfiltered",
      "workers": 1,
      "queries": 28,
      "elapsed_seconds": 0.7401682999916375,
      "throughput_qps": 37.82923424350428
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "workers": 4,
      "queries": 28,
      "elapsed_seconds": 0.2922936999821104,
      "throughput_qps": 95.79405920043338
    },
    {
      "index": "exact",
      "scenario": "category",
      "workers": 1,
      "queries": 28,
      "elapsed_seconds": 0.43624019995331764,
      "throughput_qps": 64.18482295532667
    },
    {
      "index": "exact",
      "scenario": "category",
      "workers": 4,
      "queries": 28,
      "elapsed_seconds": 0.13235640001948923,
      "throughput_qps": 211.55002701703168
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "workers": 1,
      "queries": 28,
      "elapsed_seconds": 0.6479704999946989,
      "throughput_qps": 43.211843749413084
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "workers": 4,
      "queries": 28,
      "elapsed_seconds": 0.18775230000028387,
      "throughput_qps": 149.13266042523935
    },
    {
      "index": "exact",
      "scenario": "small_tenant",
      "workers": 1,
      "queries": 2,
      "elapsed_seconds": 0.022929999977350235,
      "throughput_qps": 87.22198002510062
    },
    {
      "index": "exact",
      "scenario": "small_tenant",
      "workers": 4,
      "queries": 4,
      "elapsed_seconds": 0.01782349997665733,
      "throughput_qps": 224.4228128728155
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "workers": 1,
      "queries": 28,
      "elapsed_seconds": 0.7779691999894567,
      "throughput_qps": 35.99114206626621
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "workers": 4,
      "queries": 28,
      "elapsed_seconds": 0.2443708999780938,
      "throughput_qps": 114.5799274893615
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "workers": 1,
      "queries": 28,
      "elapsed_seconds": 0.4641105000046082,
      "throughput_qps": 60.330460094572274
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "workers": 4,
      "queries": 28,
      "elapsed_seconds": 0.15103969996562228,
      "throughput_qps": 185.38172418491962
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "workers": 1,
      "queries": 28,
      "elapsed_seconds": 0.5931995999999344,
      "throughput_qps": 47.20165016969515
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "workers": 4,
      "queries": 28,
      "elapsed_seconds": 0.17637020000256598,
      "throughput_qps": 158.75697821736685
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "small_tenant",
      "workers": 1,
      "queries": 2,
      "elapsed_seconds": 0.02202720002969727,
      "throughput_qps": 90.79683288405163
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "small_tenant",
      "workers": 4,
      "queries": 4,
      "elapsed_seconds": 0.01699229999212548,
      "throughput_qps": 235.40074044441704
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "workers": 1,
      "queries": 28,
      "elapsed_seconds": 0.8010395000455901,
      "throughput_qps": 34.95458088946477
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "workers": 4,
      "queries": 28,
      "elapsed_seconds": 0.255676900036633,
      "throughput_qps": 109.51321764300256
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "workers": 1,
      "queries": 28,
      "elapsed_seconds": 0.4346110000042245,
      "throughput_qps": 64.42542871608826
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "workers": 4,
      "queries": 28,
      "elapsed_seconds": 0.15091039997059852,
      "throughput_qps": 185.54055920238213
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "workers": 1,
      "queries": 28,
      "elapsed_seconds": 0.6193498999928124,
      "throughput_qps": 45.20869382609885
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "workers": 4,
      "queries": 28,
      "elapsed_seconds": 0.23726759996498004,
      "throughput_qps": 118.0102129584179
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "small_tenant",
      "workers": 1,
      "queries": 2,
      "elapsed_seconds": 0.023236399982124567,
      "throughput_qps": 86.07185284891686
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "small_tenant",
      "workers": 4,
      "queries": 4,
      "elapsed_seconds": 0.025492100045084953,
      "throughput_qps": 156.9113565742194
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "workers": 1,
      "queries": 28,
      "elapsed_seconds": 0.9751608000369743,
      "throughput_qps": 28.71321324538307
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "unfiltered",
      "workers": 4,
      "queries": 28,
      "elapsed_seconds": 0.297999499947764,
      "throughput_qps": 93.9598892109151
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "workers": 1,
      "queries": 28,
      "elapsed_seconds": 0.6263502000365406,
      "throughput_qps": 44.70342629150036
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category",
      "workers": 4,
      "queries": 28,
      "elapsed_seconds": 0.2081270000198856,
      "throughput_qps": 134.533241709748
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "workers": 1,
      "queries": 28,
      "elapsed_seconds": 0.6330676999641582,
      "throughput_qps": 44.229076924293004
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "category_tags",
      "workers": 4,
      "queries": 28,
      "elapsed_seconds": 0.17685500002698973,
      "throughput_qps": 158.32178901205472
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "small_tenant",
      "workers": 1,
      "queries": 2,
      "elapsed_seconds": 0.018949100049212575,
      "throughput_qps": 105.54590955801669
    },
    {
      "index": "aura78_ivfflat_lists50_probes8",
      "scenario": "small_tenant",
      "workers": 4,
      "queries": 4,
      "elapsed_seconds": 0.016866799967829138,
      "throughput_qps": 237.15227592841518
    }
  ]
}
```

## 100,000 vectors

| Execution | ANN index check | Scenario | Empty exact | Filter selectivity | Recall@10 | Underfill | p50 ms | p95 ms | p99 ms | Throughput QPS |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Exact baseline | N/A (exact baseline) | unfiltered | 0 | 1.0000 | 1.0000 | 0.0000 | 18.0388 | 44.0910 | 55.6255 | 1c=37.8292; 4c=95.7941 |
| Exact baseline | N/A (exact baseline) | category | 8 | 0.1810 | 1.0000 | 0.0000 | 8.3942 | 21.3551 | 24.8929 | 1c=64.1848; 4c=211.5500 |
| Exact baseline | N/A (exact baseline) | category_tags | 8 | 0.0629 | 1.0000 | 0.0000 | 18.8825 | 22.2979 | 24.9910 | 1c=43.2118; 4c=149.1327 |
| Exact baseline | N/A (exact baseline) | small_tenant | 0 | 1.0000 | 1.0000 | 0.0000 | 9.5424 | 10.2152 | 10.2750 | 1c=87.2220; 4c=224.4228 |
| aura78_hnsw_m16_efc64_efs40 | NO | unfiltered | 0 | 1.0000 | 1.0000 | 0.0000 | 18.3100 | 41.5262 | 42.9535 | 1c=35.9911; 4c=114.5799 |
| aura78_hnsw_m16_efc64_efs40 | NO | category | 8 | 0.1810 | 1.0000 | 0.0000 | 7.6627 | 19.0481 | 19.4732 | 1c=60.3305; 4c=185.3817 |
| aura78_hnsw_m16_efc64_efs40 | NO | category_tags | 8 | 0.0629 | 1.0000 | 0.0000 | 16.7894 | 23.6262 | 24.7398 | 1c=47.2017; 4c=158.7570 |
| aura78_hnsw_m16_efc64_efs40 | NO | small_tenant | 0 | 1.0000 | 1.0000 | 0.0000 | 7.0623 | 7.1048 | 7.1086 | 1c=90.7968; 4c=235.4007 |
| aura78_hnsw_m16_efc64_efs100 | NO | unfiltered | 0 | 1.0000 | 1.0000 | 0.0000 | 16.6271 | 40.7229 | 41.9866 | 1c=34.9546; 4c=109.5132 |
| aura78_hnsw_m16_efc64_efs100 | NO | category | 8 | 0.1810 | 1.0000 | 0.0000 | 8.8088 | 21.9256 | 22.8169 | 1c=64.4254; 4c=185.5406 |
| aura78_hnsw_m16_efc64_efs100 | NO | category_tags | 8 | 0.0629 | 1.0000 | 0.0000 | 18.2166 | 25.9399 | 28.6022 | 1c=45.2087; 4c=118.0102 |
| aura78_hnsw_m16_efc64_efs100 | NO | small_tenant | 0 | 1.0000 | 1.0000 | 0.0000 | 6.5866 | 6.8863 | 6.9129 | 1c=86.0719; 4c=156.9114 |
| aura78_ivfflat_lists50_probes8 | NO | unfiltered | 0 | 1.0000 | 0.5500 | 0.0000 | 37.1081 | 44.5884 | 47.9126 | 1c=28.7132; 4c=93.9599 |
| aura78_ivfflat_lists50_probes8 | NO | category | 8 | 0.1810 | 0.4833 | 0.0000 | 9.2877 | 44.0074 | 46.3680 | 1c=44.7034; 4c=134.5332 |
| aura78_ivfflat_lists50_probes8 | NO | category_tags | 8 | 0.0629 | 1.0000 | 0.0000 | 20.1184 | 25.0991 | 25.6449 | 1c=44.2291; 4c=158.3218 |
| aura78_ivfflat_lists50_probes8 | NO | small_tenant | 0 | 1.0000 | 1.0000 | 0.0000 | 6.2987 | 6.6917 | 6.7267 | 1c=105.5459; 4c=237.1523 |

Write overhead: `{"no_ann_index_insert_100_rows": {"commit_seconds": 0.01723529997980222, "execution_seconds": 0.11369720002403483}, "no_ann_index_vector_update_1000_rows": {"backup_seconds": 0.037379899993538857, "commit_seconds": 0.029074199963361025, "restore_seconds": 0.4642356999684125, "update_execution_seconds": 0.05216030002338812}}`
Warmup executions are reported separately from measured query latency; execution and transaction commit timings are separate. Vector update reports separate backup, update execution, restore and commit times.

```json
[
  {
    "index": "hnsw",
    "identity": "hnsw_m16_efc64_efs40",
    "index_name": "aura78_hnsw_m16_efc64_efs40",
    "parameters": {
      "m": 16,
      "ef_construction": 64,
      "ef_search": 40
    },
    "configuration_status": "completed",
    "build_execution_seconds": 418.4990846000146,
    "build_commit_seconds": 0.09026800002902746,
    "size_bytes": 819208192,
    "indexed_insert_100_rows": {
      "execution_seconds": 1.5182745999773033,
      "commit_seconds": 0.01834650000091642
    },
    "indexed_vector_update_1000_rows": {
      "backup_seconds": 0.03026589995715767,
      "update_execution_seconds": 13.939941800024826,
      "restore_seconds": 8.518895699991845,
      "commit_seconds": 0.0036035000230185688
    },
    "valid": false,
    "invalid_scenarios": [
      "unfiltered",
      "category",
      "category_tags",
      "small_tenant"
    ]
  },
  {
    "index": "hnsw",
    "identity": "hnsw_m16_efc64_efs100",
    "index_name": "aura78_hnsw_m16_efc64_efs100",
    "parameters": {
      "m": 16,
      "ef_construction": 64,
      "ef_search": 100
    },
    "configuration_status": "completed",
    "build_execution_seconds": 401.4404251999804,
    "build_commit_seconds": 0.33296009997138754,
    "size_bytes": 819208192,
    "indexed_insert_100_rows": {
      "execution_seconds": 1.6355218999669887,
      "commit_seconds": 0.008369899995159358
    },
    "indexed_vector_update_1000_rows": {
      "backup_seconds": 0.021670900052413344,
      "update_execution_seconds": 9.480548899970017,
      "restore_seconds": 8.014027299999725,
      "commit_seconds": 0.009676100045908242
    },
    "valid": false,
    "invalid_scenarios": [
      "unfiltered",
      "category",
      "category_tags",
      "small_tenant"
    ]
  },
  {
    "index": "ivfflat",
    "identity": "ivfflat_lists50_probes8",
    "index_name": "aura78_ivfflat_lists50_probes8",
    "parameters": {
      "lists": 50,
      "probes": 8
    },
    "configuration_status": "completed",
    "build_execution_seconds": 28.297033000038937,
    "build_commit_seconds": 0.07041360001312569,
    "size_bytes": 819617792,
    "indexed_insert_100_rows": {
      "execution_seconds": 0.1339528000098653,
      "commit_seconds": 0.030540700012352318
    },
    "indexed_vector_update_1000_rows": {
      "backup_seconds": 0.04782769997837022,
      "update_execution_seconds": 0.25540429999819025,
      "restore_seconds": 0.20758059999207035,
      "commit_seconds": 0.10750879999250174
    },
    "valid": false,
    "invalid_scenarios": [
      "unfiltered",
      "category",
      "category_tags",
      "small_tenant"
    ]
  },
  {
    "index": "ivfflat",
    "identity": "ivfflat_lists100_probes20",
    "index_name": "aura78_ivfflat_lists100_probes20",
    "parameters": {
      "lists": 100,
      "probes": 20
    },
    "configuration_status": "index_creation_started"
  }
]
```
