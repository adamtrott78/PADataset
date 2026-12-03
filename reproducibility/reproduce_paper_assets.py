#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
BINDINGS = ROOT / "reproducibility" / "frozen_sources.json"

FIGURE_SCRIPTS = [
    "papers/dqnguard_journal_extension/figures/make_f01_dqnguard_allseed_ts_uf1.py",
    "papers/dqnguard_journal_extension/figures/make_f02_three_method_allseed_ts_uf1.py",
    "papers/dqnguard_journal_extension/figures/make_f03_overall_120_method_comparison.py",
    "papers/dqnguard_journal_extension/figures/make_f04_selector_progression.py",
    "papers/dqnguard_journal_extension/figures/make_f05_bc_gate_explanation.py",
    "papers/dqnguard_journal_extension/figures/make_f06_per_target_bc_gate.py",
    "papers/dqnguard_journal_extension/figures/make_f07_selector_regret_rank.py",
    "papers/dqnguard_journal_extension/figures/make_f08_seed_responsiveness_choice_grid.py",
]
TABLE_SCRIPT = "papers/dqnguard_journal_extension/tables/make_core_tables.py"


def git_blob_sha(path: Path) -> str:
    data = path.read_bytes()
    h = hashlib.sha1()
    h.update(f"blob {len(data)}\0".encode("ascii"))
    h.update(data)
    return h.hexdigest()


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def load_bindings() -> dict:
    return json.loads(BINDINGS.read_text(encoding="utf-8"))


def verify_bindings(bindings: dict) -> list[dict]:
    verified = []
    for kind in ("sources", "generators"):
        for item in bindings[kind]:
            rel = item["path"]
            path = ROOT / rel
            if not path.is_file():
                raise RuntimeError(f"Missing frozen {kind[:-1]}: {rel}")
            actual = git_blob_sha(path)
            expected = item["git_blob_sha"]
            if actual != expected:
                raise RuntimeError(
                    f"Frozen binding mismatch for {rel}: expected {expected}, found {actual}"
                )
            verified.append(
                {
                    "kind": kind[:-1],
                    "path": rel,
                    "git_blob_sha": actual,
                    "sha256": sha256(path),
                    "bytes": path.stat().st_size,
                }
            )
    return verified


def dependency_versions() -> dict:
    out = {}
    for name in ("numpy", "pandas", "matplotlib"):
        try:
            out[name] = importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError:
            out[name] = None
    return out


def git_head() -> str | None:
    try:
        return subprocess.check_output(
            ["git", "-C", str(ROOT), "rev-parse", "HEAD"],
            text=True,
            stderr=subprocess.DEVNULL,
        ).strip()
    except Exception:
        return None


def copy_minimal_tree(temp_root: Path, bindings: dict) -> None:
    for kind in ("sources", "generators"):
        for item in bindings[kind]:
            rel = Path(item["path"])
            src = ROOT / rel
            dst = temp_root / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)


def run_generators(temp_root: Path) -> list[str]:
    env = os.environ.copy()
    env.setdefault("MPLBACKEND", "Agg")
    commands = []
    for rel in FIGURE_SCRIPTS + [TABLE_SCRIPT]:
        cmd = [sys.executable, str(temp_root / rel)]
        subprocess.run(cmd, cwd=temp_root, env=env, check=True)
        commands.append(" ".join(cmd))
    return commands


def collect_outputs(temp_root: Path, outdir: Path) -> list[dict]:
    sources = [
        (
            temp_root / "papers/dqnguard_journal_extension/figures",
            outdir / "figures",
            {".py"},
        ),
        (
            temp_root / "papers/dqnguard_journal_extension/tables",
            outdir / "tables",
            {".py"},
        ),
    ]
    generated = []
    for src_root, dst_root, skip_suffixes in sources:
        if not src_root.exists():
            continue
        for src in sorted(p for p in src_root.rglob("*") if p.is_file()):
            if src.suffix in skip_suffixes:
                continue
            rel = src.relative_to(src_root)
            dst = dst_root / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
            generated.append(
                {
                    "path": str(dst.relative_to(outdir)).replace("\\", "/"),
                    "sha256": sha256(dst),
                    "bytes": dst.stat().st_size,
                }
            )
    return generated


def prepare_outdir(outdir: Path, force: bool) -> None:
    if outdir.exists():
        if any(outdir.iterdir()):
            if not force:
                raise RuntimeError(
                    f"Output directory is not empty: {outdir}. Use --force to replace it."
                )
            shutil.rmtree(outdir)
    outdir.mkdir(parents=True, exist_ok=True)


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Reproduce frozen DQNGuard paper assets without modifying the source tree."
    )
    ap.add_argument(
        "--outdir",
        type=Path,
        default=ROOT / "reproducibility" / "out",
        help="Destination for generated public reproduction artifacts.",
    )
    ap.add_argument(
        "--verify-only",
        action="store_true",
        help="Verify frozen Git-blob bindings and exit without rendering.",
    )
    ap.add_argument(
        "--force",
        action="store_true",
        help="Replace a non-empty output directory.",
    )
    args = ap.parse_args()

    bindings = load_bindings()
    verified = verify_bindings(bindings)
    print(f"FROZEN_BINDINGS=PASS count={len(verified)}")

    if args.verify_only:
        return 0

    missing = [k for k, v in dependency_versions().items() if v is None]
    if missing:
        raise RuntimeError(
            "Missing render dependencies: "
            + ", ".join(missing)
            + ". Install reproducibility/requirements-render.txt."
        )

    outdir = args.outdir.resolve()
    prepare_outdir(outdir, args.force)

    with tempfile.TemporaryDirectory(prefix="dqnguard-repro-") as td:
        temp_root = Path(td)
        copy_minimal_tree(temp_root, bindings)
        commands = run_generators(temp_root)
        generated = collect_outputs(temp_root, outdir)

    if not generated:
        raise RuntimeError("No reproduction outputs were generated.")

    manifest = {
        "schema_version": 1,
        "source_repository_head": git_head(),
        "frozen_scientific_baseline": bindings["frozen_scientific_baseline"],
        "python": sys.version,
        "platform": platform.platform(),
        "dependencies": dependency_versions(),
        "verified_inputs_and_generators": verified,
        "commands": commands,
        "generated": generated,
    }
    manifest_path = outdir / "REPRODUCTION_MANIFEST.json"
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

    print(f"REPRODUCTION=PASS outputs={len(generated)}")
    print(f"MANIFEST={manifest_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
