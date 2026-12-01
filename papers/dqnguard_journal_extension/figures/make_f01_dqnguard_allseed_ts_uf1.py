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

OUT_PDF = OUTDIR / "f01_dqnguard_allseed_ts_uf1.pdf"
OUT_PNG = OUTDIR / "f01_dqnguard_allseed_ts_uf1.png"
OUT_CSV = DATADIR / "f01_dqnguard_allseed_ts_uf1.csv"

PA_ORDER = ["PA1", "PA2", "PA3", "PA4", "PA8"]
PA_NAME = {
    "PA1": "Scan",
    "PA2": "Burst",
    "PA3": "Sustain",
    "PA4": "Hop",
    "PA8": "Replay",
}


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

    df = df.loc[df["method"].eq("DQNGuard")].copy()

    if len(df) != 20:
        raise ValueError(f"Expected 20 DQNGuard directed cells; found {len(df)}")
    if not df["n_reps"].eq(6).all():
        bad = df.loc[~df["n_reps"].eq(6), ["target", "surrogate", "n_reps"]]
        raise ValueError(f"Every cell must contain six reps:\n{bad}")
    if df.duplicated(["target", "surrogate"]).any():
        raise ValueError("Duplicate target/surrogate cells found")
    if (df["target"] == df["surrogate"]).any():
        raise ValueError("Diagonal target==surrogate cells are not valid L2O cells")
    if set(df["target"]) != set(PA_ORDER) or set(df["surrogate"]) != set(PA_ORDER):
        raise ValueError("Unexpected PA identity set")

    df["target_name"] = df["target"].map(PA_NAME)
    df["surrogate_name"] = df["surrogate"].map(PA_NAME)
    df["target_order"] = df["target"].map({p: i for i, p in enumerate(PA_ORDER)})
    df["surrogate_order"] = df["surrogate"].map({p: i for i, p in enumerate(PA_ORDER)})
    df = df.sort_values(["target_order", "surrogate_order"]).reset_index(drop=True)

    return df[
        [
            "target",
            "surrogate",
            "target_name",
            "surrogate_name",
            "n_reps",
            "uf1_mean",
            "uf1_sd",
        ]
    ]


def make_matrix(df: pd.DataFrame, value: str) -> pd.DataFrame:
    mat = pd.DataFrame(np.nan, index=PA_ORDER, columns=PA_ORDER, dtype=float)
    for row in df.itertuples(index=False):
        mat.loc[row.target, row.surrogate] = float(getattr(row, value))
    return mat


def render(df: pd.DataFrame) -> None:
    OUTDIR.mkdir(parents=True, exist_ok=True)
    DATADIR.mkdir(parents=True, exist_ok=True)

    df.to_csv(OUT_CSV, index=False)

    mean_mat = make_matrix(df, "uf1_mean")
    labels = [PA_NAME[p] for p in PA_ORDER]

    fig, ax = plt.subplots(figsize=(3.45, 2.85))

    data = mean_mat.to_numpy(dtype=float)
    masked = np.ma.masked_invalid(data)
    im = ax.imshow(masked, vmin=0.0, vmax=1.0, aspect="equal")

    ax.set_xticks(np.arange(len(PA_ORDER)))
    ax.set_yticks(np.arange(len(PA_ORDER)))
    ax.set_xticklabels(labels, rotation=35, ha="right", fontsize=7.4)
    ax.set_yticklabels(labels, fontsize=7.4)
    ax.set_xlabel("Surrogate-open class", fontsize=8)
    ax.set_ylabel("Target unknown class", fontsize=8)

    for i, target in enumerate(PA_ORDER):
        row = mean_mat.loc[target].dropna()
        best_surrogate = row.idxmax()

        for j, surrogate in enumerate(PA_ORDER):
            value = mean_mat.iloc[i, j]
            if np.isnan(value):
                text = "—"
                weight = "normal"
            else:
                text = f"{value:.2f}"
                weight = "bold" if surrogate == best_surrogate else "normal"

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
    fig.savefig(OUT_PDF, bbox_inches="tight")
    fig.savefig(OUT_PNG, dpi=300, bbox_inches="tight")
    plt.close(fig)

    print(f"SOURCE={SOURCE}")
    print(f"ROWS={len(df)}")
    print(f"REPS_PER_CELL={sorted(df['n_reps'].unique().tolist())}")
    print(f"WROTE={OUT_CSV}")
    print(f"WROTE={OUT_PDF}")
    print(f"WROTE={OUT_PNG}")


def main() -> None:
    render(load_source())


if __name__ == "__main__":
    main()
