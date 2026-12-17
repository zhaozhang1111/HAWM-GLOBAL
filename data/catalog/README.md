# Dataset catalog

`datasets.csv` is the human-readable inventory. `datasets.yaml` stores project-wide schema and harmonization rules.

Use one row per source dataset/version. For multi-file packages, maintain a separate file manifest with one row per file (relative path, bytes, SHA-256, band/layer, time, CRS, nodata). Do not mark a dataset `verified` until files have been downloaded and checked locally.

Allowed status values: `planned`, `discovered`, `downloaded`, `checksum_verified`, `metadata_verified`, `processed`, `validated`, `archived`.

Allowed `data_nature` values: `observation`, `administrative_statistic`, `model_estimate`, `reconstruction`, `scenario_projection`, `pretrained_model`.
