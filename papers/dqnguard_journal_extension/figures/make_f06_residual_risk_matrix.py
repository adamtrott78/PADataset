#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import numpy as np
import pandas as pd

ROOT=Path(__file__).resolve().parents[3]
SOURCE=ROOT/"docs/experiments/multisurrogate_dqnguard/results/surrogate_all_bc_gate_crossfit_v1.csv"
OUT=ROOT/"papers/dqnguard_journal_extension/figures"
DATA=OUT/"data"
OUT_PDF=OUT/"f06_geometry_selector_residual_matrix.pdf"
OUT_PNG=OUT/"f06_geometry_selector_residual_matrix.png"

PA_ORDER=["PA1","PA2","PA3","PA4","PA8"]
PA_NAME={"PA1":"Scan","PA2":"Burst","PA3":"Sustain","PA4":"Hop","PA8":"Replay"}
REP_ORDER=["p0t0","p1t0","p2t0","p3t0","p4t0","p0t1"]
REP_NAME={
    "p0t0":"Reference","p1t0":"Partition 1","p2t0":"Partition 2",
    "p3t0":"Partition 3","p4t0":"Partition 4","p0t1":"Training seed",
}
EXPERT={"B":"Conf.","C":"Feat."}

def main():
    OUT.mkdir(parents=True,exist_ok=True); DATA.mkdir(parents=True,exist_ok=True)
    df=pd.read_csv(SOURCE)
    if len(df)!=30 or df.duplicated(["target","rep"]).any(): raise ValueError("Expected 30 unique cross-fitted cases")

    export=df.copy()
    export["target_name"]=export.target.map(PA_NAME)
    export["replication"]=export.rep.map(REP_NAME)
    export["geometry_choice"]=export.crossfit_expert.map(EXPERT)
    export.to_csv(DATA/"f06_geometry_selector_residual_matrix.csv",index=False)

    regret=np.full((5,6),np.nan)
    choice=np.empty((5,6),dtype=object)
    for i,t in enumerate(PA_ORDER):
        for j,r in enumerate(REP_ORDER):
            row=df[(df.target==t)&(df.rep==r)].iloc[0]
            regret[i,j]=float(row.selected_regret)
            choice[i,j]=EXPERT[row.crossfit_expert]

    fig,ax=plt.subplots(figsize=(6.5,2.85))
    im=ax.imshow(regret,vmin=0.0,vmax=max(0.30,float(np.nanmax(regret))),aspect="auto")
    ax.set_xticks(np.arange(6)); ax.set_yticks(np.arange(5))
    ax.set_xticklabels([REP_NAME[r] for r in REP_ORDER],rotation=25,ha="right",fontsize=7.1)
    ax.set_yticklabels([PA_NAME[p] for p in PA_ORDER],fontsize=7.4)
    ax.set_xlabel("Robustness replication",fontsize=8)
    ax.set_ylabel("Target unknown behavior",fontsize=8)
    ax.tick_params(which="both",length=0)

    worst=np.unravel_index(np.nanargmax(regret),regret.shape)
    for i in range(5):
        for j in range(6):
            txt=f"{choice[i,j]}\n{regret[i,j]:.3f}"
            ax.text(j,i,txt,ha="center",va="center",fontsize=6.7,
                    fontweight="bold" if (i,j)==worst else "normal")
    ax.add_patch(Rectangle((worst[1]-0.48,worst[0]-0.48),0.96,0.96,fill=False,linewidth=1.2))

    cbar=fig.colorbar(im,ax=ax,fraction=0.035,pad=0.025)
    cbar.set_label("U-F1 regret to retrospective best surrogate",fontsize=7.8)
    cbar.ax.tick_params(labelsize=6.8)
    ax.text(1.0,1.03,"Cell text: selected geometry / regret",transform=ax.transAxes,ha="right",va="bottom",fontsize=6.8)
    fig.tight_layout(pad=0.35)
    fig.savefig(OUT_PDF,bbox_inches="tight")
    fig.savefig(OUT_PNG,dpi=300,bbox_inches="tight")
    plt.close(fig)
    print(f"SOURCE={SOURCE}"); print(f"WORST={PA_NAME[PA_ORDER[worst[0]]]} / {REP_NAME[REP_ORDER[worst[1]]]} / {regret[worst]:.6f}")
    print(f"WROTE={OUT_PDF}")

if __name__=="__main__":
    main()
