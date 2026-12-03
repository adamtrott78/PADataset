#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import hashlib
from pathlib import Path
import sys

DEFAULT_KAGGLE_MAX_BYTES = 200_000_000_000


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(8 * 1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def safe_rel(value: str) -> str:
    p = Path(value)
    if p.is_absolute() or ".." in p.parts or value.startswith(("/", "\\")):
        raise RuntimeError(f"Unsafe/non-relative inventory path: {value}")
    normalized = p.as_posix()
    if normalized in ("", "."):
        raise RuntimeError(f"Invalid inventory path: {value}")
    return normalized


def payload_files(root: Path) -> dict[str, Path]:
    out = {}
    for p in root.rglob("*"):
        if p.is_symlink():
            raise RuntimeError(f"Symlink not allowed in release payload: {p}")
        if p.is_file():
            rel = p.relative_to(root).as_posix()
            out[rel] = p
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description="Validate a PADataset payload against its file inventory.")
    ap.add_argument("--payload-root", type=Path, required=True)
    ap.add_argument("--inventory", type=Path, required=True)
    ap.add_argument(
        "--kaggle-max-bytes",
        type=int,
        default=DEFAULT_KAGGLE_MAX_BYTES,
        help="Current per-dataset uncompressed-byte ceiling used for staging validation.",
    )
    ap.add_argument("--skip-hash", action="store_true", help="Structure/size-only preflight; final validation must not use this.")
    args = ap.parse_args()

    root = args.payload_root.resolve()
    inv = args.inventory.resolve()
    if not root.is_dir():
        raise RuntimeError(f"Payload root is not a directory: {root}")
    if not inv.is_file():
        raise RuntimeError(f"Inventory does not exist: {inv}")

    rows = []
    with inv.open("r", encoding="utf-8", newline="") as f:
        r = csv.DictReader(f)
        expected = ["path", "size_bytes", "sha256"]
        if r.fieldnames != expected:
            raise RuntimeError(f"Inventory columns must be exactly {expected}; found {r.fieldnames}")
        for row in r:
            row["path"] = safe_rel(row["path"])
            rows.append(row)

    if not rows:
        raise RuntimeError("Inventory has no payload rows.")

    paths = [r["path"] for r in rows]
    if paths != sorted(paths):
        raise RuntimeError("Inventory rows are not sorted by path.")
    if len(paths) != len(set(paths)):
        raise RuntimeError("Inventory contains duplicate paths.")

    actual = payload_files(root)
    declared = set(paths)
    if declared != set(actual):
        missing = sorted(declared - set(actual))
        extra = sorted(set(actual) - declared)
        raise RuntimeError(f"Payload/inventory file-set mismatch; missing={missing[:10]} extra={extra[:10]}")

    total = 0
    for row in rows:
        p = actual[row["path"]]
        size = p.stat().st_size
        try:
            declared_size = int(row["size_bytes"])
        except ValueError as exc:
            raise RuntimeError(f"Non-integer size for {row['path']}") from exc
        if size != declared_size:
            raise RuntimeError(f"Size mismatch for {row['path']}: expected {declared_size}, found {size}")
        total += size
        digest = row["sha256"].lower()
        if len(digest) != 64 or any(c not in "0123456789abcdef" for c in digest):
            raise RuntimeError(f"Invalid SHA-256 field for {row['path']}")
        if not args.skip_hash:
            actual_digest = sha256_file(p)
            if actual_digest != digest:
                raise RuntimeError(
                    f"SHA-256 mismatch for {row['path']}: expected {digest}, found {actual_digest}"
                )

    if args.kaggle_max_bytes > 0 and total > args.kaggle_max_bytes:
        raise RuntimeError(
            f"Payload is {total} bytes, above staged Kaggle ceiling {args.kaggle_max_bytes}; "
            "partition the payload and validate each publication unit separately."
        )

    mode = "STRUCTURE_ONLY" if args.skip_hash else "FULL_HASH"
    print(f"PAYLOAD_VALIDATION=PASS mode={mode} files={len(rows)} bytes={total}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"PAYLOAD_VALIDATION=FAIL {exc}", file=sys.stderr)
        raise
