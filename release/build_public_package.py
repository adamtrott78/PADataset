#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import shutil
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
ALLOWLIST = ROOT / "release" / "public_package_files.json"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def load_files() -> list[str]:
    data = json.loads(ALLOWLIST.read_text(encoding="utf-8"))
    files = data.get("files")
    if not isinstance(files, list) or not files:
        raise RuntimeError("Allowlist contains no files.")
    if files != sorted(files):
        raise RuntimeError("Allowlist file list must be lexicographically sorted.")
    if len(files) != len(set(files)):
        raise RuntimeError("Allowlist contains duplicate paths.")
    return files


def safe_rel(value: str) -> Path:
    p = Path(value)
    if p.is_absolute() or ".." in p.parts or value.startswith(("/", "\\")):
        raise RuntimeError(f"Unsafe allowlist path: {value}")
    return p


def main() -> int:
    ap = argparse.ArgumentParser(description="Build the explicit PADataset/DQNGuard public source package.")
    ap.add_argument("--outdir", type=Path, required=True)
    ap.add_argument("--zip", dest="zip_path", type=Path)
    args = ap.parse_args()

    files = load_files()
    outdir = args.outdir.resolve()
    if outdir == ROOT or ROOT in outdir.parents and outdir == ROOT:
        raise RuntimeError("Refusing to use repository root as package output.")
    if outdir.exists():
        if any(outdir.iterdir()):
            raise RuntimeError(f"Output directory is not empty: {outdir}")
    else:
        outdir.mkdir(parents=True, exist_ok=True)

    manifest = []
    for rel_str in files:
        rel = safe_rel(rel_str)
        src = ROOT / rel
        if src.is_symlink():
            raise RuntimeError(f"Symlink is not allowed in public package: {rel_str}")
        if not src.is_file():
            raise RuntimeError(f"Allowlisted source file is missing: {rel_str}")
        dst = outdir / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        manifest.append({
            "path": rel.as_posix(),
            "size_bytes": dst.stat().st_size,
            "sha256": sha256_file(dst),
        })

    manifest_path = outdir / "PUBLIC_PACKAGE_MANIFEST.json"
    manifest_path.write_text(
        json.dumps({"schema_version": 1, "files": manifest}, indent=2) + "\n",
        encoding="utf-8",
    )

    if args.zip_path:
        zp = args.zip_path.resolve()
        zp.parent.mkdir(parents=True, exist_ok=True)
        if zp.exists():
            raise RuntimeError(f"ZIP already exists: {zp}")
        with zipfile.ZipFile(zp, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
            for p in sorted(x for x in outdir.rglob("*") if x.is_file()):
                zf.write(p, p.relative_to(outdir).as_posix())
        print(f"PUBLIC_PACKAGE_ZIP={zp}")

    print(f"PUBLIC_PACKAGE_BUILD=PASS files={len(manifest)}")
    print(f"PUBLIC_PACKAGE_MANIFEST={manifest_path}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"PUBLIC_PACKAGE_BUILD=FAIL {exc}", file=sys.stderr)
        raise
