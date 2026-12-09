#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

ROOT=Path(__file__).resolve().parents[3]
SOURCE=ROOT/"docs/experiments/multisurrogate_dqnguard/results/selector_group_outcomes_v1.csv"
OUT=ROOT/"papers/dqnguard_journal_extension/figures"
DATA=OUT/"data"
OUT_PDF=OUT/"f07_selector_uf1_regret.pdf"
OUT_PNG=OUT/"f07_selector_uf1_regret.png"

SELECTORS=[
    ("Rule_A","Surrogate recall"),
    ("Rule_B","Confidence geometry"),
    ("Rule_C","Feature geometry"),
    ("Frozen_BC_margin_gate_v1","Geometry-adaptive"),
]

def main():
    OUT.mkdir(parents=True,exist_ok=True); DATA.mkdir(parents=True,exist_ok=True)
    df=pd.read_csv(SOURCE)
    sub=df[df.selector.isin([x[0] for x in SELECTORS])].copy()
    if len(sub)!=120: raise ValueError(f"Expected 120 selector rows; found {len(sub)}")

    summary=(sub.groupby("selector",as_index=False)
             .agg(n=("uf1_regret","size"),mean_regret=("uf1_regret","mean"),
                  median_regret=("uf1_regret","median"),worst_regret=("uf1_regret","max"),
                  top1=("selected_uf1_rank",lambda s:int((s==1).sum())),
                  top2=("selected_uf1_rank",lambda s:int((s<=2).sum()))))
    summary.to_csv(DATA/"f07_selector_regret_summary.csv",index=False)

    series=[]; labels=[]
    for sel,label in SELECTORS:
        series.append(sub.loc[sub.selector.eq(sel),"uf1_regret"].to_numpy())
        labels.append(label)

    fig,ax=plt.subplots(figsize=(5.6,2.75))
    ax.boxplot(series,tick_labels=labels,showmeans=True)
    ax.set_ylabel("U-F1 regret to retrospective best surrogate",fontsize=8)
    ax.set_ylim(bottom=0)
    ax.tick_params(axis="x",labelsize=7.2,rotation=15)
    ax.tick_params(axis="y",labelsize=7)
    ax.axhline(0,linewidth=0.7)
    fig.tight_layout(pad=0.35)
    fig.savefig(OUT_PDF,bbox_inches="tight")
    fig.savefig(OUT_PNG,dpi=300,bbox_inches="tight")
    plt.close(fig)
    print(summary.to_string(index=False)); print(f"WROTE={OUT_PDF}")

if __name__=="__main__":
    main()
