#!/usr/bin/env python3
"""Stage only the sources needed to compile the journal draft from Overleaf's root."""
import argparse
import re
import shutil
from pathlib import Path

PAPER = Path(__file__).resolve().parents[1]
MANUSCRIPT = PAPER / "manuscript"
FIGURES = (
    "hero_dqnguard_geometry_pipeline_v4.pdf",
    "fig02_surrogate_dependence.pdf",
    "fig03_geometry_adaptive_regime.pdf",
    "fig04_residual_risk.pdf",
)
TABLES = ("t01_operating_comparison.tex", "t02_selector_comparison.tex")

def stage(dest):
    dest.mkdir(parents=True, exist_ok=False)

    def copy(source, name):
        target = dest / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)

    main = (MANUSCRIPT / "main.tex").read_text(encoding="utf-8")
    old = r"\graphicspath{{../figures/}}"
    if main.count(old) != 1:
        raise ValueError("Unexpected figure path in main.tex")
    (dest / "main.tex").write_text(main.replace(old, r"\graphicspath{{figures/}}"), encoding="utf-8")
    for name in ("IEEEtran.cls", "references.bib"):
        copy(MANUSCRIPT / name, name)

    sections = re.findall(r"\\input\{(sections/tdsc/[a-zA-Z0-9_]+)\}", main)
    if len(sections) != 9 or len(set(sections)) != 9:
        raise ValueError("Expected exactly nine unique manuscript sections")
    for stem in sections:
        name = stem + ".tex"
        copy(MANUSCRIPT / name, name)

    results = dest / "sections/tdsc/06_results.tex"
    current = results.read_text(encoding="utf-8")
    for name in TABLES:
        old = "{../tables/" + name + "}"
        if current.count(old) != 1:
            raise ValueError(f"Unexpected table input for {name}")
        current = current.replace(old, "{tables/" + name + "}")
        copy(PAPER / "tables" / name, "tables/" + name)
    results.write_text(current, encoding="utf-8")

    for name in FIGURES:
        copy(PAPER / "figures" / name, "figures/" + name)
    files = [p for p in dest.rglob("*") if p.is_file()]
    if len(files) != 18 or any(p.stat().st_size == 0 for p in files):
        raise ValueError("Overleaf source inventory mismatch")
    print(f"Staged {len(files)} files with main.tex at the archive root")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("out", type=Path)
    stage(parser.parse_args().out)
