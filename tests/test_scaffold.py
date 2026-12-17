from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parents[1]

def test_required_directories_exist():
    for p in ["data/catalog", "code", "experiments", "models", "results", "docs", "reports", "scripts", "tests"]:
        assert (ROOT / p).is_dir()

def test_catalog_has_unique_ids():
    with (ROOT / "data/catalog/datasets.csv").open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    ids = [r["dataset_id"] for r in rows]
    assert len(ids) == len(set(ids))

def test_large_data_ignored():
    text = (ROOT / ".gitignore").read_text()
    assert "data/raw/" in text
    assert "*.tif" in text
    assert ".env" in text
