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

# T1
t1=methods[methods.role.eq("method_baseline")].copy()
t1["Method"]=t1.method.map({
    "DQNGuard_all_directions":"DQNGuard",
    "DQN-IDS-style_all_directions":"DQN-IDS-style",
    "VarMax_all_directions":"VarMax",
})
t1=t1[["Method","uf1_mean","uf1_sd","kr_mean","kr_sd","osr_macro_f1_mean","osr_macro_f1_sd"]]
t1.to_csv(OUT/"t01_all120_method_summary.csv",index=False)

lines=[r"\begin{tabular}{lccc}",r"\hline",
       r"Method & Unk. F1 $\uparrow$ & Known rej. $\downarrow$ & OSR F1 $\uparrow$ \\",
       r"\hline"]
for r in t1.itertuples(index=False):
    lines.append(f"{r.Method} & {fmt_pm(r.uf1_mean,r.uf1_sd)} & {fmt_pm(r.kr_mean,r.kr_sd)} & {fmt_pm(r.osr_macro_f1_mean,r.osr_macro_f1_sd)} \\\\")
lines += [r"\hline",r"\end{tabular}",""]
(OUT/"t01_all120_method_summary.tex").write_text("\n".join(lines))

# T2
order=[
    ("uniform_random_surrogate_expectation","Random"),
    ("Rule_A","Rule A"),("Rule_B","Rule B"),("Rule_C","Rule C"),
    ("Frozen_BC_margin_gate_v1","B/C gate"),
    ("BC_retrospective_meta_oracle","B/C meta-oracle"),
    ("Full_four_surrogate_oracle","Full oracle"),
]
rows=[]
for key,label in order:
    m=methods[methods.method.eq(key)].iloc[0]
    rec={"Selector":label,"Role":m.role,"U-F1 mean":m.uf1_mean,"U-F1 SD":m.uf1_sd,
         "KR mean":m.kr_mean,"KR SD":m.kr_sd,"OSR macro-F1 mean":m.osr_macro_f1_mean,
         "OSR macro-F1 SD":m.osr_macro_f1_sd,"Top-1":np.nan,"Top-2":np.nan,
         "Mean regret":np.nan,"Median regret":np.nan,"Worst regret":np.nan}
    if key in set(selector_src.selector):
        s=selector_src[selector_src.selector.eq(key)]
        rec.update({"Top-1":int((s.selected_uf1_rank==1).sum()),
                    "Top-2":int((s.selected_uf1_rank<=2).sum()),
                    "Mean regret":float(s.uf1_regret.mean()),
                    "Median regret":float(s.uf1_regret.median()),
                    "Worst regret":float(s.uf1_regret.max())})
    rows.append(rec)
t2=pd.DataFrame(rows)
t2.to_csv(OUT/"t02_selector_summary.csv",index=False)
lines=[r"\begin{tabular}{lccc}",r"\hline",
       r"Selector & Unk. F1 $\uparrow$ & Known rej. $\downarrow$ & OSR F1 $\uparrow$ \\",
       r"\hline"]
for r in t2.itertuples(index=False):
    lines.append(f"{r.Selector} & {r._2:.3f} & {r._4:.3f} & {r._6:.3f} \\\\")
lines += [r"\hline",r"\end{tabular}",""]
(OUT/"t02_selector_summary.tex").write_text("\n".join(lines))

# T3
t3=(gate_src.groupby("target",as_index=False)
    .agg(n=("selected_uf1","size"),uf1_mean=("selected_uf1","mean"),uf1_sd=("selected_uf1","std"),
         kr_mean=("selected_kr","mean"),kr_sd=("selected_kr","std"),
         osr_macro_f1_mean=("selected_mac","mean"),osr_macro_f1_sd=("selected_mac","std"),
         mean_regret=("selected_regret","mean"),worst_regret=("selected_regret","max"),
         top1=("selected_uf1_rank",lambda s:int((s==1).sum())),
         top2=("selected_uf1_rank",lambda s:int((s<=2).sum())),
         b_routes=("crossfit_expert",lambda s:int((s=="B").sum())),
         c_routes=("crossfit_expert",lambda s:int((s=="C").sum()))))
names={"PA1":"Scan","PA2":"Burst","PA3":"Sustain","PA4":"Hop","PA8":"Replay"}
t3["Target"]=t3.target.map(names)
t3=t3[["target","Target","n","uf1_mean","uf1_sd","kr_mean","kr_sd","osr_macro_f1_mean","osr_macro_f1_sd",
       "mean_regret","worst_regret","top1","top2","b_routes","c_routes"]]
t3.to_csv(OUT/"t03_gate_per_target.csv",index=False)
lines=[r"\begin{tabular}{lcccc}",r"\hline",
       r"Target & Unk. F1 & Known rej. & OSR F1 & B/C routes \\",r"\hline"]
for r in t3.itertuples(index=False):
    lines.append(f"{r.Target} & {r.uf1_mean:.3f} & {r.kr_mean:.3f} & {r.osr_macro_f1_mean:.3f} & {r.b_routes}/{r.c_routes} \\\\")
lines += [r"\hline",r"\end{tabular}",""]
(OUT/"t03_gate_per_target.tex").write_text("\n".join(lines))

# T4: evidence-partition comparison, not a naive head-to-head.
t4=pd.DataFrame([
("Evidence role","Historical fixed-surrogate baseline","Expanded robustness baseline","Deployable selector result"),
("Surrogate condition","Fixed Scan surrogate","All 20 ordered target-surrogate directions","Target-blind B/C expert gate over four candidates"),
("Replications","Historical MILCOM seed/configuration","6 per direction","6 per target; outer leave-one-target-out gate evaluation"),
("Evaluation units","4 held-out target folds","120 directional cases","30 held-out target×rep decisions"),
("Unknown F1","0.865","0.6975 ± 0.3056","0.9104 ± 0.1093"),
("Known rejection","0.050","0.0557 ± 0.0090","0.0562 ± 0.0060"),
("OSR macro-F1","0.881","0.8037 ± 0.1375","0.9039 ± 0.0718"),
("Unknown AUROC","0.891","Not frozen in canonical 120-row table","Not a gate selection metric"),
("Selection / calibration","Fixed surrogate; known-only 5% budget","No target-aware selector; evaluates transfer sensitivity","Rule-B margin gates Rule B vs Rule C; no held-out target outcomes at inference"),
("Claim boundary","Establishes fixed-surrogate DQNGuard result","Measures surrogate/seed transfer risk","Measures leakage-safe recovery of surrogate-selection performance"),
],columns=["Field","MILCOM fixed-Scan reference","Journal robustness study","Journal B/C gate"])
t4.to_csv(OUT/"t04_milcom_vs_journal_evidence.csv",index=False)

print("WROTE core tables to",OUT)
