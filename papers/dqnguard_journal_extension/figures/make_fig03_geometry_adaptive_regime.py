#!/usr/bin/env python3
"""Render the held-out geometry-switching regime map from frozen evidence."""

import argparse
import csv
import json
import math
from pathlib import Path

FIGURES = Path(__file__).resolve().parent
ROOT = FIGURES.parents[2]
DATA = ROOT / "docs/experiments/multisurrogate_dqnguard/results"
STEM = "fig03_geometry_adaptive_regime"
TARGETS = {
    "PA1": ("Scan", "#0072B2"),
    "PA2": ("Burst", "#E69F00"),
    "PA3": ("Sustain", "#009E73"),
    "PA4": ("Hop", "#D55E00"),
    "PA8": ("Replay", "#CC79A7"),
}
REPS = {
    "p0t0": "Reference", "p1t0": "Partition 1", "p2t0": "Partition 2",
    "p3t0": "Partition 3", "p4t0": "Partition 4", "p0t1": "Training seed",
}
VIEW = {"B": "Confidence geometry", "C": "Feature geometry"}
ERRORS = {
    ("PA3", "p0t0"), ("PA3", "p0t1"), ("PA3", "p1t0"), ("PA3", "p3t0"),
    ("PA4", "p1t0"), ("PA8", "p1t0"),
}
ANNOTATIONS = {
    ("PA2", "p0t1"): ("severe_feature_loss", "Burst, alternate seed", -0.668978, (4.1, -0.735)),
    ("PA4", "p0t1"): ("severe_feature_loss", "Hop, alternate seed", -0.584405, (58, -0.562)),
    ("PA4", "p1t0"): ("largest_residual_miss", "Hop, Partition 1", 0.294674, (2.9, 0.378)),
}
FIELDS = (
    "target", "target_name", "rep", "replication_name", "confidence_choice",
    "feature_choice", "confidence_margin", "feature_minus_confidence_uf1",
    "outer_threshold", "outer_choice", "selected_surrogate", "strict_switching_error",
    "annotation_role",
)


def keyed(path):
    expected = {(t, r) for t in TARGETS for r in REPS}
    with path.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    result = {(x["target"], x["rep"]): x for x in rows}
    if len(rows) != 30 or result.keys() != expected:
        raise ValueError(f"{path.name}: expected 30 unique target/replication keys")
    return result


def check_data():
    explanation = keyed(DATA / "bc_gate_explanation_v1.csv")
    crossfit = keyed(DATA / "surrogate_all_bc_gate_crossfit_v1.csv")
    summary = json.loads((DATA / "surrogate_all_bc_gate_summary_v1.json").read_text(encoding="utf-8"))
    protocol = summary["protocol"]
    thresholds = protocol["fold_thresholds"]
    refit = protocol["final_refit_threshold"]
    if thresholds != dict(zip(TARGETS, [43.11987258921783, 39.37067277177854,
            39.37067277177854, 39.37067277177854, 37.09454743902094])) or refit != 39.37067277177854:
        raise ValueError("Thresholds differ from the frozen geometry protocol")

    rows, errors = [], set()
    strict = tied = agreements = disagreed_correct = 0
    for target in TARGETS:
        for rep in REPS:
            key = (target, rep)
            a, b = explanation[key], crossfit[key]
            for field in ("b_choice", "c_choice", "crossfit_expert", "selected_surrogate"):
                if a[field] != b[field]:
                    raise ValueError(f"{key}: sources disagree on {field}")
            m, delta, th = (float(a[k]) for k in ("b_margin", "delta_c_minus_b_uf1", "crossfit_threshold"))
            choice = a["crossfit_expert"]
            if not (math.isfinite(m) and m > 0 and -1 <= delta <= 1):
                raise ValueError(f"{key}: invalid plot coordinates")
            if not math.isclose(m, float(b["b_margin"]), abs_tol=1e-8, rel_tol=0) or th != thresholds[target]:
                raise ValueError(f"{key}: margin or threshold mismatch")
            if choice != ("C" if m >= th else "B") or choice != ("C" if m >= refit else "B"):
                raise ValueError(f"{key}: invalid frozen selection")
            if a["selected_surrogate"] != a[{"B": "b_choice", "C": "c_choice"}[choice]]:
                raise ValueError(f"{key}: selected surrogate and geometry disagree")

            # The refit check above is descriptive. The error is computed only
            # from the stored outer-fold choice and observed pairwise difference.
            error = delta > 0 if choice == "B" else delta < 0
            if error:
                errors.add(key)
            elif delta == 0:
                tied += 1
            else:
                strict += 1
            if a["b_choice"] == a["c_choice"]:
                agreements += 1
            elif not error:
                disagreed_correct += 1
            if key in ANNOTATIONS and round(delta, 6) != ANNOTATIONS[key][2]:
                raise ValueError(f"{key}: annotation differs from evidence")

            rows.append({
                "target": target, "target_name": TARGETS[target][0], "rep": rep,
                "replication_name": REPS[rep], "confidence_choice": TARGETS[a["b_choice"]][0],
                "feature_choice": TARGETS[a["c_choice"]][0], "confidence_margin": a["b_margin"],
                "feature_minus_confidence_uf1": a["delta_c_minus_b_uf1"],
                "outer_threshold": a["crossfit_threshold"], "outer_choice": VIEW[choice],
                "selected_surrogate": TARGETS[a["selected_surrogate"]][0],
                "strict_switching_error": str(error).lower(),
                "annotation_role": ANNOTATIONS[key][0] if key in ANNOTATIONS else "",
            })
    total = len(rows)
    full = summary["metrics"]["expert_choice_accuracy"]
    disagree = summary["metrics"]["disagreement_only_accuracy"]
    if (strict, tied, agreements, disagreed_correct) != (22, 2, 2, 22) or errors != ERRORS:
        raise ValueError("The frozen decision tally or six strict errors do not match")
    if (full["correct"], full["total"], disagree["correct"], disagree["total"]) != (strict+tied, total, disagreed_correct, total-agreements):
        raise ValueError("Calculated decision tally disagrees with frozen summary")
    return rows, min(thresholds.values()), max(thresholds.values()), refit


def draw(rows, low, high, refit, out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D
    from matplotlib.ticker import MultipleLocator

    edge, error_edge = "#242c36", "#ba2548"
    with plt.rc_context({
        "font.family": "DejaVu Sans", "font.size": 8, "pdf.fonttype": 42,
        "ps.fonttype": 42, "axes.linewidth": 0.55, "axes.labelsize": 8.5,
        "xtick.labelsize": 7.5, "ytick.labelsize": 7.5,
    }):
        fig = plt.figure(figsize=(7.16, 3.55), facecolor="white")
        ax = fig.add_axes((0.124, 0.267, 0.85, 0.62))
        ax.set_xscale("log")
        ax.set_xlim(2.4, 320)
        ax.set_ylim(-0.79, 0.43)
        ax.set_xticks([3, 5, 10, 20, 40, 80, 160, 320],
                      ["3", "5", "10", "20", "40", "80", "160", "320"])
        ax.yaxis.set_major_locator(MultipleLocator(0.20))
        ax.yaxis.set_minor_locator(MultipleLocator(0.10))
        ax.tick_params(axis="y", which="minor", length=2, color="#aeb8c4")
        ax.axvspan(low, high, color="#b8cce4", alpha=0.55, zorder=0)
        ax.axvline(refit, color="#243b56", linestyle=(0, (4, 3)), linewidth=0.9, zorder=2)
        ax.axhline(0, color="#737e89", linewidth=0.65, zorder=1)
        ax.grid(axis="y", which="major", color="#dae1e8", linewidth=0.55)
        ax.grid(axis="y", which="minor", color="#edf0f4", linewidth=0.45)
        ax.set_axisbelow(True)
        ax.spines[["top", "right"]].set_visible(False)

        for target, (_, color) in TARGETS.items():
            for row in (r for r in rows if r["target"] == target):
                x = float(row["confidence_margin"])
                y = float(row["feature_minus_confidence_uf1"])
                error = row["strict_switching_error"] == "true"
                ax.scatter(x, y, marker="o", s=32, facecolor=color,
                           edgecolor=error_edge if error else edge,
                           linewidth=1.10, zorder=5 if error else 4)

        for row in rows:
            key = (row["target"], row["rep"])
            if key not in ANNOTATIONS:
                continue
            _, label, _, position = ANNOTATIONS[key]
            ax.annotate(
                label, (float(row["confidence_margin"]), float(row["feature_minus_confidence_uf1"])),
                xytext=position, ha="left", va="center", fontsize=7.5, color=edge,
                arrowprops={"arrowstyle": "-", "color": "#647381", "lw": 0.65,
                            "shrinkA": 3, "shrinkB": 5},
                bbox={"facecolor": "white", "edgecolor": "none", "pad": 1.2},
                zorder=8,
            )

        trans = ax.get_xaxis_transform()
        ax.annotate("Outer-fold threshold range", xy=(low, 1), xycoords=trans,
                    xytext=(30, 1.088), textcoords=trans, ha="right", va="center",
                    fontsize=7.5, color="#243b56", annotation_clip=False,
                    arrowprops={"arrowstyle": "-", "color": "#708aa8", "lw": 0.65})
        ax.annotate("Full-data refit", xy=(refit, 1), xycoords=trans,
                    xytext=(53, 1.088), textcoords=trans, ha="left", va="center",
                    fontsize=7.5, color="#243b56", annotation_clip=False,
                    arrowprops={"arrowstyle": "-", "color": "#243b56", "lw": 0.65})
        ax.set_xlabel("Confidence-geometry margin (log scale)")
        ax.set_ylabel("Feature minus confidence Unknown F1")
        handles = [
            Line2D([], [], marker="o", color="none", markerfacecolor=color,
                   markeredgecolor=edge, markeredgewidth=1.10, markersize=32**0.5, label=name)
            for name, color in TARGETS.values()
        ]
        handles.append(Line2D([], [], marker="o", color="none", markerfacecolor="none",
                              markeredgecolor=error_edge, markeredgewidth=1.10, markersize=32**0.5,
                              label="Switching error"))
        fig.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.540, 0.07),
                   ncol=6, frameon=False, fontsize=7.5, columnspacing=1.2, handletextpad=0.4)
        fig.savefig(out / f"{STEM}.pdf", metadata={"CreationDate": None, "ModDate": None})
        fig.savefig(out / f"{STEM}.png", dpi=300)
        plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=FIGURES)
    args = parser.parse_args()
    rows, low, high, refit = check_data()
    out = args.output_dir.resolve()
    data = out / "data"
    data.mkdir(parents=True, exist_ok=True)
    with (data / f"{STEM}.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    draw(rows, low, high, refit, out)
    print("FIG03_DATA=PASS: 30 held-out cases, 22 strict wins, 2 ties, 6 strict errors")
    print("FIG03_DISAGREEMENTS=22/28 correct; all 30 refit choices agree with the frozen choices")


if __name__ == "__main__":
    main()
