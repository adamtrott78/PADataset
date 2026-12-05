#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
SOURCE = ROOT / "docs/experiments/multisurrogate_dqnguard/results/all_seed_l2o_cell_summary_v1.csv"
OUTDIR = ROOT / "papers/dqnguard_journal_extension/figures"
DATADIR = OUTDIR / "data"
OUT_PDF = OUTDIR / "f01_dqnguard_allseed_ts_uf1.pdf"
OUT_PNG = OUTDIR / "f01_dqnguard_allseed_ts_uf1.png"
OUT_CSV = DATADIR / "f01_dqnguard_allseed_ts_uf1.csv"

PA_ORDER = ["PA1", "PA2", "PA3", "PA4", "PA8"]
PA_NAME = {"PA1":"Scan","PA2":"Burst","PA3":"Sustain","PA4":"Hop","PA8":"Replay"}

def load_source() -> pd.DataFrame:
    df = pd.read_csv(SOURCE)
    required={"target","surrogate","method","n_reps","uf1_mean","uf1_sd"}
    missing=required-set(df.columns)
    if missing: raise ValueError(f"Missing required columns: {sorted(missing)}")
    df=df.loc[df["method"].eq("DQNGuard")].copy()
    if len(df)!=20: raise ValueError(f"Expected 20 DQNGuard directed cells; found {len(df)}")
    if not df["n_reps"].eq(6).all(): raise ValueError("Every direction must aggregate six robustness replications")
    if df.duplicated(["target","surrogate"]).any(): raise ValueError("Duplicate target/surrogate directions")
    if (df["target"]==df["surrogate"]).any(): raise ValueError("Target cannot serve as its own surrogate")
    df["target_name"]=df["target"].map(PA_NAME)
    df["surrogate_name"]=df["surrogate"].map(PA_NAME)
    return df

def matrix_for(df: pd.DataFrame) -> pd.DataFrame:
    mat=pd.DataFrame(np.nan,index=PA_ORDER,columns=PA_ORDER,dtype=float)
    for row in df.itertuples(index=False):
        mat.loc[row.target,row.surrogate]=float(row.uf1_mean)
    return mat

def main() -> None:
    OUTDIR.mkdir(parents=True,exist_ok=True); DATADIR.mkdir(parents=True,exist_ok=True)
    df=load_source()
    df[["target_name","surrogate_name","n_reps","uf1_mean","uf1_sd"]].to_csv(OUT_CSV,index=False)
    mat=matrix_for(df)
    labels=[PA_NAME[p] for p in PA_ORDER]

    fig,ax=plt.subplots(figsize=(3.55,2.85))
    im=ax.imshow(np.ma.masked_invalid(mat.to_numpy(float)),vmin=0.0,vmax=1.0,aspect="equal")
    ax.set_xticks(np.arange(5)); ax.set_yticks(np.arange(5))
    ax.set_xticklabels(labels,rotation=35,ha="right",fontsize=7.5)
    ax.set_yticklabels(labels,fontsize=7.5)
    ax.set_xlabel("Surrogate behavior",fontsize=8)
    ax.set_ylabel("Target unknown behavior",fontsize=8)

    for i,target in enumerate(PA_ORDER):
        best=mat.loc[target].dropna().idxmax()
        for j,sur in enumerate(PA_ORDER):
            v=mat.iloc[i,j]
            if np.isnan(v):
                continue
            ax.text(j,i,f"{v:.2f}",ha="center",va="center",fontsize=7.5,
                    fontweight="bold" if sur==best else "normal")

    cbar=fig.colorbar(im,ax=ax,fraction=0.048,pad=0.03)
    cbar.set_label("Unknown F1",fontsize=8); cbar.ax.tick_params(labelsize=7)
    ax.tick_params(which="both",length=0)
    for spine in ax.spines.values(): spine.set_linewidth(0.6)
    fig.tight_layout(pad=0.25)
    fig.savefig(OUT_PDF,bbox_inches="tight")
    fig.savefig(OUT_PNG,dpi=300,bbox_inches="tight")
    plt.close(fig)
    print(f"SOURCE={SOURCE}"); print(f"ROWS={len(df)}"); print(f"WROTE={OUT_PDF}")

if __name__=="__main__":
    main()
