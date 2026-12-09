#!/usr/bin/env python3
"""Rebuild final TDSC Tables I and II from the frozen result files."""
import csv
import json
from collections import defaultdict
from pathlib import Path
from statistics import mean, stdev

ROOT = Path(__file__).resolve().parents[3]
RESULTS = ROOT / "docs/experiments/multisurrogate_dqnguard/results"
OUT = Path(__file__).resolve().parent

def csv_rows(name):
    with (RESULTS / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))

def pair_stats(values):
    nums = list(map(float, values))
    return mean(nums), stdev(nums)

def as4(seq):
    return [f"{number:.4f}" for number in seq]

def pm(m, sd):
    return rf"{m} $\pm$ {sd}"

def row(*cells):
    return " & ".join(cells) + r" \\"

def write(name, lines):
    (OUT / name).write_text("\n".join(lines) + "\n", encoding="utf-8")

metrics = ("selected_uf1", "selected_kr", "selected_osr_macro_f1")
cols = ("uf1_mean", "uf1_sd", "kr_mean", "kr_sd", "osr_macro_f1_mean", "osr_macro_f1_sd")
methods = {m["method"]: m for m in csv_rows("final_method_comparison_v1.csv")}
directions = csv_rows("canonical_final_osr_120_v1.csv")
assert len(directions) == len({(r["target"], r["surrogate"], r["rep"]) for r in directions}) == 120
assert all(r["target"] != r["surrogate"] for r in directions)
assert len({(r["target"], r["surrogate"]) for r in directions}) == 20

tab1 = ["\\begin{tabular}{@{}lccc@{}}","\\toprule","Method & Unknown F1 & Known rejection & OSR macro-F1 \\\\","\\midrule"]
labels1 = ["DQNGuard","\\shortstack[l]{RF-adapted DQN-IDS\\\\confidence head}","VarMax Surrogate-all"]
labels2 = ["Uniform random surrogate expectation","Surrogate-recall selector","Confidence-space geometry","Feature-space geometry","Geometry-adaptive surrogate selection","Geometry selector upper bound$^\\dagger$","Ideal surrogate upper bound$^\\dagger$"]
for label, prefix, method in zip(labels1, ("DQNGuard", "DQN-IDS", "VarMax"),
                                 ("DQNGuard_all_directions", "DQN-IDS-style_all_directions", "VarMax_all_directions")):
    numbers = as4(x for suffix in ("uf1", "kr", "mac")
                  for x in pair_stats(r[f"{prefix}_{suffix}"] for r in directions))
    assert numbers == as4(float(methods[method][key]) for key in cols), method
    tab1.append(row(label, *(pm(*numbers[i:i+2]) for i in (0, 2, 4))))
write("t01_operating_comparison.tex", tab1 + [r"\bottomrule", r"\end{tabular}"])

groups = defaultdict(dict)
for record in csv_rows("selector_group_outcomes_v1.csv"):
    bucket = groups[record["selector"]]
    key = record["target"], record["rep"]
    assert key not in bucket
    bucket[key] = record
expected_groups = {(r["target"], r["rep"]) for r in directions}
assert len(expected_groups) == 30
assert all(set(bucket) == expected_groups for bucket in groups.values())

groups["BC_retrospective_meta_oracle"] = {
    key: max((groups["Rule_B"][key], groups["Rule_C"][key]), key=lambda v: float(v["selected_uf1"]))
    for key in sorted(expected_groups)
}
keys = ("uniform_random_surrogate_expectation", "Rule_A", "Rule_B", "Rule_C",
        "Frozen_BC_margin_gate_v1", "BC_retrospective_meta_oracle", "Full_four_surrogate_oracle")
gate = json.loads((RESULTS / "surrogate_all_bc_gate_summary_v1.json").read_text(encoding="utf-8"))["metrics"]
ci = [as4(gate[k]["ci95"]) for k in ("selected_uf1", "selected_kr", "selected_osr_macro_f1")]
assert ci == [["0.8696", "0.9512"], ["0.0539", "0.0584"], ["0.8771", "0.9307"]]
tab2 = ["\\begin{tabular}{@{}lcccccc@{}}","\\toprule","Selector & Unknown F1 & Known rejection & OSR macro-F1 & Top-1 & Top-2 & Mean regret \\\\","\\midrule"]
for i, (key, label) in enumerate(zip(keys, labels2)):
    sample = list(groups[key].values())
    nums = as4(x for metric in metrics for x in pair_stats(r[metric] for r in sample))
    assert nums == as4(float(methods[key][k]) for k in cols), key
    rank = [int(float(r["selected_uf1_rank"])) for r in sample if r["selected_uf1_rank"]]
    assert len(rank) == (0 if i == 0 else 30)
    first, second = (f"{sum(r <= cutoff for r in rank)}/30" if rank else "--"
                     for cutoff in (1, 2))
    regret = f'{mean(float(r["uf1_regret"]) for r in sample):.4f}'
    if i == 4:
        assert (nums, first, second, regret) == (
            ["0.9104", "0.1093", "0.0562", "0.0060", "0.9039", "0.0718"], "18/30", "24/30", "0.0314"
        )
        tab2.append(row(r"\textbf{" + label + "}", *(pm(*nums[k:k+2]) for k in (0, 2, 4)), first, second, regret))
        tab2.append(row(r"\quad 95\% confidence interval",
                        *(f"$[{lo}, {hi}]$" for lo, hi in ci), "--", "--", "--"))
    else:
        tab2.append(row(label, nums[0], nums[2], nums[4], first, second, regret))
tab2 += ["\\bottomrule","\\multicolumn{7}{@{}l}{\\footnotesize $^\\dagger$ Retrospective upper bound; uses held-out outcomes.}\\\\","\\end{tabular}"]
write("t02_selector_comparison.tex", tab2)
