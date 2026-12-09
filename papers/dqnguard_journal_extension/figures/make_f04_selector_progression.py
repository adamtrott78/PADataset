#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


ROOT = Path(__file__).resolve().parents[3]
SOURCE = (
    ROOT
    / "docs/experiments/multisurrogate_dqnguard/results"
    / "final_method_comparison_v1.csv"
)
OUTDIR = ROOT / "papers/dqnguard_journal_extension/figures"
DATADIR = OUTDIR / "data"

ORDER = [
    "uniform_random_surrogate_expectation",
    "Rule_A",
    "Rule_B",
    "Rule_C",
    "Frozen_BC_margin_gate_v1",
    "BC_retrospective_meta_oracle",
    "Full_four_surrogate_oracle",
]

LABELS = {
    "uniform_random_surrogate_expectation": "Random",
    "Rule_A": "A",
    "Rule_B": "B",
    "Rule_C": "C",
    "Frozen_BC_margin_gate_v1": "B/C gate",
    "BC_retrospective_meta_oracle": "B/C\nmeta-oracle",
    "Full_four_surrogate_oracle": "Full\noracle",
}


def load_source() -> pd.DataFrame:
    df = pd.read_csv(SOURCE)
    sub = df.loc[df["method"].isin(ORDER)].copy()

    missing = [name for name in ORDER if name not in set(sub["method"])]
    if missing:
        raise ValueError(f"Missing progression rows: {missing}")
    if sub["method"].duplicated().any():
        raise ValueError("Duplicate progression rows found")

    sub["order"] = sub["method"].map({m: i for i, m in enumerate(ORDER)})
    sub = sub.sort_values("order").reset_index(drop=True)
    sub["label"] = sub["method"].map(LABELS)
    return sub


def main() -> None:
    OUTDIR.mkdir(parents=True, exist_ok=True)
    DATADIR.mkdir(parents=True, exist_ok=True)

    df = load_source()
    df[
        [
            "method",
            "role",
            "uf1_mean",
            "uf1_sd",
            "kr_mean",
            "kr_sd",
            "osr_macro_f1_mean",
            "osr_macro_f1_sd",
        ]
    ].to_csv(DATADIR / "f04_selector_progression.csv", index=False)

    fig, ax = plt.subplots(figsize=(6.6, 2.8))
    bars = ax.bar(df["label"], df["uf1_mean"])

    for bar, value, role in zip(bars, df["uf1_mean"], df["role"]):
        if role == "diagnostic_oracle":
            bar.set_hatch("//")
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            value,
            f"{value:.3f}",
            ha="center",
            va="bottom",
            fontsize=7.2,
        )

    ax.set_ylabel("Selected Unknown F1", fontsize=8)
    ax.set_ylim(0.60, 1.00)
    ax.tick_params(axis="x", labelsize=7.3)
    ax.tick_params(axis="y", labelsize=7)

    fig.tight_layout(pad=0.35)

    pdf = OUTDIR / "f04_selector_progression_uf1.pdf"
    png = OUTDIR / "f04_selector_progression_uf1.png"
    fig.savefig(pdf, bbox_inches="tight")
    fig.savefig(png, dpi=300, bbox_inches="tight")
    plt.close(fig)

    print(f"SOURCE={SOURCE}")
    print(f"ROWS={len(df)}")
    print(f"WROTE={pdf}")
    print(f"WROTE={png}")


if __name__ == "__main__":
    main()
