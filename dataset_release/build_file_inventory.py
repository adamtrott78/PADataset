#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import hashlib
import json
from pathlib import Path
import sys


COLUMNS = ("path", "size_bytes", "sha256")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(8 * 1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def is_within(path: Path, root: Path) -> bool:
    try:
        path.resolve().relative_to(root.resolve())
        return True
    except ValueError:
        return False


def enumerate_payload(root: Path) -> list[Path]:
    files = []
    for p in root.rglob("*"):
        if p.is_symlink():
            raise RuntimeError(f"Symlink not allowed in release payload: {p}")
        if p.is_file():
            files.append(p)
    return sorted(files, key=lambda p: p.relative_to(root).as_posix())


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Build a deterministic file-level SHA-256 inventory for a staged PADataset payload."
    )
    ap.add_argument("--payload-root", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True, help="Output CSV inventory.")
    ap.add_argument("--summary", type=Path, help="Optional JSON summary.")
    args = ap.parse_args()

    root = args.payload_root.resolve()
    out = args.out.resolve()
    summary = args.summary.resolve() if args.summary else None

    if not root.is_dir():
        raise RuntimeError(f"Payload root is not a directory: {root}")
    if is_within(out, root):
        raise RuntimeError("--out must be outside --payload-root to avoid self-inventory.")
    if summary and is_within(summary, root):
        raise RuntimeError("--summary must be outside --payload-root.")

    files = enumerate_payload(root)
    if not files:
        raise RuntimeError(f"Payload root contains no files: {root}")

    rows = []
    total = 0
    for path in files:
        rel = path.relative_to(root).as_posix()
        size = path.stat().st_size
        rows.append({"path": rel, "size_bytes": str(size), "sha256": sha256_file(path)})
        total += size

    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)

    manifest_sha = sha256_file(out)
    result = {
        "schema_version": 1,
        "file_count": len(rows),
        "total_bytes": total,
        "inventory_sha256": manifest_sha,
        "columns": list(COLUMNS),
    }
    if summary:
        summary.parent.mkdir(parents=True, exist_ok=True)
        summary.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")

    print(f"PAYLOAD_INVENTORY=PASS files={len(rows)} bytes={total}")
    print(f"INVENTORY_SHA256={manifest_sha}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"PAYLOAD_INVENTORY=FAIL {exc}", file=sys.stderr)
        raise
