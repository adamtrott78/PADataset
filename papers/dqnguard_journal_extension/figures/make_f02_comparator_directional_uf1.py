#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT=Path(__file__).resolve().parents[3]
SOURCE=ROOT/"docs/experiments/multisurrogate_dqnguard/results/all_seed_l2o_cell_summary_v1.csv"
OUT=ROOT/"papers/dqnguard_journal_extension/figures"
DATA=OUT/"data"
OUT_PDF=OUT/"f02_comparator_directional_uf1.pdf"
OUT_PNG=OUT/"f02_comparator_directional_uf1.png"

PA_ORDER=["PA1","PA2","PA3","PA4","PA8"]
PA_NAME={"PA1":"Scan","PA2":"Burst","PA3":"Sustain","PA4":"Hop","PA8":"Replay"}
METHODS=[("DQN-IDS-style","RF-adapted DQN-IDS"),("VarMax","VarMax")]

def matrix_for(df,method):
    sub=df[df.method.eq(method)]
    if len(sub)!=20: raise ValueError(f"{method}: expected 20 directions, got {len(sub)}")
    mat=pd.DataFrame(np.nan,index=PA_ORDER,columns=PA_ORDER,dtype=float)
    for r in sub.itertuples(index=False): mat.loc[r.target,r.surrogate]=float(r.uf1_mean)
    return mat

def main():
    OUT.mkdir(parents=True,exist_ok=True); DATA.mkdir(parents=True,exist_ok=True)
    df=pd.read_csv(SOURCE)
    if len(df)!=60 or not df.n_reps.eq(6).all(): raise ValueError("Expected 60 six-replication summary rows")
    df[df.method.isin([m for m,_ in METHODS])].to_csv(DATA/"f02_comparator_directional_uf1.csv",index=False)

    fig,axes=plt.subplots(1,2,figsize=(6.5,2.9),sharex=True,sharey=True)
    labels=[PA_NAME[p] for p in PA_ORDER]
    im=None
    for ax,(method,title) in zip(axes,METHODS):
        mat=matrix_for(df,method)
        im=ax.imshow(np.ma.masked_invalid(mat.to_numpy(float)),vmin=0,vmax=1,aspect="equal")
        ax.set_xticks(np.arange(5)); ax.set_yticks(np.arange(5))
        ax.set_xticklabels(labels,rotation=35,ha="right",fontsize=7.2)
        ax.set_yticklabels(labels,fontsize=7.2)
        ax.set_title(title,fontsize=8.5)
        ax.set_xlabel("Surrogate behavior",fontsize=8)
        for i,t in enumerate(PA_ORDER):
            best=mat.loc[t].dropna().idxmax()
            for j,s in enumerate(PA_ORDER):
                v=mat.iloc[i,j]
                if np.isnan(v): continue
                ax.text(j,i,f"{v:.2f}",ha="center",va="center",fontsize=7.1,
                        fontweight="bold" if s==best else "normal")
        ax.tick_params(which="both",length=0)
        for spine in ax.spines.values(): spine.set_linewidth(0.6)
    axes[0].set_ylabel("Target unknown behavior",fontsize=8)
    cbar=fig.colorbar(im,ax=axes.ravel().tolist(),fraction=0.025,pad=0.025)
    cbar.set_label("Unknown F1",fontsize=8); cbar.ax.tick_params(labelsize=7)
    fig.subplots_adjust(left=0.08,right=0.91,bottom=0.22,top=0.90,wspace=0.20)
    fig.savefig(OUT_PDF,bbox_inches="tight")
    fig.savefig(OUT_PNG,dpi=300,bbox_inches="tight")
    plt.close(fig)
    print(f"SOURCE={SOURCE}"); print(f"WROTE={OUT_PDF}")

if __name__=="__main__":
    main()
