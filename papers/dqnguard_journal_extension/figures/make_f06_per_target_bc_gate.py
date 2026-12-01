#!/usr/bin/env python3
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parents[3]
SRC=ROOT/"docs/experiments/multisurrogate_dqnguard/results/selector_group_outcomes_v1.csv"
OUT=ROOT/"papers/dqnguard_journal_extension/figures"
DATA=OUT/"data"
PA_ORDER=["PA1","PA2","PA3","PA4","PA8"]
PA_NAME={"PA1":"Scan","PA2":"Burst","PA3":"Sustain","PA4":"Hop","PA8":"Replay"}
SELECTORS=[("Rule_B","Rule B"),("Rule_C","Rule C"),("Frozen_BC_margin_gate_v1","B/C gate")]

df=pd.read_csv(SRC)
sub=df[df.selector.isin([x[0] for x in SELECTORS])].copy()
if len(sub)!=90: raise ValueError(f"expected 90 rows, found {len(sub)}")
summary=(sub.groupby(["target","selector"],as_index=False)
           .agg(n=("selected_uf1","size"),uf1_mean=("selected_uf1","mean"),uf1_sd=("selected_uf1","std"),
                kr_mean=("selected_kr","mean"),osr_mean=("selected_osr_macro_f1","mean")))
if not summary.n.eq(6).all(): raise ValueError("each target/selector must have six reps")
OUT.mkdir(parents=True,exist_ok=True); DATA.mkdir(parents=True,exist_ok=True)
summary.to_csv(DATA/"f06_per_target_bc_gate.csv",index=False)

x=np.arange(len(PA_ORDER)); width=0.24
fig,ax=plt.subplots(figsize=(6.5,3.0))
for k,(sel,label) in enumerate(SELECTORS):
    s=summary[summary.selector.eq(sel)].set_index("target").loc[PA_ORDER]
    ax.bar(x+(k-1)*width,s.uf1_mean,width,yerr=s.uf1_sd,capsize=2,label=label)
ax.set_xticks(x); ax.set_xticklabels([PA_NAME[p] for p in PA_ORDER],fontsize=7.5)
ax.set_ylabel("Selected Unknown F1",fontsize=8); ax.set_ylim(0,1.05)
ax.tick_params(axis="y",labelsize=7)
ax.legend(fontsize=7,frameon=True,ncol=1,loc="upper left")
fig.tight_layout(pad=0.35)
fig.savefig(OUT/"f06_per_target_bc_gate_uf1.pdf",bbox_inches="tight")
fig.savefig(OUT/"f06_per_target_bc_gate_uf1.png",dpi=300,bbox_inches="tight")
plt.close(fig)
print(summary.to_string(index=False))
