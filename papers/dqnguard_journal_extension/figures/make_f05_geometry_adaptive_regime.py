#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

ROOT=Path(__file__).resolve().parents[3]
SOURCE=ROOT/"docs/experiments/multisurrogate_dqnguard/results/bc_gate_explanation_v1.csv"
OUT=ROOT/"papers/dqnguard_journal_extension/figures"
DATA=OUT/"data"
OUT_PDF=OUT/"f05_geometry_adaptive_regime_map.pdf"
OUT_PNG=OUT/"f05_geometry_adaptive_regime_map.png"

PA_ORDER=["PA1","PA2","PA3","PA4","PA8"]
PA_NAME={"PA1":"Scan","PA2":"Burst","PA3":"Sustain","PA4":"Hop","PA8":"Replay"}
REP_NAME={
    "p0t0":"Reference","p1t0":"Partition 1","p2t0":"Partition 2",
    "p3t0":"Partition 3","p4t0":"Partition 4","p0t1":"Training seed",
}
FINAL_REFIT=39.37067277177854
FOLD_THRESHOLDS=[43.11987258921783,39.37067277177854,39.37067277177854,39.37067277177854,37.09454743902094]

ANNOTATIONS={
    ("PA2","p0t1"):(18,12),
    ("PA4","p0t1"):(18,12),
    ("PA4","p1t0"):(42,-10),
    ("PA1","p0t1"):(-100,-18),
}

def main():
    OUT.mkdir(parents=True,exist_ok=True); DATA.mkdir(parents=True,exist_ok=True)
    df=pd.read_csv(SOURCE)
    if len(df)!=30 or df.duplicated(["target","rep"]).any():
        raise ValueError("Expected 30 unique selector cases")

    export=df.copy()
    export["target_name"]=export.target.map(PA_NAME)
    export["replication"]=export.rep.map(REP_NAME)
    export.to_csv(DATA/"f05_geometry_adaptive_regime_map.csv",index=False)

    fig,ax=plt.subplots(figsize=(6.5,3.55))
    for target in PA_ORDER:
        sub=df[df.target.eq(target)]
        ax.scatter(sub.b_margin,sub.delta_c_minus_b_uf1,s=29,label=PA_NAME[target],zorder=3)

    lo,hi=min(FOLD_THRESHOLDS),max(FOLD_THRESHOLDS)
    ax.axvspan(lo,hi,alpha=0.08,zorder=0)
    ax.axvline(FINAL_REFIT,linestyle="--",linewidth=1.0,zorder=1)
    ax.axhline(0.0,linestyle=":",linewidth=0.9,zorder=1)

    ax.set_xlabel("Confidence-geometry margin (top candidate − runner-up)",fontsize=8)
    ax.set_ylabel("Unknown F1 difference: feature − confidence",fontsize=8)
    ax.tick_params(labelsize=7.2)

    # Quadrant semantics: threshold side says which geometry the adaptive policy uses;
    # the y sign says which geometry retrospectively performed better.
    bbox={"boxstyle":"round,pad=0.18","facecolor":"white","alpha":0.78,"edgecolor":"none"}
    ax.text(0.015,0.94,"Feature better;\nadaptive chose confidence\n(error region)",
            transform=ax.transAxes,ha="left",va="top",fontsize=6.6,bbox=bbox)
    ax.text(0.985,0.94,"Feature better;\nadaptive chose feature\n(correct region)",
            transform=ax.transAxes,ha="right",va="top",fontsize=6.6,bbox=bbox)
    ax.text(0.015,0.06,"Confidence better;\nadaptive chose confidence\n(correct region)",
            transform=ax.transAxes,ha="left",va="bottom",fontsize=6.6,bbox=bbox)
    ax.text(0.985,0.06,"Confidence better;\nadaptive chose feature\n(error region)",
            transform=ax.transAxes,ha="right",va="bottom",fontsize=6.6,bbox=bbox)

    for row in df.itertuples(index=False):
        key=(row.target,row.rep)
        if key not in ANNOTATIONS:
            continue
        label=f"{PA_NAME[row.target]} — {REP_NAME[row.rep]}"
        ax.annotate(label,(row.b_margin,row.delta_c_minus_b_uf1),
                    xytext=ANNOTATIONS[key],textcoords="offset points",
                    fontsize=6.5,ha="left",
                    arrowprops={"arrowstyle":"-","linewidth":0.55},
                    bbox={"boxstyle":"round,pad=0.12","facecolor":"white","alpha":0.82,"edgecolor":"none"})

    ax.text(FINAL_REFIT,1.015,"full-data refit",transform=ax.get_xaxis_transform(),
            ha="center",va="bottom",fontsize=6.6)
    ax.text((lo+hi)/2,-0.07,"outer-fold threshold range",transform=ax.get_xaxis_transform(),
            ha="center",va="top",fontsize=6.3)

    ax.legend(fontsize=6.8,ncol=5,frameon=False,loc="upper center",bbox_to_anchor=(0.5,-0.18))
    fig.subplots_adjust(left=0.12,right=0.98,bottom=0.27,top=0.93)
    fig.savefig(OUT_PDF,bbox_inches="tight")
    fig.savefig(OUT_PNG,dpi=300,bbox_inches="tight")
    plt.close(fig)
    print(f"SOURCE={SOURCE}"); print(f"WROTE={OUT_PDF}")

if __name__=="__main__":
    main()
