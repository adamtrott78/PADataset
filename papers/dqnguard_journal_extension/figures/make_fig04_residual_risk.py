#!/usr/bin/env python3
"""Render the case-level DQNGuard residual-risk matrix from frozen results."""

import argparse
import csv
import json
import math
import statistics
from pathlib import Path

FIGURES = Path(__file__).resolve().parent
DATA = FIGURES.parents[2] / "docs/experiments/multisurrogate_dqnguard/results"
STEM = "fig04_residual_risk"
TARGETS = {"PA1": "Scan", "PA2": "Burst", "PA3": "Sustain", "PA4": "Hop", "PA8": "Replay"}
REPS = {
    "p0t0": "Reference", "p1t0": "Partition 1", "p2t0": "Partition 2",
    "p3t0": "Partition 3", "p4t0": "Partition 4", "p0t1": "Alternate seed",
}
GEOMETRY = {"B": "Confidence geometry", "C": "Feature geometry"}
BASE = "#f3f3f0"
COLORS = {"Confidence geometry": ("#87b9d2", "#075181"),
          "Feature geometry": ("#efab71", "#90360d")}
FIELDS = (
    "target", "target_name", "rep", "replication_name", "selected_geometry",
    "selected_surrogate", "selected_uf1", "ideal_surrogate", "ideal_uf1",
    "selected_rank", "regret", "is_max",
)


def read_rows(name):
    with (DATA / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def unique(rows):
    pairs = list(rows)
    result = {(r["target"], r["rep"]): r for r in pairs}
    expected = {(t, r) for t in TARGETS for r in REPS}
    if len(pairs) != 30 or result.keys() != expected:
        raise ValueError("Expected exactly 30 unique target–replication rows")
    return result


def close(a, b):
    return math.isclose(float(a), float(b), rel_tol=0, abs_tol=1e-9)


def check_data():
    cross = unique(read_rows("surrogate_all_bc_gate_crossfit_v1.csv"))
    group = read_rows("selector_group_outcomes_v1.csv")
    adaptive = unique(r for r in group if r["selector"] == "Frozen_BC_margin_gate_v1")
    ideal = unique(r for r in group if r["selector"] == "Full_four_surrogate_oracle")
    nomination = {v: unique(r for r in group if r["selector"] == f"Rule_{v}") for v in GEOMETRY}
    frozen = json.loads((DATA / "surrogate_all_bc_gate_summary_v1.json").read_text(encoding="utf-8"))["metrics"]
    rows = []
    for target in TARGETS:
        for rep in REPS:
            key = (target, rep)
            a, b, best = cross[key], adaptive[key], ideal[key]
            branch = a["crossfit_expert"]
            candidate = nomination[branch][key]
            chosen = a["selected_surrogate"]
            best_id = a["oracle_surrogate"]
            selected, best_uf1 = float(b["selected_uf1"]), float(b["oracle_uf1"])
            regret, rank = float(b["uf1_regret"]), int(float(b["selected_uf1_rank"]))
            if not (
                chosen == b["selected_surrogate"] == candidate["selected_surrogate"]
                and best_id == b["oracle_surrogate"] == best["selected_surrogate"]
                and close(selected, a["selected_uf1"]) and close(selected, candidate["selected_uf1"])
                and close(best_uf1, a["oracle_uf1"]) and close(best_uf1, best["selected_uf1"])
                and close(regret, a["selected_regret"]) and close(regret, best_uf1 - selected)
                and 0 <= regret <= 0.30 and 1 <= rank <= 4 and rank == float(a["selected_uf1_rank"])
            ):
                raise ValueError(f"Frozen branch, rank, or regret mismatch for {key}")
            rows.append({
                "target": target, "target_name": TARGETS[target], "rep": rep,
                "replication_name": REPS[rep], "selected_geometry": GEOMETRY[branch],
                "selected_surrogate": TARGETS[chosen], "selected_uf1": b["selected_uf1"],
                "ideal_surrogate": TARGETS[best_id], "ideal_uf1": b["oracle_uf1"],
                "selected_rank": rank, "regret": b["uf1_regret"],
            })
    vals = [float(x["regret"]) for x in rows]
    peak = max(vals)
    idx = vals.index(peak)
    worst = rows[idx]
    counts = [sum(row["selected_rank"] <= rank for row in rows) for rank in (1, 2)]
    if (vals.count(peak) != 1 or (worst["target"], worst["rep"]) != ("PA4", "p1t0")
            or round(peak, 4) != 0.2947 or round(statistics.mean(vals), 4) != 0.0314
            or statistics.median(vals) != 0 or counts != [18, 24]
            or not close(peak, frozen["uf1_regret"]["worst"])
            or not close(statistics.mean(vals), frozen["uf1_regret"]["mean"])
            or [frozen["top1"]["count"], frozen["top2"]["count"]] != counts):
        raise ValueError("Frozen regret/rank summary or worst cell mismatch")
    for i, row in enumerate(rows):
        row["is_max"] = str(i == idx).lower()
    return rows


def draw(rows, out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    from matplotlib.colors import LinearSegmentedColormap
    from matplotlib.patches import Rectangle

    target_order = list(TARGETS)
    rep_order = list(REPS)
    ramps = {name: LinearSegmentedColormap.from_list(name, [BASE, values[0]])
             for name, values in COLORS.items()}

    with plt.rc_context({
        "font.family": "DejaVu Sans", "font.size": 8,
        "pdf.fonttype": 42, "ps.fonttype": 42,
        "axes.linewidth": 0.55, "xtick.labelsize": 7.6, "ytick.labelsize": 8,
    }):
        fig = plt.figure(figsize=(7.16, 3.70), facecolor="white")
        ax = fig.add_axes((0.143, 0.17, 0.47, 0.758))
        ax.set_xlim(0, 6)
        ax.set_ylim(5, 0)
        ax.set_aspect("equal")
        ax.set_xticks(np.arange(6) + 0.5,
                      ["Reference", "Partition\n1", "Partition\n2", "Partition\n3",
                       "Partition\n4", "Alternate\nseed"])
        ax.set_yticks(np.arange(5) + 0.5, [TARGETS[t] for t in target_order])
        ax.tick_params(length=0, pad=4)
        ax.set_xlabel("Robustness replication", labelpad=6)
        ax.set_ylabel("Target unknown", labelpad=6)
        for spine in ax.spines.values():
            spine.set_edgecolor("black")
            spine.set_linewidth(0.65)

        for row in rows:
            x = rep_order.index(row["rep"])
            y = target_order.index(row["target"])
            value = float(row["regret"])
            branch = row["selected_geometry"]
            bg = BASE if value == 0 else ramps[branch](value / 0.30)
            ax.add_patch(Rectangle((x, y), 1, 1, facecolor=bg, edgecolor="none", linewidth=0,
                                   antialiased=False))
            ax.text(x + 0.5, y + 0.5, f"{value:.3f}",
                    color=COLORS[branch][1], ha="center", va="center",
                    fontsize=8.7, fontweight="bold" if row["is_max"] == "true" else "normal")
            if row["is_max"] == "true":
                ax.add_patch(Rectangle((x + 0.025, y + 0.025), 0.95, 0.95,
                                       fill=False, edgecolor="#202831", linewidth=1.45, zorder=5))

        fig.text(0.664, 0.786, "Unknown-F1 regret", fontsize=9, fontweight="bold", color="#202831")
        for idx, name in enumerate(COLORS):
            y = 0.674 - idx * 0.155
            fig.text(0.664, y + 0.066, name, fontsize=8, color=COLORS[name][1])
            bar = fig.add_axes((0.664, y, 0.285, 0.039))
            for i in range(60):
                bar.add_patch(Rectangle((0.30 * i / 60, 0), 0.30 / 60 + 0.00001, 1,
                                        facecolor=ramps[name](i / 59), linewidth=0))
            bar.set_xlim(0, 0.30)
            bar.set_ylim(0, 1)
            bar.set_yticks([])
            bar.set_xticks([0, 0.10, 0.20, 0.30], ["0", "0.10", "0.20", "0.30"] if idx else ["", "", "", ""])
            bar.tick_params(length=2, pad=2)
            for spine in bar.spines.values():
                spine.set_edgecolor("#b6bec7")

        fig.add_artist(Rectangle((0.664, 0.346), 0.017, 0.031, transform=fig.transFigure,
                                 fill=False, edgecolor="#202831", linewidth=1.25))
        fig.text(0.693, 0.349, "Largest residual miss", fontsize=8, color="#202831")
        fig.savefig(out / f"{STEM}.pdf", metadata={"CreationDate": None, "ModDate": None})
        fig.savefig(out / f"{STEM}.png", dpi=300)
        plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=FIGURES)
    args = parser.parse_args()
    rows = check_data()
    out = args.output_dir.resolve()
    data = out / "data"
    data.mkdir(parents=True, exist_ok=True)
    with (data / f"{STEM}.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    draw(rows, out)
    print("FIG04_DATA=PASS: 30 cells; mean regret 0.0314; median 0; top 1 18/30; top 2 24/30")
    print("FIG04_MAX=Hop, Partition 1; regret 0.294674")


if __name__ == "__main__":
    main()
