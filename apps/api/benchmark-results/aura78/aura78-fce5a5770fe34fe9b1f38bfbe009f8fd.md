# AURA-78 vector search benchmark

Generated: 2026-12-15T06:41:14.104766+00:00
Run ID: `fce5a5770fe34fe9b1f38bfbe009f8fd`; status: **completed**
Started: `2026-12-15T06:41:14.104766+00:00`; ended: `2026-12-15T06:42:41.736357+00:00`
Environment: `{"client_cpu_count": 12, "client_platform": "Windows-11-10.0.26300-SP0", "database": "aura_aura78_bench", "database_server_cpu_count": null, "database_server_free_disk_bytes": null, "database_server_memory_bytes": null, "database_size_bytes": 8115903, "maintenance_work_mem": "64MB", "pgvector_version": "0.8.7", "python_version": "3.13.15", "server_version": "PostgreSQL 18.7 (Debian 18.7-1.pgdg12+2) on x86_64-pc-linux-gnu, compiled by gcc (Debian 12.2.0-14+deb12u1) 12.2.0, 64-bit", "shared_buffers": "128MB", "work_mem": "4MB"}`
Measurement kind: `measured`; estimated values included: `False`.
Dataset seed: `7801`; query seed: `7801`.
Source control: `{"git_metadata_available": true, "source_revision": "14dcbd3e669fde71187f0c1e0686287c19a00c33", "working_tree_modified": true}`

This report contains measured values from this run. No acceptance threshold is applied.

Last completed stage: `schema_cleanup`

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
  "current_dataset_size": null,
  "current_index_configuration": null,
  "completed_dataset_configurations": [
    10000
  ],
  "completed_index_configurations": [
    {
      "dataset_size": 10000,
      "kind": "hnsw",
      "identity": "hnsw_m16_efc64_efs40"
    },
    {
      "dataset_size": 10000,
      "kind": "hnsw",
      "identity": "hnsw_m16_efc64_efs100"
    },
    {
      "dataset_size": 10000,
      "kind": "ivfflat",
      "identity": "ivfflat_lists5_probes2"
    },
    {
      "dataset_size": 10000,
      "kind": "ivfflat",
      "identity": "ivfflat_lists10_probes8"
    }
  ],
  "exact_ground_truth": [
    {
      "query_id": 0,
      "user_id": "tenant-large",
      "scenario": "unfiltered",
      "memory_ids": [
        0,
        9309,
        6700,
        5802,
        8501,
        1405,
        6600,
        5702,
        1400,
        5606
      ]
    },
    {
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "scenario": "unfiltered",
      "memory_ids": [
        10,
        7410,
        8130,
        7120,
        5430,
        1820,
        8220,
        7730,
        9520,
        7220
      ]
    },
    {
      "query_id": 40,
      "user_id": "tenant-small-040",
      "scenario": "unfiltered",
      "memory_ids": [
        40,
        6040,
        4240,
        640,
        6640,
        8440,
        7240,
        1240,
        1840,
        5440
      ]
    },
    {
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "scenario": "unfiltered",
      "memory_ids": [
        833,
        5533,
        7323,
        2313,
        7113,
        7423,
        1713,
        3913,
        633,
        8213
      ]
    },
    {
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "scenario": "unfiltered",
      "memory_ids": [
        1666,
        466,
        5266,
        3466,
        4066,
        2866,
        9466,
        4666,
        7066,
        6466
      ]
    },
    {
      "query_id": 2500,
      "user_id": "tenant-large",
      "scenario": "unfiltered",
      "memory_ids": [
        2500,
        3108,
        8209,
        2801,
        9905,
        8,
        3607,
        8101,
        4903,
        9100
      ]
    },
    {
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "scenario": "unfiltered",
      "memory_ids": [
        3333,
        3113,
        8223,
        1933,
        633,
        1513,
        1023,
        723,
        2733,
        8623
      ]
    },
    {
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "scenario": "unfiltered",
      "memory_ids": [
        4166,
        6566,
        5966,
        7166,
        8966,
        5366,
        2966,
        1766,
        4766,
        9566
      ]
    },
    {
      "query_id": 5000,
      "user_id": "tenant-large",
      "scenario": "unfiltered",
      "memory_ids": [
        5000,
        2407,
        2102,
        1303,
        3904,
        2103,
        1300,
        409,
        2706,
        1406
      ]
    },
    {
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "scenario": "unfiltered",
      "memory_ids": [
        5833,
        3613,
        8933,
        9323,
        5523,
        5023,
        2913,
        5513,
        7333,
        433
      ]
    },
    {
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "scenario": "unfiltered",
      "memory_ids": [
        6666,
        9666,
        666,
        6066,
        3066,
        9066,
        7866,
        5466,
        4266,
        66
      ]
    },
    {
      "query_id": 7500,
      "user_id": "tenant-large",
      "scenario": "unfiltered",
      "memory_ids": [
        7500,
        1402,
        7100,
        9302,
        2206,
        502,
        7304,
        9209,
        1907,
        4402
      ]
    },
    {
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "scenario": "unfiltered",
      "memory_ids": [
        8333,
        5523,
        3833,
        5223,
        9223,
        9513,
        5323,
        2113,
        9333,
        1333
      ]
    },
    {
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "scenario": "unfiltered",
      "memory_ids": [
        9166,
        6766,
        2566,
        1366,
        4366,
        3166,
        3766,
        7366,
        7966,
        4966
      ]
    },
    {
      "query_id": 0,
      "user_id": "tenant-large",
      "scenario": "category",
      "memory_ids": [
        0,
        6700,
        6600,
        1400,
        3708,
        2008,
        604,
        2800,
        5008,
        8600
      ]
    },
    {
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "scenario": "category",
      "memory_ids": [
        7120,
        1820,
        8220,
        9520,
        7220,
        8620,
        4120,
        9820,
        6120,
        3120
      ]
    },
    {
      "query_id": 40,
      "user_id": "tenant-small-040",
      "scenario": "category",
      "memory_ids": [
        40,
        6040,
        4240,
        640,
        6640,
        8440,
        7240,
        1240,
        1840,
        5440
      ]
    },
    {
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "scenario": "category",
      "memory_ids": []
    },
    {
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "scenario": "category",
      "memory_ids": []
    },
    {
      "query_id": 2500,
      "user_id": "tenant-large",
      "scenario": "category",
      "memory_ids": [
        2500,
        3108,
        8,
        9100,
        8200,
        4308,
        1608,
        1600,
        3700,
        2200
      ]
    },
    {
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "scenario": "category",
      "memory_ids": []
    },
    {
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "scenario": "category",
      "memory_ids": []
    },
    {
      "query_id": 5000,
      "user_id": "tenant-large",
      "scenario": "category",
      "memory_ids": [
        5000,
        3904,
        1300,
        8,
        708,
        3404,
        4200,
        8004,
        5500,
        9600
      ]
    },
    {
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "scenario": "category",
      "memory_ids": []
    },
    {
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "scenario": "category",
      "memory_ids": []
    },
    {
      "query_id": 7500,
      "user_id": "tenant-large",
      "scenario": "category",
      "memory_ids": [
        7500,
        7100,
        7304,
        3004,
        7600,
        8000,
        7908,
        6900,
        5100,
        9108
      ]
    },
    {
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "scenario": "category",
      "memory_ids": []
    },
    {
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "scenario": "category",
      "memory_ids": []
    },
    {
      "query_id": 0,
      "user_id": "tenant-large",
      "scenario": "category_tags",
      "memory_ids": []
    },
    {
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "scenario": "category_tags",
      "memory_ids": []
    },
    {
      "query_id": 40,
      "user_id": "tenant-small-040",
      "scenario": "category_tags",
      "memory_ids": []
    },
    {
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "scenario": "category_tags",
      "memory_ids": []
    },
    {
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "scenario": "category_tags",
      "memory_ids": []
    },
    {
      "query_id": 2500,
      "user_id": "tenant-large",
      "scenario": "category_tags",
      "memory_ids": []
    },
    {
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "scenario": "category_tags",
      "memory_ids": []
    },
    {
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "scenario": "category_tags",
      "memory_ids": []
    },
    {
      "query_id": 5000,
      "user_id": "tenant-large",
      "scenario": "category_tags",
      "memory_ids": []
    },
    {
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "scenario": "category_tags",
      "memory_ids": []
    },
    {
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "scenario": "category_tags",
      "memory_ids": []
    },
    {
      "query_id": 7500,
      "user_id": "tenant-large",
      "scenario": "category_tags",
      "memory_ids": []
    },
    {
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "scenario": "category_tags",
      "memory_ids": []
    },
    {
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "scenario": "category_tags",
      "memory_ids": []
    },
    {
      "query_id": 40,
      "user_id": "tenant-small-040",
      "scenario": "small_tenant",
      "memory_ids": [
        40,
        6040,
        4240,
        640,
        6640,
        8440,
        7240,
        1240,
        1840,
        5440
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
      "elapsed_ms": 5.292900023050606,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 4.7529999865219,
      "result_count": 10,
      "memory_ids": [
        0,
        9309,
        6700,
        5802,
        8501,
        1405,
        6600,
        5702,
        1400,
        5606
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 4.5887999585829675,
      "result_count": 10,
      "memory_ids": [
        0,
        9309,
        6700,
        5802,
        8501,
        1405,
        6600,
        5702,
        1400,
        5606
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "warmup",
      "elapsed_ms": 4.178700037300587,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 7.555099960882217,
      "result_count": 10,
      "memory_ids": [
        10,
        7410,
        8130,
        7120,
        5430,
        1820,
        8220,
        7730,
        9520,
        7220
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.049899998586625,
      "result_count": 10,
      "memory_ids": [
        10,
        7410,
        8130,
        7120,
        5430,
        1820,
        8220,
        7730,
        9520,
        7220
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "warmup",
      "elapsed_ms": 2.0182000007480383,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.1835999796167016,
      "result_count": 10,
      "memory_ids": [
        40,
        6040,
        4240,
        640,
        6640,
        8440,
        7240,
        1240,
        1840,
        5440
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 1.8852000357583165,
      "result_count": 10,
      "memory_ids": [
        40,
        6040,
        4240,
        640,
        6640,
        8440,
        7240,
        1240,
        1840,
        5440
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 2.949999994598329,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 6.278000015299767,
      "result_count": 10,
      "memory_ids": [
        833,
        5533,
        7323,
        2313,
        7113,
        7423,
        1713,
        3913,
        633,
        8213
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 4.550400015432388,
      "result_count": 10,
      "memory_ids": [
        833,
        5533,
        7323,
        2313,
        7113,
        7423,
        1713,
        3913,
        633,
        8213
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "warmup",
      "elapsed_ms": 2.495800028555095,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.4496999685652554,
      "result_count": 10,
      "memory_ids": [
        1666,
        466,
        5266,
        3466,
        4066,
        2866,
        9466,
        4666,
        7066,
        6466
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.1587999654002488,
      "result_count": 10,
      "memory_ids": [
        1666,
        466,
        5266,
        3466,
        4066,
        2866,
        9466,
        4666,
        7066,
        6466
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 5.09230000898242,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 5.686799995601177,
      "result_count": 10,
      "memory_ids": [
        2500,
        3108,
        8209,
        2801,
        9905,
        8,
        3607,
        8101,
        4903,
        9100
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 5.6345000048168,
      "result_count": 10,
      "memory_ids": [
        2500,
        3108,
        8209,
        2801,
        9905,
        8,
        3607,
        8101,
        4903,
        9100
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 3.7460000021383166,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.7115999730303884,
      "result_count": 10,
      "memory_ids": [
        3333,
        3113,
        8223,
        1933,
        633,
        1513,
        1023,
        723,
        2733,
        8623
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.5584000288508832,
      "result_count": 10,
      "memory_ids": [
        3333,
        3113,
        8223,
        1933,
        633,
        1513,
        1023,
        723,
        2733,
        8623
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "warmup",
      "elapsed_ms": 2.410900022368878,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.409700013231486,
      "result_count": 10,
      "memory_ids": [
        4166,
        6566,
        5966,
        7166,
        8966,
        5366,
        2966,
        1766,
        4766,
        9566
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.6106000295840204,
      "result_count": 10,
      "memory_ids": [
        4166,
        6566,
        5966,
        7166,
        8966,
        5366,
        2966,
        1766,
        4766,
        9566
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 5.058700044173747,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 5.463700043037534,
      "result_count": 10,
      "memory_ids": [
        5000,
        2407,
        2102,
        1303,
        3904,
        2103,
        1300,
        409,
        2706,
        1406
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 4.886700015049428,
      "result_count": 10,
      "memory_ids": [
        5000,
        2407,
        2102,
        1303,
        3904,
        2103,
        1300,
        409,
        2706,
        1406
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 3.028000006452203,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.9257999849505723,
      "result_count": 10,
      "memory_ids": [
        5833,
        3613,
        8933,
        9323,
        5523,
        5023,
        2913,
        5513,
        7333,
        433
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.0536999693140388,
      "result_count": 10,
      "memory_ids": [
        5833,
        3613,
        8933,
        9323,
        5523,
        5023,
        2913,
        5513,
        7333,
        433
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "warmup",
      "elapsed_ms": 1.920799957588315,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.084699983242899,
      "result_count": 10,
      "memory_ids": [
        6666,
        9666,
        666,
        6066,
        3066,
        9066,
        7866,
        5466,
        4266,
        66
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.0689000375568867,
      "result_count": 10,
      "memory_ids": [
        6666,
        9666,
        666,
        6066,
        3066,
        9066,
        7866,
        5466,
        4266,
        66
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 5.048300023190677,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 4.855100007262081,
      "result_count": 10,
      "memory_ids": [
        7500,
        1402,
        7100,
        9302,
        2206,
        502,
        7304,
        9209,
        1907,
        4402
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 5.599999974947423,
      "result_count": 10,
      "memory_ids": [
        7500,
        1402,
        7100,
        9302,
        2206,
        502,
        7304,
        9209,
        1907,
        4402
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 3.86850000359118,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 4.220199945848435,
      "result_count": 10,
      "memory_ids": [
        8333,
        5523,
        3833,
        5223,
        9223,
        9513,
        5323,
        2113,
        9333,
        1333
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 4.189800005406141,
      "result_count": 10,
      "memory_ids": [
        8333,
        5523,
        3833,
        5223,
        9223,
        9513,
        5323,
        2113,
        9333,
        1333
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "warmup",
      "elapsed_ms": 4.73230000352487,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 6.114699994213879,
      "result_count": 10,
      "memory_ids": [
        9166,
        6766,
        2566,
        1366,
        4366,
        3166,
        3766,
        7366,
        7966,
        4966
      ]
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 5.195900041144341,
      "result_count": 10,
      "memory_ids": [
        9166,
        6766,
        2566,
        1366,
        4366,
        3166,
        3766,
        7366,
        7966,
        4966
      ]
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 3.6668000393547118,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.596699971240014,
      "result_count": 10,
      "memory_ids": [
        0,
        6700,
        6600,
        1400,
        3708,
        2008,
        604,
        2800,
        5008,
        8600
      ]
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.2333999988622963,
      "result_count": 10,
      "memory_ids": [
        0,
        6700,
        6600,
        1400,
        3708,
        2008,
        604,
        2800,
        5008,
        8600
      ]
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "warmup",
      "elapsed_ms": 2.405500039458275,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.4369999882765114,
      "result_count": 10,
      "memory_ids": [
        7120,
        1820,
        8220,
        9520,
        7220,
        8620,
        4120,
        9820,
        6120,
        3120
      ]
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.2705000010319054,
      "result_count": 10,
      "memory_ids": [
        7120,
        1820,
        8220,
        9520,
        7220,
        8620,
        4120,
        9820,
        6120,
        3120
      ]
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "warmup",
      "elapsed_ms": 2.159399969968945,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.0816000178456306,
      "result_count": 10,
      "memory_ids": [
        40,
        6040,
        4240,
        640,
        6640,
        8440,
        7240,
        1240,
        1840,
        5440
      ]
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.138999989256263,
      "result_count": 10,
      "memory_ids": [
        40,
        6040,
        4240,
        640,
        6640,
        8440,
        7240,
        1240,
        1840,
        5440
      ]
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 1.9463000353425741,
      "result_count": 0
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 1.7740000039339066,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 1.910200051497668,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "warmup",
      "elapsed_ms": 1.7985000158660114,
      "result_count": 0
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 1.8111999961547554,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 1.7682999605312943,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 2.8645999846048653,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.876000013202429,
      "result_count": 10,
      "memory_ids": [
        2500,
        3108,
        8,
        9100,
        8200,
        4308,
        1608,
        1600,
        3700,
        2200
      ]
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.712199988309294,
      "result_count": 10,
      "memory_ids": [
        2500,
        3108,
        8,
        9100,
        8200,
        4308,
        1608,
        1600,
        3700,
        2200
      ]
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 6.927000009454787,
      "result_count": 0
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 4.248299985192716,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 4.148899985011667,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "warmup",
      "elapsed_ms": 2.3474000045098364,
      "result_count": 0
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.5214000488631427,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.751799998804927,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 3.9730999851599336,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.6860000109300017,
      "result_count": 10,
      "memory_ids": [
        5000,
        3904,
        1300,
        8,
        708,
        3404,
        4200,
        8004,
        5500,
        9600
      ]
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 4.056399979162961,
      "result_count": 10,
      "memory_ids": [
        5000,
        3904,
        1300,
        8,
        708,
        3404,
        4200,
        8004,
        5500,
        9600
      ]
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 3.3432000200264156,
      "result_count": 0
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.2615000382065773,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.2996999798342586,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "warmup",
      "elapsed_ms": 2.6625000173226,
      "result_count": 0
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.617300022393465,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.750399988144636,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 2.9055000049993396,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.036900016013533,
      "result_count": 10,
      "memory_ids": [
        7500,
        7100,
        7304,
        3004,
        7600,
        8000,
        7908,
        6900,
        5100,
        9108
      ]
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.9497999930754304,
      "result_count": 10,
      "memory_ids": [
        7500,
        7100,
        7304,
        3004,
        7600,
        8000,
        7908,
        6900,
        5100,
        9108
      ]
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 2.0959999528713524,
      "result_count": 0
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.369800000451505,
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
      "elapsed_ms": 1.9817999564111233,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "warmup",
      "elapsed_ms": 2.2193000186234713,
      "result_count": 0
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 1.9150999723933637,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 1.8419999978505075,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 5.105099990032613,
      "result_count": 0
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 4.303200053982437,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.790799994021654,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "warmup",
      "elapsed_ms": 4.11010003881529,
      "result_count": 0
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 6.34419999551028,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 4.335300007369369,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "warmup",
      "elapsed_ms": 4.440999997314066,
      "result_count": 0
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.505999979097396,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 4.253399965818971,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 3.3694999874569476,
      "result_count": 0
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.7169999559409916,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 4.02849999954924,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "warmup",
      "elapsed_ms": 3.4079999895766377,
      "result_count": 0
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 4.24029998248443,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.8228000048547983,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 3.90850001713261,
      "result_count": 0
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 6.816399982199073,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.5308999940752983,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 4.315399972256273,
      "result_count": 0
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 4.568900039885193,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 4.700999998021871,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "warmup",
      "elapsed_ms": 3.0497999978251755,
      "result_count": 0
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.014200017787516,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.0856000375933945,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 8.042000001296401,
      "result_count": 0
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 4.748000006657094,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.7837999989278615,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 4.70270001096651,
      "result_count": 0
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 4.989899985957891,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 4.994899965822697,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "warmup",
      "elapsed_ms": 4.981900041457266,
      "result_count": 0
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.273499954957515,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.181900014169514,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 3.748699964489788,
      "result_count": 0
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.965899988543242,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.9189999806694686,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 2.673699986189604,
      "result_count": 0
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.2008999842219055,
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
      "elapsed_ms": 3.3411000040359795,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "warmup",
      "elapsed_ms": 4.608199989888817,
      "result_count": 0
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.6636999575421214,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 15.714499983005226,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "exact",
      "scenario": "small_tenant",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "warmup",
      "elapsed_ms": 2.1513000247068703,
      "result_count": 10
    },
    {
      "index": "exact",
      "scenario": "small_tenant",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 1.9755999674089253,
      "result_count": 10,
      "memory_ids": [
        40,
        6040,
        4240,
        640,
        6640,
        8440,
        7240,
        1240,
        1840,
        5440
      ]
    },
    {
      "index": "exact",
      "scenario": "small_tenant",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.0046999561600387,
      "result_count": 10,
      "memory_ids": [
        40,
        6040,
        4240,
        640,
        6640,
        8440,
        7240,
        1240,
        1840,
        5440
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 8.743399986997247,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 6.257700035348535,
      "result_count": 10,
      "memory_ids": [
        0,
        9309,
        6700,
        5802,
        8501,
        1405,
        6600,
        5702,
        1400,
        5606
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 7.13250000262633,
      "result_count": 10,
      "memory_ids": [
        0,
        9309,
        6700,
        5802,
        8501,
        1405,
        6600,
        5702,
        1400,
        5606
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "warmup",
      "elapsed_ms": 5.771099997218698,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.690799989271909,
      "result_count": 10,
      "memory_ids": [
        10,
        7410,
        8130,
        7120,
        5430,
        1820,
        8220,
        7730,
        9520,
        7220
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.6288999835960567,
      "result_count": 10,
      "memory_ids": [
        10,
        7410,
        8130,
        7120,
        5430,
        1820,
        8220,
        7730,
        9520,
        7220
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "warmup",
      "elapsed_ms": 2.5830999948084354,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.323299995623529,
      "result_count": 10,
      "memory_ids": [
        40,
        6040,
        4240,
        640,
        6640,
        8440,
        7240,
        1240,
        1840,
        5440
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.274499973282218,
      "result_count": 10,
      "memory_ids": [
        40,
        6040,
        4240,
        640,
        6640,
        8440,
        7240,
        1240,
        1840,
        5440
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 4.536100022960454,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.68609995348379,
      "result_count": 10,
      "memory_ids": [
        833,
        5533,
        7323,
        2313,
        7113,
        7423,
        1713,
        3913,
        633,
        8213
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.5496000200510025,
      "result_count": 10,
      "memory_ids": [
        833,
        5533,
        7323,
        2313,
        7113,
        7423,
        1713,
        3913,
        633,
        8213
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "warmup",
      "elapsed_ms": 3.041099989786744,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.8921000193804502,
      "result_count": 10,
      "memory_ids": [
        1666,
        466,
        5266,
        3466,
        4066,
        2866,
        9466,
        4666,
        7066,
        6466
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.906200010329485,
      "result_count": 10,
      "memory_ids": [
        1666,
        466,
        5266,
        3466,
        4066,
        2866,
        9466,
        4666,
        7066,
        6466
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 4.828200035262853,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 6.584699964150786,
      "result_count": 10,
      "memory_ids": [
        2500,
        3108,
        8209,
        2801,
        9905,
        8,
        3607,
        8101,
        4903,
        9100
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 5.278700031340122,
      "result_count": 10,
      "memory_ids": [
        2500,
        3108,
        8209,
        2801,
        9905,
        8,
        3607,
        8101,
        4903,
        9100
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 3.385899995919317,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.1820000149309635,
      "result_count": 10,
      "memory_ids": [
        3333,
        3113,
        8223,
        1933,
        633,
        1513,
        1023,
        723,
        2733,
        8623
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.025999991223216,
      "result_count": 10,
      "memory_ids": [
        3333,
        3113,
        8223,
        1933,
        633,
        1513,
        1023,
        723,
        2733,
        8623
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "warmup",
      "elapsed_ms": 2.593600016552955,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.568199997767806,
      "result_count": 10,
      "memory_ids": [
        4166,
        6566,
        5966,
        7166,
        8966,
        5366,
        2966,
        1766,
        4766,
        9566
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.155599999241531,
      "result_count": 10,
      "memory_ids": [
        4166,
        6566,
        5966,
        7166,
        8966,
        5366,
        2966,
        1766,
        4766,
        9566
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 5.497300007846206,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 4.886500013526529,
      "result_count": 10,
      "memory_ids": [
        5000,
        2407,
        2102,
        1303,
        3904,
        2103,
        1300,
        409,
        2706,
        1406
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 4.754699999466538,
      "result_count": 10,
      "memory_ids": [
        5000,
        2407,
        2102,
        1303,
        3904,
        2103,
        1300,
        409,
        2706,
        1406
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 3.1565000535920262,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.3625999931246042,
      "result_count": 10,
      "memory_ids": [
        5833,
        3613,
        8933,
        9323,
        5523,
        5023,
        2913,
        5513,
        7333,
        433
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.9053999460302293,
      "result_count": 10,
      "memory_ids": [
        5833,
        3613,
        8933,
        9323,
        5523,
        5023,
        2913,
        5513,
        7333,
        433
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "warmup",
      "elapsed_ms": 2.0243999897502363,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.407899999525398,
      "result_count": 10,
      "memory_ids": [
        6666,
        9666,
        666,
        6066,
        3066,
        9066,
        7866,
        5466,
        4266,
        66
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.302600012626499,
      "result_count": 10,
      "memory_ids": [
        6666,
        9666,
        666,
        6066,
        3066,
        9066,
        7866,
        5466,
        4266,
        66
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 4.970100009813905,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 4.925400018692017,
      "result_count": 10,
      "memory_ids": [
        7500,
        1402,
        7100,
        9302,
        2206,
        502,
        7304,
        9209,
        1907,
        4402
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 4.82849997933954,
      "result_count": 10,
      "memory_ids": [
        7500,
        1402,
        7100,
        9302,
        2206,
        502,
        7304,
        9209,
        1907,
        4402
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 2.7492999797686934,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.0509000062011182,
      "result_count": 10,
      "memory_ids": [
        8333,
        5523,
        3833,
        5223,
        9223,
        9513,
        5323,
        2113,
        9333,
        1333
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.062299976591021,
      "result_count": 10,
      "memory_ids": [
        8333,
        5523,
        3833,
        5223,
        9223,
        9513,
        5323,
        2113,
        9333,
        1333
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "warmup",
      "elapsed_ms": 1.8325999844819307,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 1.7529000178910792,
      "result_count": 10,
      "memory_ids": [
        9166,
        6766,
        2566,
        1366,
        4366,
        3166,
        3766,
        7366,
        7966,
        4966
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 1.8141000182367861,
      "result_count": 10,
      "memory_ids": [
        9166,
        6766,
        2566,
        1366,
        4366,
        3166,
        3766,
        7366,
        7966,
        4966
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 3.3088999916799366,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.824600029271096,
      "result_count": 10,
      "memory_ids": [
        0,
        6700,
        6600,
        1400,
        3708,
        2008,
        604,
        2800,
        5008,
        8600
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.6807000394910574,
      "result_count": 10,
      "memory_ids": [
        0,
        6700,
        6600,
        1400,
        3708,
        2008,
        604,
        2800,
        5008,
        8600
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "warmup",
      "elapsed_ms": 2.8814999968744814,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.754800021648407,
      "result_count": 10,
      "memory_ids": [
        7120,
        1820,
        8220,
        9520,
        7220,
        8620,
        4120,
        9820,
        6120,
        3120
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.2980999783612788,
      "result_count": 10,
      "memory_ids": [
        7120,
        1820,
        8220,
        9520,
        7220,
        8620,
        4120,
        9820,
        6120,
        3120
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "warmup",
      "elapsed_ms": 1.8890999490395188,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 1.7441000090911984,
      "result_count": 10,
      "memory_ids": [
        40,
        6040,
        4240,
        640,
        6640,
        8440,
        7240,
        1240,
        1840,
        5440
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 1.8643999937921762,
      "result_count": 10,
      "memory_ids": [
        40,
        6040,
        4240,
        640,
        6640,
        8440,
        7240,
        1240,
        1840,
        5440
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 1.728300005197525,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 1.6244000289589167,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 1.5553999692201614,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "warmup",
      "elapsed_ms": 4.003599984571338,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 6.820899958256632,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.0909999730065465,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 5.182799999602139,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.6752999876625836,
      "result_count": 10,
      "memory_ids": [
        2500,
        3108,
        8,
        9100,
        8200,
        4308,
        1608,
        1600,
        3700,
        2200
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.211100003682077,
      "result_count": 10,
      "memory_ids": [
        2500,
        3108,
        8,
        9100,
        8200,
        4308,
        1608,
        1600,
        3700,
        2200
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 2.0805999520234764,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.1246999967843294,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.2431000252254307,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "warmup",
      "elapsed_ms": 2.01660004677251,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 4.026800044812262,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.2619000519625843,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 3.2201999565586448,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.3686000388115644,
      "result_count": 10,
      "memory_ids": [
        5000,
        3904,
        1300,
        8,
        708,
        3404,
        4200,
        8004,
        5500,
        9600
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 4.147799976635724,
      "result_count": 10,
      "memory_ids": [
        5000,
        3904,
        1300,
        8,
        708,
        3404,
        4200,
        8004,
        5500,
        9600
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 3.7988999974913895,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.457799972034991,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.092099981382489,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "warmup",
      "elapsed_ms": 2.530300000216812,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.1034000092186034,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.2698999964632094,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 3.569799999240786,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.7548000109381974,
      "result_count": 10,
      "memory_ids": [
        7500,
        7100,
        7304,
        3004,
        7600,
        8000,
        7908,
        6900,
        5100,
        9108
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.137499967124313,
      "result_count": 10,
      "memory_ids": [
        7500,
        7100,
        7304,
        3004,
        7600,
        8000,
        7908,
        6900,
        5100,
        9108
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 2.196699962951243,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.3858000058680773,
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
      "elapsed_ms": 2.6360999909229577,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "warmup",
      "elapsed_ms": 2.5833999970927835,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.313599979970604,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.168000024743378,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 3.44180001411587,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.0619000317528844,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.97949998639524,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "warmup",
      "elapsed_ms": 3.1208000145852566,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.741799980867654,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.203400003258139,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "warmup",
      "elapsed_ms": 3.285999991931021,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.820399997290224,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.7135999989695847,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 2.9328999808058143,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.9019000357948244,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.052300016861409,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "warmup",
      "elapsed_ms": 2.6757000014185905,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.974200004246086,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.126299998257309,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 3.4774999949149787,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.905300003476441,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.843499998562038,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 3.597699978854507,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.8707999736070633,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.845000009983778,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "warmup",
      "elapsed_ms": 2.895899990107864,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.3644000068306923,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.1555999885313213,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 3.063299984205514,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.0509000062011182,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.153499972540885,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 3.1997999758459628,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.5143999848514795,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.2556999940425158,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "warmup",
      "elapsed_ms": 2.9386000242084265,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.798600005917251,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.7147000073455274,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 2.890900010243058,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.889399998821318,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.8940000338479877,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 3.274999966379255,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.223600040655583,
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
      "elapsed_ms": 3.451000025961548,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "warmup",
      "elapsed_ms": 3.8853000150993466,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 5.369600025005639,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.798300003632903,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "small_tenant",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "warmup",
      "elapsed_ms": 2.724400022998452,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "small_tenant",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.7682000072672963,
      "result_count": 10,
      "memory_ids": [
        40,
        6040,
        4240,
        640,
        6640,
        8440,
        7240,
        1240,
        1840,
        5440
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "small_tenant",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.689399989321828,
      "result_count": 10,
      "memory_ids": [
        40,
        6040,
        4240,
        640,
        6640,
        8440,
        7240,
        1240,
        1840,
        5440
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 8.08349996805191,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 8.502100012265146,
      "result_count": 10,
      "memory_ids": [
        0,
        9309,
        6700,
        5802,
        8501,
        1405,
        6600,
        5702,
        1400,
        5606
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 7.1217999793589115,
      "result_count": 10,
      "memory_ids": [
        0,
        9309,
        6700,
        5802,
        8501,
        1405,
        6600,
        5702,
        1400,
        5606
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "warmup",
      "elapsed_ms": 3.893400018569082,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.0776000348851085,
      "result_count": 10,
      "memory_ids": [
        10,
        7410,
        8130,
        7120,
        5430,
        1820,
        8220,
        7730,
        9520,
        7220
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.4582000225782394,
      "result_count": 10,
      "memory_ids": [
        10,
        7410,
        8130,
        7120,
        5430,
        1820,
        8220,
        7730,
        9520,
        7220
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "warmup",
      "elapsed_ms": 2.6342999772168696,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.85950000397861,
      "result_count": 10,
      "memory_ids": [
        40,
        6040,
        4240,
        640,
        6640,
        8440,
        7240,
        1240,
        1840,
        5440
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.1720000077039003,
      "result_count": 10,
      "memory_ids": [
        40,
        6040,
        4240,
        640,
        6640,
        8440,
        7240,
        1240,
        1840,
        5440
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 3.6647000233642757,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.708599960897118,
      "result_count": 10,
      "memory_ids": [
        833,
        5533,
        7323,
        2313,
        7113,
        7423,
        1713,
        3913,
        633,
        8213
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.8729000370949507,
      "result_count": 10,
      "memory_ids": [
        833,
        5533,
        7323,
        2313,
        7113,
        7423,
        1713,
        3913,
        633,
        8213
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "warmup",
      "elapsed_ms": 2.1114000119268894,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.6702000070363283,
      "result_count": 10,
      "memory_ids": [
        1666,
        466,
        5266,
        3466,
        4066,
        2866,
        9466,
        4666,
        7066,
        6466
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.042600011918694,
      "result_count": 10,
      "memory_ids": [
        1666,
        466,
        5266,
        3466,
        4066,
        2866,
        9466,
        4666,
        7066,
        6466
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 6.474299996625632,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 4.726900020614266,
      "result_count": 10,
      "memory_ids": [
        2500,
        3108,
        8209,
        2801,
        9905,
        8,
        3607,
        8101,
        4903,
        9100
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 4.9007999477908015,
      "result_count": 10,
      "memory_ids": [
        2500,
        3108,
        8209,
        2801,
        9905,
        8,
        3607,
        8101,
        4903,
        9100
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 3.494500007946044,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 4.632199998013675,
      "result_count": 10,
      "memory_ids": [
        3333,
        3113,
        8223,
        1933,
        633,
        1513,
        1023,
        723,
        2733,
        8623
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.913599950261414,
      "result_count": 10,
      "memory_ids": [
        3333,
        3113,
        8223,
        1933,
        633,
        1513,
        1023,
        723,
        2733,
        8623
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "warmup",
      "elapsed_ms": 2.319499966688454,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.027599955908954,
      "result_count": 10,
      "memory_ids": [
        4166,
        6566,
        5966,
        7166,
        8966,
        5366,
        2966,
        1766,
        4766,
        9566
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.021999971475452,
      "result_count": 10,
      "memory_ids": [
        4166,
        6566,
        5966,
        7166,
        8966,
        5366,
        2966,
        1766,
        4766,
        9566
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 5.539199977647513,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 4.9353999784216285,
      "result_count": 10,
      "memory_ids": [
        5000,
        2407,
        2102,
        1303,
        3904,
        2103,
        1300,
        409,
        2706,
        1406
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 12.44979997863993,
      "result_count": 10,
      "memory_ids": [
        5000,
        2407,
        2102,
        1303,
        3904,
        2103,
        1300,
        409,
        2706,
        1406
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 3.584399993997067,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.733100020326674,
      "result_count": 10,
      "memory_ids": [
        5833,
        3613,
        8933,
        9323,
        5523,
        5023,
        2913,
        5513,
        7333,
        433
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.9966000001877546,
      "result_count": 10,
      "memory_ids": [
        5833,
        3613,
        8933,
        9323,
        5523,
        5023,
        2913,
        5513,
        7333,
        433
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "warmup",
      "elapsed_ms": 2.305599977262318,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.7840000111609697,
      "result_count": 10,
      "memory_ids": [
        6666,
        9666,
        666,
        6066,
        3066,
        9066,
        7866,
        5466,
        4266,
        66
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.8555000317282975,
      "result_count": 10,
      "memory_ids": [
        6666,
        9666,
        666,
        6066,
        3066,
        9066,
        7866,
        5466,
        4266,
        66
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 5.40490000275895,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 4.772000014781952,
      "result_count": 10,
      "memory_ids": [
        7500,
        1402,
        7100,
        9302,
        2206,
        502,
        7304,
        9209,
        1907,
        4402
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 6.0273000271990895,
      "result_count": 10,
      "memory_ids": [
        7500,
        1402,
        7100,
        9302,
        2206,
        502,
        7304,
        9209,
        1907,
        4402
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 2.9974000062793493,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.0470999772660434,
      "result_count": 10,
      "memory_ids": [
        8333,
        5523,
        3833,
        5223,
        9223,
        9513,
        5323,
        2113,
        9333,
        1333
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.0059999553486705,
      "result_count": 10,
      "memory_ids": [
        8333,
        5523,
        3833,
        5223,
        9223,
        9513,
        5323,
        2113,
        9333,
        1333
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "warmup",
      "elapsed_ms": 2.11419997503981,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.4618000024929643,
      "result_count": 10,
      "memory_ids": [
        9166,
        6766,
        2566,
        1366,
        4366,
        3166,
        3766,
        7366,
        7966,
        4966
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.072799950838089,
      "result_count": 10,
      "memory_ids": [
        9166,
        6766,
        2566,
        1366,
        4366,
        3166,
        3766,
        7366,
        7966,
        4966
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 3.9693000144325197,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 4.658400022890419,
      "result_count": 10,
      "memory_ids": [
        0,
        6700,
        6600,
        1400,
        3708,
        2008,
        604,
        2800,
        5008,
        8600
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 4.5826000277884305,
      "result_count": 10,
      "memory_ids": [
        0,
        6700,
        6600,
        1400,
        3708,
        2008,
        604,
        2800,
        5008,
        8600
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "warmup",
      "elapsed_ms": 3.3546999911777675,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.4694999922066927,
      "result_count": 10,
      "memory_ids": [
        7120,
        1820,
        8220,
        9520,
        7220,
        8620,
        4120,
        9820,
        6120,
        3120
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 4.626900015864521,
      "result_count": 10,
      "memory_ids": [
        7120,
        1820,
        8220,
        9520,
        7220,
        8620,
        4120,
        9820,
        6120,
        3120
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "warmup",
      "elapsed_ms": 2.86400003824383,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.417200001422316,
      "result_count": 10,
      "memory_ids": [
        40,
        6040,
        4240,
        640,
        6640,
        8440,
        7240,
        1240,
        1840,
        5440
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 4.96190000558272,
      "result_count": 10,
      "memory_ids": [
        40,
        6040,
        4240,
        640,
        6640,
        8440,
        7240,
        1240,
        1840,
        5440
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 1.9101999932900071,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 1.9957000040449202,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 5.671899998560548,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "warmup",
      "elapsed_ms": 3.6841999972239137,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.145900041796267,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 1.977299980353564,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 4.114000010304153,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.2465000404044986,
      "result_count": 10,
      "memory_ids": [
        2500,
        3108,
        8,
        9100,
        8200,
        4308,
        1608,
        1600,
        3700,
        2200
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.3006000448949635,
      "result_count": 10,
      "memory_ids": [
        2500,
        3108,
        8,
        9100,
        8200,
        4308,
        1608,
        1600,
        3700,
        2200
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 2.024899993557483,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.360299986321479,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 1.9826999632641673,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "warmup",
      "elapsed_ms": 1.6534999595023692,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 1.8970000091940165,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.161700034979731,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 3.270299988798797,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 4.3002000311389565,
      "result_count": 10,
      "memory_ids": [
        5000,
        3904,
        1300,
        8,
        708,
        3404,
        4200,
        8004,
        5500,
        9600
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.2455999753437936,
      "result_count": 10,
      "memory_ids": [
        5000,
        3904,
        1300,
        8,
        708,
        3404,
        4200,
        8004,
        5500,
        9600
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 2.2403000039048493,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.3475000052712858,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 1.8478999845683575,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "warmup",
      "elapsed_ms": 3.833099966868758,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 1.900100032798946,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.6435999791137874,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 3.0335999908857048,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 4.278099979273975,
      "result_count": 10,
      "memory_ids": [
        7500,
        7100,
        7304,
        3004,
        7600,
        8000,
        7908,
        6900,
        5100,
        9108
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.8783000307157636,
      "result_count": 10,
      "memory_ids": [
        7500,
        7100,
        7304,
        3004,
        7600,
        8000,
        7908,
        6900,
        5100,
        9108
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 1.8427000031806529,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.077299985103309,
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
      "elapsed_ms": 2.2124999668449163,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "warmup",
      "elapsed_ms": 3.4915999858640134,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.403500024229288,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 1.778900041244924,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 2.6800999767147005,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.8570999749936163,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.5239000096917152,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "warmup",
      "elapsed_ms": 2.6400999631732702,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.193399985320866,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.659200039692223,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "warmup",
      "elapsed_ms": 3.38260002899915,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.421800047159195,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.7394000100903213,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 3.4152999869547784,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.6996000087819993,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.475299988873303,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "warmup",
      "elapsed_ms": 3.015899972524494,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 4.85680002020672,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.641499973833561,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 4.470299987588078,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.718399977311492,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.7881000423803926,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 2.566999988630414,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 4.102399980183691,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.848999971523881,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "warmup",
      "elapsed_ms": 3.328600025270134,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.1657000072300434,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 4.114099952857941,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 3.102599992416799,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.1024000491015613,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.551499976310879,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 2.937800018116832,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 4.427199950441718,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.472299966029823,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "warmup",
      "elapsed_ms": 3.4011000534519553,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 5.042599979788065,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.881899999920279,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 3.7614000029861927,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.5439999774098396,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.0691000283695757,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 2.4921000003814697,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.933999989181757,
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
      "elapsed_ms": 2.6495999773032963,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "warmup",
      "elapsed_ms": 3.4892000257968903,
      "result_count": 0
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.5139000499621034,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 4.519799957051873,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "small_tenant",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "warmup",
      "elapsed_ms": 2.6725000352598727,
      "result_count": 10
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "small_tenant",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.1987000363878906,
      "result_count": 10,
      "memory_ids": [
        40,
        6040,
        4240,
        640,
        6640,
        8440,
        7240,
        1240,
        1840,
        5440
      ]
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "small_tenant",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.4142999900504947,
      "result_count": 10,
      "memory_ids": [
        40,
        6040,
        4240,
        640,
        6640,
        8440,
        7240,
        1240,
        1840,
        5440
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 7.555900025181472,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 8.49249999737367,
      "result_count": 10,
      "memory_ids": [
        0,
        9309,
        6700,
        5802,
        8501,
        1405,
        6600,
        5702,
        1400,
        5606
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 7.343699980992824,
      "result_count": 10,
      "memory_ids": [
        0,
        9309,
        6700,
        5802,
        8501,
        1405,
        6600,
        5702,
        1400,
        5606
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "warmup",
      "elapsed_ms": 4.017699975520372,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.277100040577352,
      "result_count": 10,
      "memory_ids": [
        10,
        7410,
        8130,
        7120,
        5430,
        1820,
        8220,
        7730,
        9520,
        7220
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.088700002990663,
      "result_count": 10,
      "memory_ids": [
        10,
        7410,
        8130,
        7120,
        5430,
        1820,
        8220,
        7730,
        9520,
        7220
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "warmup",
      "elapsed_ms": 3.228000015951693,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.206499979365617,
      "result_count": 10,
      "memory_ids": [
        40,
        6040,
        4240,
        640,
        6640,
        8440,
        7240,
        1240,
        1840,
        5440
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.982799953315407,
      "result_count": 10,
      "memory_ids": [
        40,
        6040,
        4240,
        640,
        6640,
        8440,
        7240,
        1240,
        1840,
        5440
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 3.5549000022001565,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.919199992902577,
      "result_count": 10,
      "memory_ids": [
        833,
        5533,
        7323,
        2313,
        7113,
        7423,
        1713,
        3913,
        633,
        8213
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 4.1955000488087535,
      "result_count": 10,
      "memory_ids": [
        833,
        5533,
        7323,
        2313,
        7113,
        7423,
        1713,
        3913,
        633,
        8213
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "warmup",
      "elapsed_ms": 2.102099999319762,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.036100020632148,
      "result_count": 10,
      "memory_ids": [
        1666,
        466,
        5266,
        3466,
        4066,
        2866,
        9466,
        4666,
        7066,
        6466
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.6833000485785306,
      "result_count": 10,
      "memory_ids": [
        1666,
        466,
        5266,
        3466,
        4066,
        2866,
        9466,
        4666,
        7066,
        6466
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 6.203899974934757,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 6.182099983561784,
      "result_count": 10,
      "memory_ids": [
        2500,
        3108,
        8209,
        2801,
        9905,
        8,
        3607,
        8101,
        4903,
        9100
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 4.816100001335144,
      "result_count": 10,
      "memory_ids": [
        2500,
        3108,
        8209,
        2801,
        9905,
        8,
        3607,
        8101,
        4903,
        9100
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 4.133999987971038,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 7.036100025288761,
      "result_count": 10,
      "memory_ids": [
        3333,
        3113,
        8223,
        1933,
        633,
        1513,
        1023,
        723,
        2733,
        8623
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 4.5285000232979655,
      "result_count": 10,
      "memory_ids": [
        3333,
        3113,
        8223,
        1933,
        633,
        1513,
        1023,
        723,
        2733,
        8623
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "warmup",
      "elapsed_ms": 3.6285000387579203,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.277899988461286,
      "result_count": 10,
      "memory_ids": [
        4166,
        6566,
        5966,
        7166,
        8966,
        5366,
        2966,
        1766,
        4766,
        9566
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.2598000252619386,
      "result_count": 10,
      "memory_ids": [
        4166,
        6566,
        5966,
        7166,
        8966,
        5366,
        2966,
        1766,
        4766,
        9566
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 5.233099975157529,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 5.780600011348724,
      "result_count": 10,
      "memory_ids": [
        5000,
        2407,
        2102,
        1303,
        3904,
        2103,
        1300,
        409,
        2706,
        1406
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 5.174299993086606,
      "result_count": 10,
      "memory_ids": [
        5000,
        2407,
        2102,
        1303,
        3904,
        2103,
        1300,
        409,
        2706,
        1406
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 3.811499977018684,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 4.099699959624559,
      "result_count": 10,
      "memory_ids": [
        5833,
        3613,
        8933,
        9323,
        5523,
        5023,
        2913,
        5513,
        7333,
        433
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.772400028537959,
      "result_count": 10,
      "memory_ids": [
        5833,
        3613,
        8933,
        9323,
        5523,
        5023,
        2913,
        5513,
        7333,
        433
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "warmup",
      "elapsed_ms": 2.509400015696883,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.5268999743275344,
      "result_count": 10,
      "memory_ids": [
        6666,
        9666,
        666,
        6066,
        3066,
        9066,
        7866,
        5466,
        4266,
        66
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 1.947399985510856,
      "result_count": 10,
      "memory_ids": [
        6666,
        9666,
        666,
        6066,
        3066,
        9066,
        7866,
        5466,
        4266,
        66
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 5.237200006376952,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 6.185300007928163,
      "result_count": 10,
      "memory_ids": [
        7500,
        1402,
        7100,
        9302,
        2206,
        502,
        7304,
        9209,
        1907,
        4402
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 5.495699995663017,
      "result_count": 10,
      "memory_ids": [
        7500,
        1402,
        7100,
        9302,
        2206,
        502,
        7304,
        9209,
        1907,
        4402
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 3.4472999977879226,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 5.436200008261949,
      "result_count": 10,
      "memory_ids": [
        8333,
        5523,
        3833,
        5223,
        9223,
        9513,
        5323,
        2113,
        9333,
        1333
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.14839999191463,
      "result_count": 10,
      "memory_ids": [
        8333,
        5523,
        3833,
        5223,
        9223,
        9513,
        5323,
        2113,
        9333,
        1333
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "warmup",
      "elapsed_ms": 2.41650000680238,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.273600024636835,
      "result_count": 10,
      "memory_ids": [
        9166,
        6766,
        2566,
        1366,
        4366,
        3166,
        3766,
        7366,
        7966,
        4966
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.4627000093460083,
      "result_count": 10,
      "memory_ids": [
        9166,
        6766,
        2566,
        1366,
        4366,
        3166,
        3766,
        7366,
        7966,
        4966
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 3.536099975463003,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.7407000199891627,
      "result_count": 10,
      "memory_ids": [
        0,
        6700,
        6600,
        1400,
        3708,
        2008,
        604,
        2800,
        5008,
        8600
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 4.255899984855205,
      "result_count": 10,
      "memory_ids": [
        0,
        6700,
        6600,
        1400,
        3708,
        2008,
        604,
        2800,
        5008,
        8600
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "warmup",
      "elapsed_ms": 2.2470999974757433,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.414299979340285,
      "result_count": 10,
      "memory_ids": [
        7120,
        1820,
        8220,
        9520,
        7220,
        8620,
        4120,
        9820,
        6120,
        3120
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.686199964955449,
      "result_count": 10,
      "memory_ids": [
        7120,
        1820,
        8220,
        9520,
        7220,
        8620,
        4120,
        9820,
        6120,
        3120
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "warmup",
      "elapsed_ms": 4.334199998993427,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 1.9204000127501786,
      "result_count": 10,
      "memory_ids": [
        40,
        6040,
        4240,
        640,
        6640,
        8440,
        7240,
        1240,
        1840,
        5440
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.0268000080250204,
      "result_count": 10,
      "memory_ids": [
        40,
        6040,
        4240,
        640,
        6640,
        8440,
        7240,
        1240,
        1840,
        5440
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 1.9715999951586127,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 1.9957000040449202,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 1.9984000246040523,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "warmup",
      "elapsed_ms": 1.9792999955825508,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.2388999932445586,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.036399964708835,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 3.251900023315102,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.467799979262054,
      "result_count": 10,
      "memory_ids": [
        2500,
        3108,
        8,
        9100,
        8200,
        4308,
        1608,
        1600,
        3700,
        2200
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.3611999824643135,
      "result_count": 10,
      "memory_ids": [
        2500,
        3108,
        8,
        9100,
        8200,
        4308,
        1608,
        1600,
        3700,
        2200
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 4.5968000194989145,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 1.95870001334697,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.255000057630241,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "warmup",
      "elapsed_ms": 1.8014999805018306,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.119800017680973,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.174300025217235,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 3.6164000048302114,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.974799950607121,
      "result_count": 10,
      "memory_ids": [
        5000,
        3904,
        1300,
        8,
        708,
        3404,
        4200,
        8004,
        5500,
        9600
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.152000019326806,
      "result_count": 10,
      "memory_ids": [
        5000,
        3904,
        1300,
        8,
        708,
        3404,
        4200,
        8004,
        5500,
        9600
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 3.4856999991461635,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 1.93500000750646,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.0724000059999526,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "warmup",
      "elapsed_ms": 1.8819000106304884,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.2259000106714666,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 1.9233000348322093,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 4.363599990028888,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.5737999714910984,
      "result_count": 10,
      "memory_ids": [
        7500,
        7100,
        7304,
        3004,
        7600,
        8000,
        7908,
        6900,
        5100,
        9108
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.882999997586012,
      "result_count": 10,
      "memory_ids": [
        7500,
        7100,
        7304,
        3004,
        7600,
        8000,
        7908,
        6900,
        5100,
        9108
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 2.04620003933087,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.14830000186339,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 1.9002000335603952,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "warmup",
      "elapsed_ms": 2.7202999917790294,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 1.936199958436191,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.791800012346357,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 4.694800009019673,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 4.725200007669628,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.1420000013895333,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "warmup",
      "elapsed_ms": 3.4844999900087714,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 5.000900011509657,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.9799999902024865,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "warmup",
      "elapsed_ms": 4.5754999737255275,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.8362000486813486,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 4.094899981282651,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 2.8661999967880547,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.7678999942727387,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.097600012551993,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "warmup",
      "elapsed_ms": 3.1497000018134713,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.8440999924205244,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.799500012770295,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 4.454100038856268,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.278599993791431,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 4.536399967037141,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 5.353899963665754,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 4.278500040527433,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.334400011226535,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "warmup",
      "elapsed_ms": 2.951500006020069,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.027499944437295,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.5583999706432223,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 3.5616999957710505,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 5.345399957150221,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.195500001311302,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 3.1098999897949398,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.456899954471737,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.0885000014677644,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "warmup",
      "elapsed_ms": 3.836599993519485,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.6901000421494246,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.2997000380419195,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 3.1015999848023057,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.256900003179908,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.1207999563775957,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 3.3462000428698957,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 4.705699975602329,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.250200010370463,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "warmup",
      "elapsed_ms": 6.20800000615418,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 4.396200005430728,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.896699996199459,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "small_tenant",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "warmup",
      "elapsed_ms": 2.8577999910339713,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "small_tenant",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.704199985601008,
      "result_count": 10,
      "memory_ids": [
        40,
        6040,
        4240,
        640,
        6640,
        8440,
        7240,
        1240,
        1840,
        5440
      ]
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "small_tenant",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 4.607099981512874,
      "result_count": 10,
      "memory_ids": [
        40,
        6040,
        4240,
        640,
        6640,
        8440,
        7240,
        1240,
        1840,
        5440
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 6.5648999880068,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 6.1172000132501125,
      "result_count": 10,
      "memory_ids": [
        0,
        9309,
        6700,
        5802,
        8501,
        1405,
        6600,
        5702,
        1400,
        5606
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 6.880100001581013,
      "result_count": 10,
      "memory_ids": [
        0,
        9309,
        6700,
        5802,
        8501,
        1405,
        6600,
        5702,
        1400,
        5606
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "warmup",
      "elapsed_ms": 3.634900029283017,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 6.197399983648211,
      "result_count": 10,
      "memory_ids": [
        10,
        7410,
        8130,
        7120,
        5430,
        1820,
        8220,
        7730,
        9520,
        7220
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 5.038600007537752,
      "result_count": 10,
      "memory_ids": [
        10,
        7410,
        8130,
        7120,
        5430,
        1820,
        8220,
        7730,
        9520,
        7220
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "warmup",
      "elapsed_ms": 2.267500036396086,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.098200017120689,
      "result_count": 10,
      "memory_ids": [
        40,
        6040,
        4240,
        640,
        6640,
        8440,
        7240,
        1240,
        1840,
        5440
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.080800011754036,
      "result_count": 10,
      "memory_ids": [
        40,
        6040,
        4240,
        640,
        6640,
        8440,
        7240,
        1240,
        1840,
        5440
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 3.216399985831231,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.1722999992780387,
      "result_count": 10,
      "memory_ids": [
        833,
        5533,
        7323,
        2313,
        7113,
        7423,
        1713,
        3913,
        633,
        8213
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 6.106999993789941,
      "result_count": 10,
      "memory_ids": [
        833,
        5533,
        7323,
        2313,
        7113,
        7423,
        1713,
        3913,
        633,
        8213
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "warmup",
      "elapsed_ms": 2.2151999874040484,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.3520999820902944,
      "result_count": 10,
      "memory_ids": [
        1666,
        466,
        5266,
        3466,
        4066,
        2866,
        9466,
        4666,
        7066,
        6466
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.1026000031270087,
      "result_count": 10,
      "memory_ids": [
        1666,
        466,
        5266,
        3466,
        4066,
        2866,
        9466,
        4666,
        7066,
        6466
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 7.355800014920533,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 7.728299999143928,
      "result_count": 10,
      "memory_ids": [
        2500,
        3108,
        8209,
        2801,
        9905,
        8,
        3607,
        8101,
        4903,
        9100
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 8.393899945076555,
      "result_count": 10,
      "memory_ids": [
        2500,
        3108,
        8209,
        2801,
        9905,
        8,
        3607,
        8101,
        4903,
        9100
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 4.644300031941384,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.7063000490888953,
      "result_count": 10,
      "memory_ids": [
        3333,
        3113,
        8223,
        1933,
        633,
        1513,
        1023,
        723,
        2733,
        8623
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.1119000050239265,
      "result_count": 10,
      "memory_ids": [
        3333,
        3113,
        8223,
        1933,
        633,
        1513,
        1023,
        723,
        2733,
        8623
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "warmup",
      "elapsed_ms": 1.9465000368654728,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.9851000290364027,
      "result_count": 10,
      "memory_ids": [
        4166,
        6566,
        5966,
        7166,
        8966,
        5366,
        2966,
        1766,
        4766,
        9566
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.015799982473254,
      "result_count": 10,
      "memory_ids": [
        4166,
        6566,
        5966,
        7166,
        8966,
        5366,
        2966,
        1766,
        4766,
        9566
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 6.979700003284961,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 5.259900004602969,
      "result_count": 10,
      "memory_ids": [
        5000,
        2407,
        2102,
        1303,
        3904,
        2103,
        1300,
        409,
        2706,
        1406
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 6.619699997827411,
      "result_count": 10,
      "memory_ids": [
        5000,
        2407,
        2102,
        1303,
        3904,
        2103,
        1300,
        409,
        2706,
        1406
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 4.766800033394247,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.7641999660991132,
      "result_count": 10,
      "memory_ids": [
        5833,
        3613,
        8933,
        9323,
        5523,
        5023,
        2913,
        5513,
        7333,
        433
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.078600042499602,
      "result_count": 10,
      "memory_ids": [
        5833,
        3613,
        8933,
        9323,
        5523,
        5023,
        2913,
        5513,
        7333,
        433
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "warmup",
      "elapsed_ms": 2.200299990363419,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 1.9774000393226743,
      "result_count": 10,
      "memory_ids": [
        6666,
        9666,
        666,
        6066,
        3066,
        9066,
        7866,
        5466,
        4266,
        66
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.535500029101968,
      "result_count": 10,
      "memory_ids": [
        6666,
        9666,
        666,
        6066,
        3066,
        9066,
        7866,
        5466,
        4266,
        66
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 9.143899951595813,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 4.868099989835173,
      "result_count": 10,
      "memory_ids": [
        7500,
        1402,
        7100,
        9302,
        2206,
        502,
        7304,
        9209,
        1907,
        4402
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 9.401100047398359,
      "result_count": 10,
      "memory_ids": [
        7500,
        1402,
        7100,
        9302,
        2206,
        502,
        7304,
        9209,
        1907,
        4402
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 5.071899970062077,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.2186000025831163,
      "result_count": 10,
      "memory_ids": [
        8333,
        5523,
        3833,
        5223,
        9223,
        9513,
        5323,
        2113,
        9333,
        1333
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 6.440400029532611,
      "result_count": 10,
      "memory_ids": [
        8333,
        5523,
        3833,
        5223,
        9223,
        9513,
        5323,
        2113,
        9333,
        1333
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "warmup",
      "elapsed_ms": 2.0124000147916377,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.0197999547235668,
      "result_count": 10,
      "memory_ids": [
        9166,
        6766,
        2566,
        1366,
        4366,
        3166,
        3766,
        7366,
        7966,
        4966
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 4.16930002393201,
      "result_count": 10,
      "memory_ids": [
        9166,
        6766,
        2566,
        1366,
        4366,
        3166,
        3766,
        7366,
        7966,
        4966
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 5.508200032636523,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 5.3177999798208475,
      "result_count": 10,
      "memory_ids": [
        0,
        6700,
        6600,
        1400,
        3708,
        2008,
        604,
        2800,
        5008,
        8600
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.610400017350912,
      "result_count": 10,
      "memory_ids": [
        0,
        6700,
        6600,
        1400,
        3708,
        2008,
        604,
        2800,
        5008,
        8600
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "warmup",
      "elapsed_ms": 6.087200017645955,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.079799993429333,
      "result_count": 10,
      "memory_ids": [
        7120,
        1820,
        8220,
        9520,
        7220,
        8620,
        4120,
        9820,
        6120,
        3120
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 4.440699995029718,
      "result_count": 10,
      "memory_ids": [
        7120,
        1820,
        8220,
        9520,
        7220,
        8620,
        4120,
        9820,
        6120,
        3120
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "warmup",
      "elapsed_ms": 4.528400022536516,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.329500042833388,
      "result_count": 10,
      "memory_ids": [
        40,
        6040,
        4240,
        640,
        6640,
        8440,
        7240,
        1240,
        1840,
        5440
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.120900015346706,
      "result_count": 10,
      "memory_ids": [
        40,
        6040,
        4240,
        640,
        6640,
        8440,
        7240,
        1240,
        1840,
        5440
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 1.7857999773696065,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 6.714900024235249,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.090599969960749,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "warmup",
      "elapsed_ms": 3.6087000044062734,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.5319000124000013,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.282799978274852,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 3.3180000027641654,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.3417000086046755,
      "result_count": 10,
      "memory_ids": [
        2500,
        3108,
        8,
        9100,
        8200,
        4308,
        1608,
        1600,
        3700,
        2200
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.9382000104524195,
      "result_count": 10,
      "memory_ids": [
        2500,
        3108,
        8,
        9100,
        8200,
        4308,
        1608,
        1600,
        3700,
        2200
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 4.700399993453175,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.14830000186339,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.7735999901778996,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "warmup",
      "elapsed_ms": 1.9029000541195273,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 1.892699976451695,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 1.9785999902524054,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 3.840200020931661,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 5.233899981249124,
      "result_count": 10,
      "memory_ids": [
        5000,
        3904,
        1300,
        8,
        708,
        3404,
        4200,
        8004,
        5500,
        9600
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 4.575500031933188,
      "result_count": 10,
      "memory_ids": [
        5000,
        3904,
        1300,
        8,
        708,
        3404,
        4200,
        8004,
        5500,
        9600
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 2.0955000072717667,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 1.957500004209578,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 4.626200010534376,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "warmup",
      "elapsed_ms": 2.294400008395314,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 1.8780999816954136,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.085299987811595,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 3.8495000335387886,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 6.151499983388931,
      "result_count": 10,
      "memory_ids": [
        7500,
        7100,
        7304,
        3004,
        7600,
        8000,
        7908,
        6900,
        5100,
        9108
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.562500001862645,
      "result_count": 10,
      "memory_ids": [
        7500,
        7100,
        7304,
        3004,
        7600,
        8000,
        7908,
        6900,
        5100,
        9108
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 2.1194000146351755,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.1745000267401338,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.628799993544817,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "warmup",
      "elapsed_ms": 1.8066000193357468,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.058400015812367,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.8095999732613564,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 4.20179998036474,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.9105999749153852,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 0,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.6376999923959374,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "warmup",
      "elapsed_ms": 4.088699992280453,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.0684000230394304,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 10,
      "user_id": "tenant-medium-00",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 7.221800042316318,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "warmup",
      "elapsed_ms": 3.6159000010229647,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.653199994005263,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 7.086800003889948,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 3.931300016120076,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.7359999949112535,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.8209999911487103,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "warmup",
      "elapsed_ms": 3.5396000021137297,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 7.130199985112995,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 1666,
      "user_id": "tenant-small-466",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 4.926600027829409,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 3.4786000032909214,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.9736999897286296,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 2500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 5.445900023914874,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 3.322899981867522,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 6.226399971637875,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 3333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 4.293799982406199,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "warmup",
      "elapsed_ms": 3.3833999768830836,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 5.915699992328882,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 4166,
      "user_id": "tenant-small-566",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 5.106800002977252,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 4.707499989308417,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 4.211499996017665,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 5000,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 4.591899982187897,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 4.0262999827973545,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 6.437700008973479,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 5833,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 4.253299965057522,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "warmup",
      "elapsed_ms": 3.5853000008501112,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 6.893399986438453,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 6666,
      "user_id": "tenant-small-066",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 4.219900001771748,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "warmup",
      "elapsed_ms": 5.389400001149625,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.828899993095547,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 7500,
      "user_id": "tenant-large",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.4238999942317605,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "warmup",
      "elapsed_ms": 3.2148000318557024,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 3.0135000124573708,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 8333,
      "user_id": "tenant-medium-03",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 3.040499985218048,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "warmup",
      "elapsed_ms": 3.580799966584891,
      "result_count": 0
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.9473999748006463,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "query_id": 9166,
      "user_id": "tenant-small-166",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 2.810999983921647,
      "result_count": 0,
      "memory_ids": []
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "small_tenant",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "warmup",
      "elapsed_ms": 2.2900000330992043,
      "result_count": 10
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "small_tenant",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 0,
      "elapsed_ms": 2.103600010741502,
      "result_count": 10,
      "memory_ids": [
        40,
        6040,
        4240,
        640,
        6640,
        8440,
        7240,
        1240,
        1840,
        5440
      ]
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "small_tenant",
      "query_id": 40,
      "user_id": "tenant-small-040",
      "kind": "measured",
      "repeat": 1,
      "elapsed_ms": 5.147400021087378,
      "result_count": 10,
      "memory_ids": [
        40,
        6040,
        4240,
        640,
        6640,
        8440,
        7240,
        1240,
        1840,
        5440
      ]
    }
  ],
  "throughput_samples": [
    {
      "index": "exact",
      "scenario": "unfiltered",
      "workers": 1,
      "queries": 28,
      "elapsed_seconds": 0.23122189997229725,
      "throughput_qps": 121.09579587121586
    },
    {
      "index": "exact",
      "scenario": "unfiltered",
      "workers": 4,
      "queries": 28,
      "elapsed_seconds": 0.09867410000879318,
      "throughput_qps": 283.76240571238884
    },
    {
      "index": "exact",
      "scenario": "category",
      "workers": 1,
      "queries": 28,
      "elapsed_seconds": 0.18408259999705479,
      "throughput_qps": 152.1056308442405
    },
    {
      "index": "exact",
      "scenario": "category",
      "workers": 4,
      "queries": 28,
      "elapsed_seconds": 0.08384390000719577,
      "throughput_qps": 333.95393102654987
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "workers": 1,
      "queries": 28,
      "elapsed_seconds": 0.1733758000191301,
      "throughput_qps": 161.49889429153612
    },
    {
      "index": "exact",
      "scenario": "category_tags",
      "workers": 4,
      "queries": 28,
      "elapsed_seconds": 0.08847299998160452,
      "throughput_qps": 316.48073430110674
    },
    {
      "index": "exact",
      "scenario": "small_tenant",
      "workers": 1,
      "queries": 2,
      "elapsed_seconds": 0.011458499997388572,
      "throughput_qps": 174.5429157791863
    },
    {
      "index": "exact",
      "scenario": "small_tenant",
      "workers": 4,
      "queries": 4,
      "elapsed_seconds": 0.016404699999839067,
      "throughput_qps": 243.8325601833158
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "workers": 1,
      "queries": 28,
      "elapsed_seconds": 0.17283599998336285,
      "throughput_qps": 162.00328636797468
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "unfiltered",
      "workers": 4,
      "queries": 28,
      "elapsed_seconds": 0.10530789999756962,
      "throughput_qps": 265.88698474327384
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "workers": 1,
      "queries": 28,
      "elapsed_seconds": 0.2871642000391148,
      "throughput_qps": 97.50519039694399
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category",
      "workers": 4,
      "queries": 28,
      "elapsed_seconds": 0.10672239999985322,
      "throughput_qps": 262.3629153770765
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "workers": 1,
      "queries": 28,
      "elapsed_seconds": 0.2547939000069164,
      "throughput_qps": 109.89274075729419
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "category_tags",
      "workers": 4,
      "queries": 28,
      "elapsed_seconds": 0.10830449999775738,
      "throughput_qps": 258.53034731317524
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "small_tenant",
      "workers": 1,
      "queries": 2,
      "elapsed_seconds": 0.015776499989442527,
      "throughput_qps": 126.77083011684338
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs40",
      "scenario": "small_tenant",
      "workers": 4,
      "queries": 4,
      "elapsed_seconds": 0.030128900019917637,
      "throughput_qps": 132.76289533821935
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "workers": 1,
      "queries": 28,
      "elapsed_seconds": 0.26192850002553314,
      "throughput_qps": 106.89940192560383
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "unfiltered",
      "workers": 4,
      "queries": 28,
      "elapsed_seconds": 0.08985610003583133,
      "throughput_qps": 311.60933969796844
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "workers": 1,
      "queries": 28,
      "elapsed_seconds": 0.26253389997873455,
      "throughput_qps": 106.6528932159543
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category",
      "workers": 4,
      "queries": 28,
      "elapsed_seconds": 0.08832300000358373,
      "throughput_qps": 317.01821721254817
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "workers": 1,
      "queries": 28,
      "elapsed_seconds": 0.22650400002021343,
      "throughput_qps": 123.61812593817882
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "category_tags",
      "workers": 4,
      "queries": 28,
      "elapsed_seconds": 0.09797449997859076,
      "throughput_qps": 285.7886491497126
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "small_tenant",
      "workers": 1,
      "queries": 2,
      "elapsed_seconds": 0.01637920003850013,
      "throughput_qps": 122.10608548029818
    },
    {
      "index": "aura78_hnsw_m16_efc64_efs100",
      "scenario": "small_tenant",
      "workers": 4,
      "queries": 4,
      "elapsed_seconds": 0.018863100034650415,
      "throughput_qps": 212.05422187510183
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "workers": 1,
      "queries": 28,
      "elapsed_seconds": 0.2680731000145897,
      "throughput_qps": 104.44912226730737
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "unfiltered",
      "workers": 4,
      "queries": 28,
      "elapsed_seconds": 0.09986020001815632,
      "throughput_qps": 280.3919879482428
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "workers": 1,
      "queries": 28,
      "elapsed_seconds": 0.2279419000260532,
      "throughput_qps": 122.83831975077715
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category",
      "workers": 4,
      "queries": 28,
      "elapsed_seconds": 0.08176149998325855,
      "throughput_qps": 342.45947060331906
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "workers": 1,
      "queries": 28,
      "elapsed_seconds": 0.27090850000968203,
      "throughput_qps": 103.35593013507994
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "category_tags",
      "workers": 4,
      "queries": 28,
      "elapsed_seconds": 0.09213900001486763,
      "throughput_qps": 303.8886898651157
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "small_tenant",
      "workers": 1,
      "queries": 2,
      "elapsed_seconds": 0.022143399983178824,
      "throughput_qps": 90.3203664080175
    },
    {
      "index": "aura78_ivfflat_lists5_probes2",
      "scenario": "small_tenant",
      "workers": 4,
      "queries": 4,
      "elapsed_seconds": 0.015124399971682578,
      "throughput_qps": 264.4733019153951
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "workers": 1,
      "queries": 28,
      "elapsed_seconds": 0.23931809997884557,
      "throughput_qps": 116.99909034241476
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "unfiltered",
      "workers": 4,
      "queries": 28,
      "elapsed_seconds": 0.10122930002398789,
      "throughput_qps": 276.5997590950936
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "workers": 1,
      "queries": 28,
      "elapsed_seconds": 0.20988720003515482,
      "throughput_qps": 133.40499084894253
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category",
      "workers": 4,
      "queries": 28,
      "elapsed_seconds": 0.11000799998873845,
      "throughput_qps": 254.52694352107454
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "workers": 1,
      "queries": 28,
      "elapsed_seconds": 0.24434169998858124,
      "throughput_qps": 114.59362033295388
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "category_tags",
      "workers": 4,
      "queries": 28,
      "elapsed_seconds": 0.08659700001589954,
      "throughput_qps": 323.3368360896924
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "small_tenant",
      "workers": 1,
      "queries": 2,
      "elapsed_seconds": 0.016772699949797243,
      "throughput_qps": 119.24138665726129
    },
    {
      "index": "aura78_ivfflat_lists10_probes8",
      "scenario": "small_tenant",
      "workers": 4,
      "queries": 4,
      "elapsed_seconds": 0.017083700047805905,
      "throughput_qps": 234.14131533606084
    }
  ]
}
```

## 10,000 vectors

| Execution | ANN index check | Scenario | Empty exact | Filter selectivity | Recall@10 | Underfill | p50 ms | p95 ms | p99 ms | Throughput QPS |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Exact baseline | N/A (exact baseline) | unfiltered | 0 | 1.0000 | 1.0000 | 0.0000 | 4.2050 | 6.2208 | 7.2103 | 1c=121.0958; 4c=283.7624 |
| Exact baseline | N/A (exact baseline) | category | 8 | 0.1810 | 1.0000 | 0.0000 | 2.6648 | 4.1165 | 4.2215 | 1c=152.1056; 4c=333.9539 |
| Exact baseline | N/A (exact baseline) | category_tags | 14 | 0.0000 | — | 0.0000 | 3.9424 | 6.6511 | 13.3120 | 1c=161.4989; 4c=316.4807 |
| Exact baseline | N/A (exact baseline) | small_tenant | 0 | 1.0000 | 1.0000 | 0.0000 | 1.9901 | 2.0032 | 2.0044 | 1c=174.5429; 4c=243.8326 |
| aura78_hnsw_m16_efc64_efs40 | NO | unfiltered | 0 | 1.0000 | 1.0000 | 0.0000 | 3.1221 | 6.4702 | 6.9846 | 1c=162.0033; 4c=265.8870 |
| aura78_hnsw_m16_efc64_efs40 | NO | category | 8 | 0.1810 | 1.0000 | 0.0000 | 2.4218 | 4.1055 | 6.0992 | 1c=97.5052; 4c=262.3629 |
| aura78_hnsw_m16_efc64_efs40 | NO | category_tags | 14 | 0.0000 | — | 0.0000 | 2.9768 | 3.4922 | 4.8687 | 1c=109.8927; 4c=258.5303 |
| aura78_hnsw_m16_efc64_efs40 | NO | small_tenant | 0 | 1.0000 | 1.0000 | 0.0000 | 2.7288 | 2.7643 | 2.7674 | 1c=126.7708; 4c=132.7629 |
| aura78_hnsw_m16_efc64_efs100 | NO | unfiltered | 0 | 1.0000 | 1.0000 | 0.0000 | 3.0624 | 8.0190 | 11.3839 | 1c=106.8994; 4c=311.6093 |
| aura78_hnsw_m16_efc64_efs100 | NO | category | 8 | 0.1810 | 1.0000 | 0.0000 | 3.0200 | 4.8557 | 5.4802 | 1c=106.6529; 4c=317.0182 |
| aura78_hnsw_m16_efc64_efs100 | NO | category_tags | 14 | 0.0000 | — | 0.0000 | 3.1341 | 4.7388 | 4.9924 | 1c=123.6181; 4c=285.7886 |
| aura78_hnsw_m16_efc64_efs100 | NO | small_tenant | 0 | 1.0000 | 1.0000 | 0.0000 | 2.3065 | 2.4035 | 2.4121 | 1c=122.1061; 4c=212.0542 |
| aura78_ivfflat_lists5_probes2 | NO | unfiltered | 0 | 1.0000 | 1.0000 | 0.0000 | 3.7279 | 7.2360 | 8.1823 | 1c=104.4491; 4c=280.3920 |
| aura78_ivfflat_lists5_probes2 | NO | category | 8 | 0.1810 | 1.0000 | 0.0000 | 2.2001 | 3.8332 | 4.1552 | 1c=122.8383; 4c=342.4595 |
| aura78_ivfflat_lists5_probes2 | NO | category_tags | 14 | 0.0000 | — | 0.0000 | 3.3956 | 4.9044 | 5.2524 | 1c=103.3559; 4c=303.8887 |
| aura78_ivfflat_lists5_probes2 | NO | small_tenant | 0 | 1.0000 | 1.0000 | 0.0000 | 3.6556 | 4.5120 | 4.5881 | 1c=90.3204; 4c=264.4733 |
| aura78_ivfflat_lists10_probes8 | NO | unfiltered | 0 | 1.0000 | 1.0000 | 0.0000 | 3.7353 | 8.1609 | 9.1292 | 1c=116.9991; 4c=276.5998 |
| aura78_ivfflat_lists10_probes8 | NO | category | 8 | 0.1810 | 1.0000 | 0.0000 | 2.7916 | 5.8597 | 6.5628 | 1c=133.4050; 4c=254.5269 |
| aura78_ivfflat_lists10_probes8 | NO | category_tags | 14 | 0.0000 | — | 0.0000 | 4.2157 | 7.1150 | 7.1971 | 1c=114.5936; 4c=323.3368 |
| aura78_ivfflat_lists10_probes8 | NO | small_tenant | 0 | 1.0000 | 1.0000 | 0.0000 | 3.6255 | 4.9952 | 5.1170 | 1c=119.2414; 4c=234.1413 |

Write overhead: `{"no_ann_index_insert_100_rows": {"commit_seconds": 0.017942600010428578, "execution_seconds": 0.2518527999636717}, "no_ann_index_vector_update_1000_rows": {"backup_seconds": 0.02084030001424253, "commit_seconds": 0.010925000009592623, "restore_seconds": 0.035486500011757016, "update_execution_seconds": 0.03351500001735985}}`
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
    "build_execution_seconds": 13.60134300001664,
    "build_commit_seconds": 0.0062144999974407256,
    "size_bytes": 81928192,
    "indexed_insert_100_rows": {
      "execution_seconds": 0.9577817000099458,
      "commit_seconds": 0.001366599986795336
    },
    "indexed_vector_update_1000_rows": {
      "backup_seconds": 0.025413500028662384,
      "update_execution_seconds": 2.2321730999974534,
      "restore_seconds": 2.2811856999760494,
      "commit_seconds": 0.00873260002117604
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
    "build_execution_seconds": 16.004884399997536,
    "build_commit_seconds": 0.023305999988224357,
    "size_bytes": 81928192,
    "indexed_insert_100_rows": {
      "execution_seconds": 0.7906809999840334,
      "commit_seconds": 0.0032068000291474164
    },
    "indexed_vector_update_1000_rows": {
      "backup_seconds": 0.019501800008583814,
      "update_execution_seconds": 2.8149374999920838,
      "restore_seconds": 2.982570799998939,
      "commit_seconds": 0.006274300045333803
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
    "identity": "ivfflat_lists5_probes2",
    "index_name": "aura78_ivfflat_lists5_probes2",
    "parameters": {
      "lists": 5,
      "probes": 2
    },
    "configuration_status": "completed",
    "build_execution_seconds": 0.9543047999613918,
    "build_commit_seconds": 0.015236500010360032,
    "size_bytes": 81969152,
    "indexed_insert_100_rows": {
      "execution_seconds": 0.1414148000185378,
      "commit_seconds": 0.0094513000221923
    },
    "indexed_vector_update_1000_rows": {
      "backup_seconds": 0.024798400001600385,
      "update_execution_seconds": 0.0823557999683544,
      "restore_seconds": 0.06401790003292263,
      "commit_seconds": 0.06737480004085228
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
    "identity": "ivfflat_lists10_probes8",
    "index_name": "aura78_ivfflat_lists10_probes8",
    "parameters": {
      "lists": 10,
      "probes": 8
    },
    "configuration_status": "completed",
    "build_execution_seconds": 1.0866714000003412,
    "build_commit_seconds": 0.01708159997360781,
    "size_bytes": 82010112,
    "indexed_insert_100_rows": {
      "execution_seconds": 0.16115659999195486,
      "commit_seconds": 0.0066152000217698514
    },
    "indexed_vector_update_1000_rows": {
      "backup_seconds": 0.021525099989958107,
      "update_execution_seconds": 0.12595640000654384,
      "restore_seconds": 0.12769170000683516,
      "commit_seconds": 0.011439000023528934
    },
    "valid": false,
    "invalid_scenarios": [
      "unfiltered",
      "category",
      "category_tags",
      "small_tenant"
    ]
  }
]
```
