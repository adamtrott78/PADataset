#!/usr/bin/env python3
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

ROOT=Path(__file__).resolve().parents[3]
SRC=ROOT/"docs/experiments/multisurrogate_dqnguard/results/selector_group_outcomes_v1.csv"
OUT=ROOT/"papers/dqnguard_journal_extension/figures"
DATA=OUT/"data"
SELECTORS=[("Rule_A","Rule A"),("Rule_B","Rule B"),("Rule_C","Rule C"),("Frozen_BC_margin_gate_v1","B/C gate")]

df=pd.read_csv(SRC)
sub=df[df.selector.isin([x[0] for x in SELECTORS])].copy()
if len(sub)!=120: raise ValueError(f"expected 120 rows, found {len(sub)}")
OUT.mkdir(parents=True,exist_ok=True); DATA.mkdir(parents=True,exist_ok=True)

summary=(sub.groupby("selector",as_index=False)
           .agg(n=("uf1_regret","size"),mean_regret=("uf1_regret","mean"),
                median_regret=("uf1_regret","median"),worst_regret=("uf1_regret","max"),
                top1=("selected_uf1_rank",lambda s:int((s==1).sum())),
                top2=("selected_uf1_rank",lambda s:int((s<=2).sum()))))
summary.to_csv(DATA/"f07_selector_regret_rank_summary.csv",index=False)

# F07a: regret distribution
series=[]; labels=[]
for sel,label in SELECTORS:
    vals=sub.loc[sub.selector.eq(sel),"uf1_regret"].to_numpy()
    series.append(vals); labels.append(label)
fig,ax=plt.subplots(figsize=(5.5,2.9))
ax.boxplot(
    series,
    tick_labels=labels,
    showmeans=True,
    medianprops={"color":"tab:orange","linewidth":1.5},
    meanprops={"marker":"^","markerfacecolor":"tab:green","markeredgecolor":"tab:green","markersize":7},
    flierprops={"marker":"o","markerfacecolor":"none","markeredgecolor":"black","markersize":6,"linestyle":"none"},
)
ax.set_ylabel("Unknown F1 regret",fontsize=8)
ax.tick_params(axis="x",labelsize=7.5); ax.tick_params(axis="y",labelsize=7)

legend_handles=[
    Line2D([0],[0],color="tab:orange",lw=1.5,label="Median"),
    Line2D([0],[0],marker="^",linestyle="None",markerfacecolor="tab:green",markeredgecolor="tab:green",markersize=7,label="Mean"),
    Line2D([0],[0],marker="o",linestyle="None",markerfacecolor="none",markeredgecolor="black",markersize=6,label="Outliers"),
]
ax.legend(handles=legend_handles,loc="upper left",fontsize=7,frameon=True)

fig.tight_layout(pad=0.35)
fig.savefig(OUT/"f07a_selector_uf1_regret.pdf",bbox_inches="tight")
fig.savefig(OUT/"f07a_selector_uf1_regret.png",dpi=300,bbox_inches="tight")
plt.close(fig)

# F07b: selected-surrogate rank counts
rank_rows=[]
for sel,label in SELECTORS:
    s=sub.loc[sub.selector.eq(sel),"selected_uf1_rank"]
    for rank in [1,2,3,4]:
        rank_rows.append({"selector":sel,"label":label,"rank":rank,"count":int((s==rank).sum())})
rank_df=pd.DataFrame(rank_rows)
rank_df.to_csv(DATA/"f07_selector_rank_counts.csv",index=False)

x=np.arange(len(SELECTORS)); width=0.18
fig,ax=plt.subplots(figsize=(5.5,2.9))
for i,rank in enumerate([1,2,3,4]):
    vals=[]
    for sel,_ in SELECTORS:
        vals.append(int(rank_df[(rank_df.selector==sel)&(rank_df["rank"]==rank)]["count"].iloc[0]))
    ax.bar(x+(i-1.5)*width,vals,width,label=f"Rank {rank}")
ax.set_xticks(x); ax.set_xticklabels([x[1] for x in SELECTORS],fontsize=7.5)
ax.set_ylabel("Decision groups (n=30)",fontsize=8)
ax.tick_params(axis="y",labelsize=7)
ax.legend(fontsize=7,frameon=False,ncol=4)
fig.tight_layout(pad=0.35)
fig.savefig(OUT/"f07b_selector_rank_distribution.pdf",bbox_inches="tight")
fig.savefig(OUT/"f07b_selector_rank_distribution.png",dpi=300,bbox_inches="tight")
plt.close(fig)

print(summary.to_string(index=False))
