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
PA_SHORT={"PA1":"S","PA2":"B","PA3":"Su","PA4":"H","PA8":"R"}
REP_ORDER=["p0t0","p1t0","p2t0","p3t0","p4t0","p0t1"]
SELECTORS=[
    ("Rule_A","A"),
    ("Rule_B","B"),
    ("Rule_C","C"),
    ("Frozen_BC_margin_gate_v1","Gate"),
    ("Full_four_surrogate_oracle","Oracle"),
]

df=pd.read_csv(SRC)
sub=df[df.selector.isin([x[0] for x in SELECTORS])].copy()
if len(sub)!=150: raise ValueError(f"expected 150 rows, found {len(sub)}")
if sub.selected_surrogate.isna().any(): raise ValueError("missing selected surrogate")
if sub.duplicated(["target","rep","selector"]).any(): raise ValueError("duplicate selector group rows")

rows=[]; labels=[]
for target in PA_ORDER:
    for selector,label in SELECTORS:
        rows.append((target,selector))
        labels.append(f"{PA_NAME[target]} · {label}")

code={p:i for i,p in enumerate(PA_ORDER)}
mat=np.full((len(rows),len(REP_ORDER)),np.nan)
out_rows=[]
for i,(target,selector) in enumerate(rows):
    s=sub[(sub.target==target)&(sub.selector==selector)].set_index("rep").loc[REP_ORDER]
    for j,rep in enumerate(REP_ORDER):
        surrogate=s.loc[rep,"selected_surrogate"]
        mat[i,j]=code[surrogate]
        out_rows.append({"target":target,"selector":selector,"rep":rep,"selected_surrogate":surrogate})

OUT.mkdir(parents=True,exist_ok=True); DATA.mkdir(parents=True,exist_ok=True)
pd.DataFrame(out_rows).to_csv(DATA/"f08_seed_responsiveness_choice_grid.csv",index=False)

fig,ax=plt.subplots(figsize=(6.8,7.2))
im=ax.imshow(mat,aspect="auto",vmin=-0.5,vmax=4.5)
ax.set_xticks(np.arange(len(REP_ORDER))); ax.set_xticklabels(REP_ORDER,fontsize=7.5)
ax.set_yticks(np.arange(len(labels))); ax.set_yticklabels(labels,fontsize=6.5)
ax.set_xlabel("Replication",fontsize=8)
for i in range(mat.shape[0]):
    for j in range(mat.shape[1]):
        surrogate=PA_ORDER[int(mat[i,j])]
        ax.text(j,i,PA_SHORT[surrogate],ha="center",va="center",fontsize=6.5)
cbar=fig.colorbar(im,ax=ax,fraction=0.035,pad=0.02,ticks=np.arange(5))
cbar.ax.set_yticklabels([PA_NAME[p] for p in PA_ORDER],fontsize=7)
cbar.set_label("Selected surrogate",fontsize=8)
fig.tight_layout(pad=0.35)
fig.savefig(OUT/"f08_seed_responsiveness_choice_grid.pdf",bbox_inches="tight")
fig.savefig(OUT/"f08_seed_responsiveness_choice_grid.png",dpi=300,bbox_inches="tight")
plt.close(fig)
print(f"ROWS={len(out_rows)}")
