#!/usr/bin/env python3
"""Report exact byte sizes for the frozen public-release feature cache.

Reads the committed SHA-256 manifest for one protocol and stats the matching
normal L=16384 files through the existing read-only evidence mount. No files
are created, modified, or hashed here; SHA-256 values are taken from the
already-frozen committed manifests.
"""

from __future__ import annotations

import argparse
from pathlib import Path

PROTOCOLS = ("wifi", "bluetooth", "zigbee")
CACHE_ROOT = Path(
    "local_artifacts/evidence/_feature_cache_nvme/len16384/norm/"
    "ota__ota_core_high_run01__high_run01"
)
MANIFEST_TEMPLATE = "dataset_release/checksums/feature_cache_16384_{protocol}.sha256"


def parse_manifest(path: Path) -> list[tuple[str, str]]:
    rows: list[tuple[str, str]] = []
    for lineno, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if not raw:
            continue
        try:
            digest, filename = raw.split("  ", 1)
        except ValueError as exc:
            raise SystemExit(f"{path}:{lineno}: malformed checksum row") from exc
        if len(digest) != 64 or any(ch not in "0123456789abcdef" for ch in digest):
            raise SystemExit(f"{path}:{lineno}: invalid sha256")
        if not filename or Path(filename).name != filename or "/" in filename or "\\" in filename:
            raise SystemExit(f"{path}:{lineno}: filename must be a basename")
        rows.append((digest, filename))
    if len(rows) != 120:
        raise SystemExit(f"{path}: expected 120 entries, found {len(rows)}")
    return rows


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--protocol", required=True, choices=PROTOCOLS)
    args = ap.parse_args()

    manifest = Path(MANIFEST_TEMPLATE.format(protocol=args.protocol))
    rows = parse_manifest(manifest)

    total = 0
    print("protocol\tbytes\tsha256\tfilename")
    for digest, filename in rows:
        target = CACHE_ROOT / filename
        if target.is_symlink() or not target.is_file():
            raise SystemExit(f"missing/non-regular cache file: {target}")
        size = target.stat().st_size
        total += size
        print(f"{args.protocol}\t{size}\t{digest}\t{filename}")

    print(f"# entries={len(rows)} total_bytes={total}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
