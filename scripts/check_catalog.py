#!/usr/bin/env python3
import csv
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "data/catalog/datasets.csv"
required = {"dataset_id", "title", "provider", "landing_url", "license", "data_nature", "status"}
with path.open(newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    missing = required - set(reader.fieldnames or [])
    if missing:
        raise SystemExit(f"Missing columns: {sorted(missing)}")
    rows = list(reader)

ids = [r["dataset_id"] for r in rows]
if len(ids) != len(set(ids)):
    raise SystemExit("Duplicate dataset_id found")
allowed = {"planned", "discovered", "downloaded", "checksum_verified", "metadata_verified", "processed", "validated", "archived"}
for r in rows:
    if r["status"] not in allowed:
        raise SystemExit(f"Invalid status for {r['dataset_id']}: {r['status']}")
print(f"Catalog OK: {len(rows)} datasets; unique IDs and valid statuses.")
