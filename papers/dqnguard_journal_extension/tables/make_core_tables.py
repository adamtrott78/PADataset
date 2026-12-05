#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
import numpy as np
import pandas as pd

ROOT=Path(__file__).resolve().parents[3]
RESULTS=ROOT/"docs/experiments/multisurrogate_dqnguard/results"
OUT=ROOT/"papers/dqnguard_journal_extension/tables"
OUT.mkdir(parents=True,exist_ok=True)

methods=pd.read_csv(RESULTS/"final_method_comparison_v1.csv")
selector_src=pd.read_csv(RESULTS/"selector_group_outcomes_v1.csv")
gate_src=pd.read_csv(RESULTS/"surrogate_all_bc_gate_crossfit_v1.csv")

def fmt_pm(mean,sd):
    return f"{mean:.3f} $\\pm$ {sd:.3f}"

# T00 — study evolution (reader-facing, fixed text)
t00=[
("Purpose","Establish fixed-surrogate feasibility","Expose target--surrogate sensitivity","Replicated robustness + target-blind surrogate selection"),
("Surrogate scope","Scan fixed; four target unknowns","All 20 ordered directions","All 20 directions under six robustness replications"),
("Backbone protocol","Original DQNGuard protocol","Preliminary pairwise leave-two-out protocol","Finalized HPO-selected recipe; known-validation checkpointing"),
("Target isolation","Original evaluation protocol","Original pairwise transfer protocol","Target quarantined from training, checkpoint selection, and selector fitting"),
("Robustness sampling","Single realization per target","Single realization per direction","Five data partitions + one training-seed replication"),
("Role","Historical operating-point reference","Historical evidence that surrogate choice matters","Primary evidence for RQ1--RQ4"),
]
lines=[r"\begin{tabular}{p{0.13\textwidth}p{0.23\textwidth}p{0.25\textwidth}p{0.31\textwidth}}",r"\hline",
       r" & \textbf{Original fixed-Scan evaluation} & \textbf{\shortstack{Original Target--Surrogate\\Matrix}} & \textbf{Present robustness study} \\",r"\hline"]
for field,a,b,c in t00:
    lines.append(f"{field} & {a} & {b} & {c} \\\\")
    lines.append(r"\hline")
lines += [r"\end{tabular}",""]
(OUT/"t00_study_evolution.tex").write_text("\n".join(lines))

# T01 — exact all-120 method summary
t1=methods[methods.role.eq("method_baseline")].copy()
t1["Method"]=t1.method.map({
    "DQNGuard_all_directions":"DQNGuard",
    "DQN-IDS-style_all_directions":"RF-adapted DQN-IDS",
    "VarMax_all_directions":"VarMax",
})
t1=t1[["Method","uf1_mean","uf1_sd","kr_mean","kr_sd","osr_macro_f1_mean","osr_macro_f1_sd"]]
t1.to_csv(OUT/"t01_all120_method_summary.csv",index=False)
lines=[r"\begin{tabular}{lccc}",r"\hline",
       r"Method & Unknown F1 $\uparrow$ & Known rejection $\downarrow$ & OSR macro-F1 $\uparrow$ \\",
       r"\hline"]
for r in t1.itertuples(index=False):
    lines.append(f"{r.Method} & {fmt_pm(r.uf1_mean,r.uf1_sd)} & {fmt_pm(r.kr_mean,r.kr_sd)} & {fmt_pm(r.osr_macro_f1_mean,r.osr_macro_f1_sd)} \\\\")
lines += [r"\hline",r"\end{tabular}",""]
(OUT/"t01_all120_method_summary.tex").write_text("\n".join(lines))

# T02 — target-blind selector performance and regret
order=[
    ("uniform_random_surrogate_expectation","Random expectation",False),
    ("Rule_A","Surrogate recall",False),
    ("Rule_B","Confidence geometry",False),
    ("Rule_C","Feature geometry",False),
    ("Frozen_BC_margin_gate_v1","Geometry-adaptive",False),
    ("BC_retrospective_meta_oracle","Retrospective best geometry$^{\\dagger}$",True),
    ("Full_four_surrogate_oracle","Retrospective best surrogate$^{\\dagger}$",True),
]
selector_keys=set(selector_src.selector)
rows=[]
for key,label,diagnostic in order:
    m=methods[methods.method.eq(key)].iloc[0]
    rec={"Selector":label,"Role":m.role,"Diagnostic":diagnostic,
         "U-F1 mean":m.uf1_mean,"U-F1 SD":m.uf1_sd,
         "KR mean":m.kr_mean,"KR SD":m.kr_sd,
         "OSR macro-F1 mean":m.osr_macro_f1_mean,"OSR macro-F1 SD":m.osr_macro_f1_sd,
         "Top-1":np.nan,"Top-2":np.nan,"Mean regret":np.nan,"Median regret":np.nan,"Worst regret":np.nan}
    if key in selector_keys:
        s=selector_src[selector_src.selector.eq(key)]
        rec.update({"Top-1":int((s.selected_uf1_rank==1).sum()),
                    "Top-2":int((s.selected_uf1_rank<=2).sum()),
                    "Mean regret":float(s.uf1_regret.mean()),
                    "Median regret":float(s.uf1_regret.median()),
                    "Worst regret":float(s.uf1_regret.max())})
    rows.append(rec)
t2=pd.DataFrame(rows)
t2.to_csv(OUT/"t02_selector_summary.csv",index=False)

def count(v):
    return "--" if pd.isna(v) else f"{int(v)}/30"
def regret_triplet(r):
    if pd.isna(r["Mean regret"]): return "--"
    return f'{r["Mean regret"]:.3f}/{r["Median regret"]:.3f}/{r["Worst regret"]:.3f}'

lines=[r"\begin{tabular}{lcccccc}",r"\hline",
       r"Selector & U-F1 & KR & OSR macro-F1 & Top-1 & Top-2 & Regret mean/med./worst \\",
       r"\hline"]
for _,r in t2.iterrows():
    lines.append(f'{r["Selector"]} & {r["U-F1 mean"]:.3f} & {r["KR mean"]:.3f} & {r["OSR macro-F1 mean"]:.3f} & {count(r["Top-1"])} & {count(r["Top-2"])} & {regret_triplet(r)} \\\\')
lines += [r"\hline",
          r"\multicolumn{7}{l}{\scriptsize $^{\dagger}$Non-deployable retrospective upper bound. Regret is U-F1 loss relative to the retrospective best surrogate.}\\",
          r"\end{tabular}",""]
(OUT/"t02_selector_summary.tex").write_text("\n".join(lines))

# T03 — supplementary per-target adaptive-selector summary
t3=(gate_src.groupby("target",as_index=False)
    .agg(n=("selected_uf1","size"),uf1_mean=("selected_uf1","mean"),uf1_sd=("selected_uf1","std"),
         kr_mean=("selected_kr","mean"),kr_sd=("selected_kr","std"),
         osr_macro_f1_mean=("selected_mac","mean"),osr_macro_f1_sd=("selected_mac","std"),
         mean_regret=("selected_regret","mean"),worst_regret=("selected_regret","max"),
         top1=("selected_uf1_rank",lambda s:int((s==1).sum())),
         top2=("selected_uf1_rank",lambda s:int((s<=2).sum())),
         confidence_routes=("crossfit_expert",lambda s:int((s=="B").sum())),
         feature_routes=("crossfit_expert",lambda s:int((s=="C").sum()))))
names={"PA1":"Scan","PA2":"Burst","PA3":"Sustain","PA4":"Hop","PA8":"Replay"}
t3["Target"]=t3.target.map(names)
t3.to_csv(OUT/"t03_gate_per_target.csv",index=False)
lines=[r"\begin{tabular}{lcccc}",r"\hline",
       r"Target & U-F1 & KR & OSR macro-F1 & Confidence/feature routes \\",r"\hline"]
for r in t3.itertuples(index=False):
    lines.append(f"{r.Target} & {r.uf1_mean:.3f} & {r.kr_mean:.3f} & {r.osr_macro_f1_mean:.3f} & {r.confidence_routes}/{r.feature_routes} \\\\")
lines += [r"\hline",r"\end{tabular}",""]
(OUT/"t03_gate_per_target.tex").write_text("\n".join(lines))

print("WROTE recomposed core tables to",OUT)
