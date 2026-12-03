#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

SCRIPT_DIR = Path(__file__).resolve().parent
ALLOWLIST = SCRIPT_DIR / "public_package_files.json"

FORBIDDEN_LITERAL = [
    "/home/atrott",
    "adamArchives",
    "/opt/workspace-ci",
    "/srv/workspace-ci",
    "/run/workspace-ci",
    "lambda-padataset",
    "Workspace Control",
    "Workspace Shell",
    "TASK_SHA_MISMATCH",
    "GH_TOKEN",
    "OPENAI_API_KEY",
    "gokhan-lambda-vector",
    ".tailca6171.ts.net",
]
SECRET_PATTERNS = [
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
]
TEXT_SUFFIXES = {
    ".md", ".txt", ".py", ".m", ".json", ".csv", ".tsv", ".yml", ".yaml",
    ".toml", ".ini", ".cfg", ".cff", ".tex", ".bib", ".sh"
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def load_allowlist() -> list[str]:
    data = json.loads(ALLOWLIST.read_text(encoding="utf-8"))
    files = data["files"]
    if files != sorted(files) or len(files) != len(set(files)):
        raise RuntimeError("Allowlist is not sorted/unique.")
    return files


def check_markdown_links(root: Path, rel: str, text: str) -> list[str]:
    base = (root / rel).parent
    broken = []
    for match in re.finditer(r"\]\(([^)]+)\)", text):
        raw = match.group(1).strip()
        if not raw or raw.startswith(("#", "http://", "https://", "mailto:")):
            continue
        raw = raw.split("#", 1)[0]
        candidate = (base / raw).resolve()
        try:
            candidate.relative_to(root)
        except ValueError:
            broken.append(raw)
            continue
        if not candidate.exists():
            broken.append(raw)
    return broken


def main() -> int:
    ap = argparse.ArgumentParser(description="Validate the curated public source/reproducibility package.")
    ap.add_argument("--package-root", type=Path, required=True)
    ap.add_argument("--require-publication-metadata", action="store_true")
    args = ap.parse_args()

    root = args.package_root.resolve()
    if not root.is_dir():
        raise RuntimeError(f"Package root not found: {root}")

    expected = set(load_allowlist())
    expected.add("PUBLIC_PACKAGE_MANIFEST.json")
    actual = set()
    for p in root.rglob("*"):
        if p.is_symlink():
            raise RuntimeError(f"Symlink found in package: {p}")
        if p.is_file():
            actual.add(p.relative_to(root).as_posix())
    if actual != expected:
        raise RuntimeError(
            f"Package file-set mismatch; missing={sorted(expected-actual)[:10]} "
            f"extra={sorted(actual-expected)[:10]}"
        )

    manifest_path = root / "PUBLIC_PACKAGE_MANIFEST.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    rows = manifest.get("files")
    if not isinstance(rows, list) or len(rows) != len(expected)-1:
        raise RuntimeError("Invalid package manifest row count.")
    manifest_paths = [r.get("path") for r in rows]
    if manifest_paths != sorted(expected - {"PUBLIC_PACKAGE_MANIFEST.json"}):
        raise RuntimeError("Package manifest paths do not exactly match the allowlist.")

    for row in rows:
        p = root / row["path"]
        if p.stat().st_size != int(row["size_bytes"]):
            raise RuntimeError(f"Package size mismatch: {row['path']}")
        if sha256_file(p) != row["sha256"]:
            raise RuntimeError(f"Package SHA-256 mismatch: {row['path']}")

    for rel in sorted(expected):
        if rel == "PUBLIC_PACKAGE_MANIFEST.json":
            continue
        p = root / rel
        if p.suffix.lower() not in TEXT_SUFFIXES:
            continue
        try:
            text = p.read_text(encoding="utf-8")
        except UnicodeDecodeError as exc:
            raise RuntimeError(f"Expected UTF-8 public text file is not decodable: {rel}") from exc
        for token in FORBIDDEN_LITERAL:
            if token in text:
                raise RuntimeError(f"Forbidden internal/local token {token!r} in {rel}")
        for pattern in SECRET_PATTERNS:
            if pattern.search(text):
                raise RuntimeError(f"Secret-like pattern {pattern.pattern!r} in {rel}")
        if p.suffix.lower() == ".md":
            broken = check_markdown_links(root, rel, text)
            if broken:
                raise RuntimeError(f"Broken package-relative links in {rel}: {broken[:10]}")

    if args.require_publication_metadata:
        license_path = root / "LICENSE"
        citation_path = root / "CITATION.cff"
        if not license_path.is_file():
            raise RuntimeError("Publication gate closed: approved LICENSE is absent.")
        if not citation_path.is_file():
            raise RuntimeError("Publication gate closed: final CITATION.cff is absent.")
        if "<" in citation_path.read_text(encoding="utf-8"):
            raise RuntimeError("Publication gate closed: CITATION.cff contains unresolved placeholders.")

    print(f"PUBLIC_PACKAGE_VALIDATION=PASS files={len(expected)-1}")
    if not args.require_publication_metadata:
        print("PUBLICATION_METADATA_GATE=NOT_REQUIRED_FOR_STAGING")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"PUBLIC_PACKAGE_VALIDATION=FAIL {exc}", file=sys.stderr)
        raise
