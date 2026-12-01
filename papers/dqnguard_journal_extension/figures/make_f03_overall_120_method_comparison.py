#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


ROOT = Path(__file__).resolve().parents[3]
SOURCE = (
    ROOT
    / "docs/experiments/multisurrogate_dqnguard/results"
    / "canonical_final_osr_120_v1.csv"
)
OUTDIR = ROOT / "papers/dqnguard_journal_extension/figures"
DATADIR = OUTDIR / "data"

METHODS = {
    "DQNGuard": ("DQNGuard_uf1", "DQNGuard_kr", "DQNGuard_mac"),
    "DQN-IDS-style": ("DQN-IDS_uf1", "DQN-IDS_kr", "DQN-IDS_mac"),
    "VarMax": ("VarMax_uf1", "VarMax_kr", "VarMax_mac"),
}

METRICS = [
    ("uf1", "Unknown F1", "f03a_overall_120_uf1"),
    ("kr", "Known rejection rate", "f03b_overall_120_kr"),
    ("mac", "OSR macro-F1", "f03c_overall_120_osr_macro_f1"),
]


def load_source() -> pd.DataFrame:
    df = pd.read_csv(SOURCE)
    if len(df) != 120:
        raise ValueError(f"Expected 120 directional rows; found {len(df)}")
    if df.duplicated(["target", "surrogate", "rep"]).any():
        raise ValueError("Duplicate target/surrogate/rep rows found")
    return df


def summarize(df: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for method, columns in METHODS.items():
        for metric, col in zip(("uf1", "kr", "mac"), columns):
            series = df[col]
            rows.append(
                {
                    "method": method,
                    "metric": metric,
                    "n": int(series.notna().sum()),
                    "mean": float(series.mean()),
                    "sd": float(series.std(ddof=1)),
                    "median": float(series.median()),
                    "min": float(series.min()),
                    "max": float(series.max()),
                }
            )
    return pd.DataFrame(rows)


def render_metric(summary: pd.DataFrame, metric: str, ylabel: str, slug: str) -> None:
    sub = summary.loc[summary["metric"].eq(metric)].copy()
    method_order = list(METHODS)
    sub["order"] = sub["method"].map({m: i for i, m in enumerate(method_order)})
    sub = sub.sort_values("order")

    fig, ax = plt.subplots(figsize=(3.45, 2.55))
    bars = ax.bar(
        sub["method"],
        sub["mean"],
        yerr=sub["sd"],
        capsize=3,
    )
    ax.set_ylabel(ylabel, fontsize=8)
    ax.tick_params(axis="x", labelrotation=20, labelsize=7.5)
    ax.tick_params(axis="y", labelsize=7)
    ax.set_ylim(bottom=0)

    for bar, mean in zip(bars, sub["mean"]):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height(),
            f"{mean:.3f}",
            ha="center",
            va="bottom",
            fontsize=7.2,
        )

    fig.tight_layout(pad=0.3)
    pdf = OUTDIR / f"{slug}.pdf"
    png = OUTDIR / f"{slug}.png"
    fig.savefig(pdf, bbox_inches="tight")
    fig.savefig(png, dpi=300, bbox_inches="tight")
    plt.close(fig)

    print(f"WROTE={pdf}")
    print(f"WROTE={png}")


def main() -> None:
    OUTDIR.mkdir(parents=True, exist_ok=True)
    DATADIR.mkdir(parents=True, exist_ok=True)

    df = load_source()
    summary = summarize(df)
    summary.to_csv(DATADIR / "f03_overall_120_method_summary.csv", index=False)

    for metric, ylabel, slug in METRICS:
        render_metric(summary, metric, ylabel, slug)

    print(f"SOURCE={SOURCE}")
    print(f"ROWS={len(df)}")


if __name__ == "__main__":
    main()
