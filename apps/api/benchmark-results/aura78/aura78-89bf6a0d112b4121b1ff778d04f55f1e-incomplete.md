# AURA-78 vector search benchmark

Generated: 2026-12-15T05:32:56.279774+00:00
Run ID: `89bf6a0d112b4121b1ff778d04f55f1e`; status: **failed**
Started: `2026-12-15T05:32:56.279774+00:00`; ended: `2026-12-15T05:32:56.450794+00:00`
Environment: `{"client_cpu_count": 12, "client_platform": "Windows-11-10.0.26300-SP0", "database_server_cpu_count": null, "database_server_free_disk_bytes": null, "database_server_memory_bytes": null, "python_version": "3.13.15"}`
Measurement kind: `measured`; estimated values included: `False`.
Dataset seed: `7801`; query seed: `7801`.
Source control: `{"git_metadata_available": true, "source_revision": "14dcbd3e669fde71187f0c1e0686287c19a00c33", "working_tree_modified": true}`

This report contains measured values from this run. No acceptance threshold is applied.

Last completed stage: `None`

## Failure

```json
{
  "stage": "setup",
  "exception_type": "ValueError",
  "description": "500K/1M runs require separate capacity review and allow_high_volume=True."
}
```

## Cleanup

```json
{
  "schema_cleanup_attempted": false,
  "schema_cleanup_succeeded": null,
  "schema_cleanup_error": null,
  "engine_dispose_attempted": false,
  "engine_dispose_succeeded": null,
  "engine_dispose_error": null
}
```

## Execution progress

```json
{
  "current_stage": "setup",
  "last_successfully_completed_stage": null,
  "current_dataset_size": null,
  "current_index_configuration": null,
  "completed_dataset_configurations": [],
  "completed_index_configurations": [],
  "exact_ground_truth": [],
  "query_samples": [],
  "throughput_samples": []
}
```
