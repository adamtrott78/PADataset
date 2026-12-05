#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[3]
SOURCE = (
    ROOT
    / "docs/experiments/multisurrogate_dqnguard/results"
    / "all_seed_l2o_cell_summary_v1.csv"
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
METHODS = [
    ("DQNGuard", "dqnguard"),
    ("DQN-IDS-style", "dqn_ids_style"),
    ("VarMax", "varmax"),
]


def load_source() -> pd.DataFrame:
    df = pd.read_csv(SOURCE)
    required = {
        "target",
        "surrogate",
        "method",
        "n_reps",
        "uf1_mean",
        "uf1_sd",
    }
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    expected_methods = {name for name, _ in METHODS}
    actual_methods = set(df["method"])
    if actual_methods != expected_methods:
        raise ValueError(
            f"Unexpected methods: expected {sorted(expected_methods)}, "
            f"found {sorted(actual_methods)}"
        )

    if len(df) != 60:
        raise ValueError(f"Expected 60 rows (20 cells x 3 methods); found {len(df)}")
    if not df["n_reps"].eq(6).all():
        raise ValueError("Every method/cell row must aggregate exactly six reps")
    if df.duplicated(["target", "surrogate", "method"]).any():
        raise ValueError("Duplicate target/surrogate/method rows found")

    return df.copy()


def matrix_for(df: pd.DataFrame, method: str) -> pd.DataFrame:
    sub = df.loc[df["method"].eq(method)]
    if len(sub) != 20:
        raise ValueError(f"{method}: expected 20 directed cells; found {len(sub)}")

    mat = pd.DataFrame(np.nan, index=PA_ORDER, columns=PA_ORDER, dtype=float)
    for row in sub.itertuples(index=False):
        mat.loc[row.target, row.surrogate] = float(row.uf1_mean)
    return mat


def render_one(df: pd.DataFrame, method: str, slug: str) -> None:
    mat = matrix_for(df, method)
    labels = [PA_NAME[p] for p in PA_ORDER]

    fig, ax = plt.subplots(figsize=(3.45, 2.85))
    masked = np.ma.masked_invalid(mat.to_numpy(dtype=float))
    im = ax.imshow(masked, vmin=0.0, vmax=1.0, aspect="equal")

    ax.set_xticks(np.arange(len(PA_ORDER)))
    ax.set_yticks(np.arange(len(PA_ORDER)))
    ax.set_xticklabels(labels, rotation=35, ha="right", fontsize=7.4)
    ax.set_yticklabels(labels, fontsize=7.4)
    ax.set_xlabel("Surrogate-open class", fontsize=8)
    ax.set_ylabel("Target unknown class", fontsize=8)
    ax.set_title(method, fontsize=8.5)

    for i, target in enumerate(PA_ORDER):
        row = mat.loc[target].dropna()
        best_surrogate = row.idxmax()

        for j, surrogate in enumerate(PA_ORDER):
            value = mat.iloc[i, j]
            text = "—" if np.isnan(value) else f"{value:.2f}"
            weight = (
                "bold"
                if (not np.isnan(value) and surrogate == best_surrogate)
                else "normal"
            )
            ax.text(
                j,
                i,
                text,
                ha="center",
                va="center",
                fontsize=7.4,
                fontweight=weight,
            )

    cbar = fig.colorbar(im, ax=ax, fraction=0.048, pad=0.03)
    cbar.set_label("Unknown F1", fontsize=8)
    cbar.ax.tick_params(labelsize=7)
    ax.tick_params(which="both", length=0)

    for spine in ax.spines.values():
        spine.set_linewidth(0.6)

    fig.tight_layout(pad=0.25)
    pdf = OUTDIR / f"f02_{slug}_allseed_ts_uf1.pdf"
    png = OUTDIR / f"f02_{slug}_allseed_ts_uf1.png"
    fig.savefig(pdf, bbox_inches="tight")
    fig.savefig(png, dpi=300, bbox_inches="tight")
    plt.close(fig)

    print(f"WROTE={pdf}")
    print(f"WROTE={png}")


def main() -> None:
    OUTDIR.mkdir(parents=True, exist_ok=True)
    DATADIR.mkdir(parents=True, exist_ok=True)

    df = load_source()
    extract = df[
        [
            "target",
            "surrogate",
            "method",
            "n_reps",
            "uf1_mean",
            "uf1_sd",
        ]
    ].copy()
    extract.to_csv(DATADIR / "f02_three_method_allseed_ts_uf1.csv", index=False)

    for method, slug in METHODS:
        render_one(df, method, slug)

    print(f"SOURCE={SOURCE}")
    print(f"ROWS={len(df)}")
    print("REPS_PER_CELL=6")


if __name__ == "__main__":
    main()
