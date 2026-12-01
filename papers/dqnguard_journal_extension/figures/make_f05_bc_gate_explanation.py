#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


ROOT = Path(__file__).resolve().parents[3]
SOURCE = (
    ROOT
    / "docs/experiments/multisurrogate_dqnguard/results"
    / "bc_gate_explanation_v1.csv"
)
OUTDIR = ROOT / "papers/dqnguard_journal_extension/figures"
DATADIR = OUTDIR / "data"

PA_ORDER = ["PA1", "PA2", "PA3", "PA4", "PA8"]
PA_NAME = {
    "PA1": "Scan",
    "PA2": "Burst",
    "PA3": "Sustain",
    "PA4": "Hop",
    "PA8": "Replay",
}
FINAL_REFIT_THRESHOLD = 39.37067277177854


def load_source() -> pd.DataFrame:
    df = pd.read_csv(SOURCE)
    if len(df) != 30:
        raise ValueError(f"Expected 30 gate groups; found {len(df)}")
    if df.duplicated(["target", "rep"]).any():
        raise ValueError("Duplicate target/rep gate groups found")
    return df


def main() -> None:
    OUTDIR.mkdir(parents=True, exist_ok=True)
    DATADIR.mkdir(parents=True, exist_ok=True)

    df = load_source()
    df.to_csv(DATADIR / "f05_bc_gate_explanation.csv", index=False)

    fig, ax = plt.subplots(figsize=(6.4, 3.2))

    for target in PA_ORDER:
        sub = df.loc[df["target"].eq(target)]
        ax.scatter(
            sub["b_margin"],
            sub["delta_c_minus_b_uf1"],
            label=PA_NAME[target],
            s=30,
        )

    ax.axvline(FINAL_REFIT_THRESHOLD, linestyle="--", linewidth=1.0)
    ax.axhline(0.0, linestyle=":", linewidth=0.9)

    catastrophic = df.loc[
        (df["target"].eq("PA2") & df["rep"].eq("p0t1"))
        | (df["target"].eq("PA4") & df["rep"].eq("p0t1"))
    ]
    for row in catastrophic.itertuples(index=False):
        ax.annotate(
            f"{PA_NAME[row.target]} {row.rep}",
            (row.b_margin, row.delta_c_minus_b_uf1),
            xytext=(5, -12),
            textcoords="offset points",
            fontsize=7,
        )

    ax.set_xlabel("Rule-B top1 − top2 score margin", fontsize=8)
    ax.set_ylabel("Unknown F1(C) − Unknown F1(B)", fontsize=8)
    ax.tick_params(labelsize=7.2)
    ax.legend(fontsize=7, ncol=3, frameon=False)
    ax.text(
        FINAL_REFIT_THRESHOLD,
        ax.get_ylim()[1],
        "  gate threshold",
        va="top",
        fontsize=7,
    )

    fig.tight_layout(pad=0.35)

    pdf = OUTDIR / "f05_bc_gate_margin_vs_delta_uf1.pdf"
    png = OUTDIR / "f05_bc_gate_margin_vs_delta_uf1.png"
    fig.savefig(pdf, bbox_inches="tight")
    fig.savefig(png, dpi=300, bbox_inches="tight")
    plt.close(fig)

    print(f"SOURCE={SOURCE}")
    print(f"ROWS={len(df)}")
    print(f"THRESHOLD={FINAL_REFIT_THRESHOLD}")
    print(f"WROTE={pdf}")
    print(f"WROTE={png}")


if __name__ == "__main__":
    main()
