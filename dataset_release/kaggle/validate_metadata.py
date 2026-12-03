#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys

PLACEHOLDER = re.compile(r"<[^>]+>")
ID_RE = re.compile(r"^[A-Za-z0-9_.-]+/[a-z0-9][a-z0-9-]{2,49}$")


def fail(message: str) -> None:
    raise RuntimeError(message)


def main() -> int:
    ap = argparse.ArgumentParser(description="Fail-closed preflight for Kaggle dataset-metadata.json.")
    ap.add_argument("metadata", type=Path)
    ap.add_argument("--staging-root", type=Path, help="If supplied, require declared resource paths to exist.")
    args = ap.parse_args()

    path = args.metadata.resolve()
    data = json.loads(path.read_text(encoding="utf-8"))
    raw = json.dumps(data, sort_keys=True)
    if PLACEHOLDER.search(raw):
        fail("Metadata still contains <placeholder> values.")

    title = data.get("title")
    if not isinstance(title, str) or not (6 <= len(title) <= 50):
        fail("Kaggle title must be 6..50 characters.")

    subtitle = data.get("subtitle")
    if subtitle is not None and (not isinstance(subtitle, str) or not (20 <= len(subtitle) <= 80)):
        fail("Kaggle subtitle, when present, must be 20..80 characters.")

    dataset_id = data.get("id")
    if not isinstance(dataset_id, str) or not ID_RE.match(dataset_id):
        fail("Kaggle id must be owner/slug with a 3..50 character lowercase slug.")

    licenses = data.get("licenses")
    if not isinstance(licenses, list) or len(licenses) != 1:
        fail("Kaggle metadata must contain exactly one approved license entry.")
    if not isinstance(licenses[0], dict) or not str(licenses[0].get("name", "")).strip():
        fail("Kaggle license entry must contain a non-empty name.")

    root = args.staging_root.resolve() if args.staging_root else None
    resources = data.get("resources", [])
    if resources is not None and not isinstance(resources, list):
        fail("resources must be an array when present.")
    for resource in resources or []:
        if not isinstance(resource, dict):
            fail("Each resource must be an object.")
        rel = resource.get("path")
        if not isinstance(rel, str) or not rel:
            fail("Each resource must have a path.")
        rp = Path(rel)
        if rp.is_absolute() or ".." in rp.parts:
            fail(f"Unsafe resource path: {rel}")
        if root and not (root / rp).is_file():
            fail(f"Declared Kaggle resource does not exist: {rel}")

    print(f"KAGGLE_METADATA=PASS id={dataset_id} resources={len(resources or [])}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"KAGGLE_METADATA=FAIL {exc}", file=sys.stderr)
        raise
