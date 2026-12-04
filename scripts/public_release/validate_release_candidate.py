#!/usr/bin/env python3
"""Run the non-publication PADataset release candidate checks in one bounded job."""

from __future__ import annotations

import json
from pathlib import Path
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

        template_path = ROOT / "dataset_release/kaggle/dataset-metadata.feature-cache.template.json"
        template = json.loads(template_path.read_text(encoding="utf-8"))

        # Unresolved publication template must fail closed.
        kg_unresolved = subprocess.run(
            [sys.executable, "dataset_release/kaggle/validate_metadata.py", str(template_path)],
            cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            check=False,
        )
        if kg_unresolved.returncode == 0 or "placeholder" not in kg_unresolved.stderr.lower():
            raise RuntimeError("Kaggle staging template did not fail closed on unresolved placeholders")

        # A synthetic, non-publishing resolution proves the staged metadata shape
        # and current CC-BY-4.0 token are accepted by our preflight.
        resolved = dict(template)
        resolved["id"] = "staging-user/padataset-dqnguard-feature-cache-16384"
        resolved["licenses"] = [{"name": "CC-BY-4.0"}]
        resolved_path = tmp / "dataset-metadata.resolved-synthetic.json"
        resolved_path.write_text(json.dumps(resolved, indent=2) + "\n", encoding="utf-8")
        kg_resolved = run(
            "dataset_release/kaggle/validate_metadata.py",
            str(resolved_path),
        )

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
        print(kg_resolved.stdout.strip())
        print("PUBLICATION_METADATA_GATE=CLOSED_AS_EXPECTED")
        print("KAGGLE_TEMPLATE_GATE=CLOSED_AS_EXPECTED")
        print("KAGGLE_SYNTHETIC_METADATA=PASS")
        print("FEATURE_CACHE_SUMMARY=PASS files=360 bytes=78583098208")
        print("PUBLIC_RELEASE_CANDIDATE_VALIDATION=PASS")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
