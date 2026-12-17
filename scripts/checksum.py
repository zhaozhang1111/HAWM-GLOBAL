#!/usr/bin/env python3
import argparse
import hashlib
from pathlib import Path

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(8 * 1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Compute SHA-256 for HAWM data files.")
    parser.add_argument("paths", nargs="+", help="Files to checksum")
    args = parser.parse_args()
    for item in args.paths:
        p = Path(item)
        if not p.is_file():
            raise SystemExit(f"Not a file: {p}")
        print(f"{sha256(p)}  {p}  {p.stat().st_size}")
