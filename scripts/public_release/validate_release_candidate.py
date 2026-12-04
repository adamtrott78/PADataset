#!/usr/bin/env python3
"""Run the non-publication PADataset release candidate checks in one bounded job."""

from __future__ import annotations

import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]

def run(*args: str, expect: int = 0) -> subprocess.CompletedProcess[str]:
    cp = subprocess.run(
        [sys.executable, *args],
        cwd=ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if cp.returncode != expect:
        raise RuntimeError(
            f"command failed rc={cp.returncode} expected={expect}: {args}\n"
            f"stdout:\n{cp.stdout}\nstderr:\n{cp.stderr}"
        )
    return cp

def main() -> int:
    with tempfile.TemporaryDirectory(prefix="padataset-public-release-") as td:
        tmp = Path(td)
        package = tmp / "package"
        repro = tmp / "repro"

        build = run("release/build_public_package.py", "--outdir", str(package))
        validate = run("release/validate_public_package.py", "--package-root", str(package))
        verify = run("reproducibility/reproduce_paper_assets.py", "--verify-only")
        reproduce = run("reproducibility/reproduce_paper_assets.py", "--outdir", str(repro))

        # Publication metadata must remain closed during staging.
        gate = subprocess.run(
            [sys.executable, "release/validate_public_package.py",
             "--package-root", str(package), "--require-publication-metadata"],
            cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            check=False,
        )
        if gate.returncode == 0:
            raise RuntimeError("publication metadata gate unexpectedly opened during staging")
        if "approved LICENSE is absent" not in gate.stderr:
            raise RuntimeError(f"unexpected publication-gate failure:\n{gate.stderr}")

        # Representation-specific Kaggle template must remain unresolved.
        kg = subprocess.run(
            [sys.executable, "dataset_release/kaggle/validate_metadata.py",
             "dataset_release/kaggle/dataset-metadata.feature-cache.template.json"],
            cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            check=False,
        )
        if kg.returncode == 0 or "placeholder" not in kg.stderr.lower():
            raise RuntimeError("Kaggle staging template did not fail closed on unresolved placeholders")

        summary = json.loads(
            (ROOT / "dataset_release/checksums/feature_cache_16384_sizes_summary.json")
            .read_text(encoding="utf-8")
        )
        if summary["total_files"] != 360 or summary["total_bytes"] != 78583098208:
            raise RuntimeError("frozen feature-cache summary mismatch")

        print(build.stdout.strip())
        print(validate.stdout.strip())
        print(verify.stdout.strip())
        print(reproduce.stdout.strip())
        print("PUBLICATION_METADATA_GATE=CLOSED_AS_EXPECTED")
        print("KAGGLE_TEMPLATE_GATE=CLOSED_AS_EXPECTED")
        print("FEATURE_CACHE_SUMMARY=PASS files=360 bytes=78583098208")
        print("PUBLIC_RELEASE_CANDIDATE_VALIDATION=PASS")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
