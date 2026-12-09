#!/usr/bin/env python3
"""Render TDSC Figure 2 from the frozen directional results."""

import argparse
import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
FIGURES = Path(__file__).resolve().parent
RESULTS = ROOT / "docs/experiments/multisurrogate_dqnguard/results"
SUMMARY = RESULTS / "all_seed_l2o_cell_summary_v1.csv"
CASES = RESULTS / "canonical_final_osr_120_v1.csv"
STEM = "fig02_surrogate_dependence"
PA = {
    "PA1": ("Scan", "#0072B2"),
    "PA2": ("Burst", "#E69F00"),
    "PA3": ("Sustain", "#009E73"),
    "PA4": ("Hop", "#D55E00"),
    "PA8": ("Replay", "#CC79A7"),
}
REPS = {"p0t0", "p1t0", "p2t0", "p3t0", "p4t0", "p0t1"}
EXPECTED_BEST = {
    "PA1": ("PA4", 0.901934),
    "PA2": ("PA8", 0.984672),
    "PA3": ("PA1", 0.952800),
    "PA4": ("PA1", 0.866595),
    "PA8": ("PA2", 0.977031),
}
FIELDS = (
    "target", "target_name", "surrogate", "surrogate_name",
    "n_reps", "uf1_mean", "uf1_sd", "is_row_best",
)


def read_rows(path):
    with path.open(newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def checked_scores():
    order = tuple(PA)
    directions = [(t, s) for t in order for s in order if t != s]
    groups = {key: {} for key in directions}
    canonical = read_rows(CASES)
    if len(canonical) != 120:
        raise ValueError(f"Expected 120 canonical cases, got {len(canonical)}")
    for row in canonical:
        key = (row["target"], row["surrogate"])
        rep = row["rep"]
        value = float(row["DQNGuard_uf1"])
        if key not in groups or rep not in REPS or rep in groups[key] or not 0 <= value <= 1:
            raise ValueError(f"Invalid canonical observation: {key}, {rep}")
        groups[key][rep] = value
    means = {}
    for row in read_rows(SUMMARY):
        if row["method"] != "DQNGuard":
            continue
        key = (row["target"], row["surrogate"])
        if key not in groups or key in means or int(row["n_reps"]) != len(REPS):
            raise ValueError(f"Invalid aggregate direction: {key}")
        if set(groups[key]) != REPS:
            raise ValueError(f"Missing robustness replications for {key}")
        values = tuple(groups[key].values())
        mean = math.fsum(values) / len(values)
        sd = math.sqrt(math.fsum((value - mean) ** 2 for value in values) / (len(values) - 1))
        if not math.isclose(mean, float(row["uf1_mean"]), rel_tol=0, abs_tol=1e-12):
            raise ValueError(f"Unknown F1 mean disagrees with canonical cases: {key}")
        if not math.isclose(sd, float(row["uf1_sd"]), rel_tol=0, abs_tol=1e-12):
            raise ValueError(f"Unknown F1 SD disagrees with canonical cases: {key}")
        means[key] = row
    if set(means) != set(directions):
        raise ValueError("Expected exactly 20 eligible aggregate directions")

    best = {}
    for target in order:
        values = {s: float(means[target, s]["uf1_mean"]) for s in order if (target, s) in means}
        surrogate = max(values, key=values.__getitem__)
        if (surrogate, round(values[surrogate], 6)) != EXPECTED_BEST[target]:
            raise ValueError(f"Row-best direction disagrees with the figure contract: {target}")
        best[target] = surrogate

    rows = []
    for target, surrogate in directions:
        row = means[target, surrogate]
        rows.append({
            "target": target, "target_name": PA[target][0],
            "surrogate": surrogate, "surrogate_name": PA[surrogate][0],
            "n_reps": len(REPS), "uf1_mean": row["uf1_mean"], "uf1_sd": row["uf1_sd"],
            "is_row_best": str(surrogate == best[target]).lower(),
        })
    return rows


def export_plot(rows, out):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.ticker import MultipleLocator
    import numpy as np

    order = tuple(PA)
    labels = [PA[p][0] for p in order]
    index = {p: i for i, p in enumerate(order)}
    matrix = np.full((5, 5), np.nan)
    for row in rows:
        matrix[index[row["target"]], index[row["surrogate"]]] = float(row["uf1_mean"])
    with plt.rc_context({
        "font.family": "DejaVu Sans", "font.size": 8,
        "pdf.fonttype": 42, "ps.fonttype": 42,
        "axes.linewidth": 0.55, "axes.labelsize": 8,
        "xtick.labelsize": 7.5, "ytick.labelsize": 7.5,
    }):
        fig = plt.figure(figsize=(7.16, 3.15), facecolor="white")
        # Explicit positions keep the square matrix, scale, and range display
        # separated at the final IEEE print width.
        heat = fig.add_axes((0.145, 0.21, 0.308, 0.70))
        cax = fig.add_axes((0.466, 0.21, 0.013, 0.70))
        ranges = fig.add_axes((0.635, 0.21, 0.332, 0.70))
        cmap = matplotlib.colormaps["viridis"].copy()
        cmap.set_bad("#e9ecef")
        # Draw vector rectangles rather than an embedded bitmap heatmap.
        heatmap = heat.pcolormesh(
            np.arange(6) - 0.5, np.arange(6) - 0.5,
            np.ma.masked_invalid(matrix), cmap=cmap, vmin=0, vmax=1, rasterized=False,
        )
        # QuadMesh omits masked faces; the axes background supplies the diagonal.
        heat.set_facecolor("#e9ecef")
        heat.set_aspect("equal")
        heat.set_xlim(-0.5, 4.5)
        heat.set_ylim(4.5, -0.5)
        heat.set_xticks(range(5), labels, rotation=30, ha="right", rotation_mode="anchor")
        heat.set_yticks(range(5), labels)
        heat.set_xlabel("Surrogate")
        heat.set_ylabel("Target unknown")
        heat.tick_params(length=0, pad=3)
        for i in range(5):
            heat.text(i, i, "--", va="center", ha="center", color="#424a54", fontsize=8)
        for row in rows:
            i, j = index[row["target"]], index[row["surrogate"]]
            val = float(row["uf1_mean"])
            r, g, b, _ = cmap(val)
            luminance = 0.2126 * r + 0.7152 * g + 0.0722 * b
            heat.text(
                j, i, f"{val:.3f}", ha="center", va="center",
                color="#11161b" if luminance > 0.57 else "white",
                fontweight="bold" if row["is_row_best"] == "true" else "normal",
                fontsize=8,
            )
        cb = fig.colorbar(heatmap, cax=cax, ticks=[0, 0.5, 1])
        cb.set_label("Mean Unknown F1", labelpad=4)
        cb.ax.tick_params(length=2, pad=2)
        if cb.solids is not None:
            cb.solids.set_rasterized(False)

        for i, target in enumerate(order):
            group = [r for r in rows if r["target"] == target]
            values = [float(r["uf1_mean"]) for r in group]
            color = PA[target][1]
            ranges.vlines(i, min(values), max(values), color=color, linewidth=1, zorder=2)
            ranges.scatter(
                [i + (index[r["surrogate"]] - 2) * 0.075 for r in group],
                values, c=color, s=21, edgecolors="#222831", linewidths=0.45,
                zorder=3, clip_on=False,
            )
        ranges.set_xlim(-0.48, 4.48)
        ranges.set_ylim(0, 1)
        ranges.set_xticks(range(5), labels, rotation=30, ha="right", rotation_mode="anchor")
        ranges.yaxis.set_major_locator(MultipleLocator(0.25))
        ranges.set_xlabel("Target unknown")
        ranges.set_ylabel("Mean Unknown F1", labelpad=3)
        ranges.grid(axis="y", color="#e1e6eb", linewidth=0.6)
        ranges.set_axisbelow(True)
        ranges.spines[["top", "right"]].set_visible(False)
        fig.savefig(out / f"{STEM}.pdf", metadata={"CreationDate": None, "ModDate": None})
        fig.savefig(out / f"{STEM}.png", dpi=300)
        plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=FIGURES)
    args = parser.parse_args()
    rows = checked_scores()
    out = args.output_dir.resolve()
    data = out / "data"
    data.mkdir(parents=True, exist_ok=True)
    with (data / f"{STEM}.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    export_plot(rows, out)
    print("FIG02_DATA=PASS: 120 canonical cases, 20 directions, six replications per direction")
    for row in rows:
        if row["is_row_best"] == "true":
            print(f'{row["target_name"]} <- {row["surrogate_name"]}: {float(row["uf1_mean"]):.6f}')


if __name__ == "__main__":
    main()
