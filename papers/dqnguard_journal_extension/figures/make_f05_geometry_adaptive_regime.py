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

ANNOTATE={("PA2","p0t1"),("PA4","p0t1"),("PA4","p1t0"),("PA1","p0t1")}

def main():
    OUT.mkdir(parents=True,exist_ok=True); DATA.mkdir(parents=True,exist_ok=True)
    df=pd.read_csv(SOURCE)
    if len(df)!=30 or df.duplicated(["target","rep"]).any(): raise ValueError("Expected 30 unique selector cases")
    export=df.copy()
    export["target_name"]=export.target.map(PA_NAME)
    export["replication"]=export.rep.map(REP_NAME)
    export.to_csv(DATA/"f05_geometry_adaptive_regime_map.csv",index=False)

    fig,ax=plt.subplots(figsize=(6.5,3.45))
    for target in PA_ORDER:
        sub=df[df.target.eq(target)]
        ax.scatter(sub.b_margin,sub.delta_c_minus_b_uf1,s=29,label=PA_NAME[target])

    lo,hi=min(FOLD_THRESHOLDS),max(FOLD_THRESHOLDS)
    ax.axvspan(lo,hi,alpha=0.08)
    ax.axvline(FINAL_REFIT,linestyle="--",linewidth=1.0)
    ax.axhline(0.0,linestyle=":",linewidth=0.9)

    ax.set_xlabel("Confidence-geometry margin (top candidate − runner-up)",fontsize=8)
    ax.set_ylabel("Unknown F1 difference: feature − confidence",fontsize=8)
    ax.tick_params(labelsize=7.2)

    ymin,ymax=ax.get_ylim()
    ax.text(0.01,0.97,"Feature geometry performed better",transform=ax.transAxes,ha="left",va="top",fontsize=7)
    ax.text(0.01,0.03,"Confidence geometry performed better",transform=ax.transAxes,ha="left",va="bottom",fontsize=7)
    ax.text(0.015,0.52,"Adaptive choice:\nconfidence geometry",transform=ax.transAxes,ha="left",va="center",fontsize=7)
    ax.text(0.985,0.52,"Adaptive choice:\nfeature geometry",transform=ax.transAxes,ha="right",va="center",fontsize=7)
    ax.text(0.20,0.10,"correct switching",transform=ax.transAxes,ha="center",fontsize=6.8)
    ax.text(0.80,0.88,"correct switching",transform=ax.transAxes,ha="center",fontsize=6.8)

    for row in df.itertuples(index=False):
        if (row.target,row.rep) not in ANNOTATE: continue
        label=f"{PA_NAME[row.target]} — {REP_NAME[row.rep]}"
        xytext={
            ("PA2","p0t1"):(18,-8),
            ("PA4","p0t1"):(18,10),
            ("PA4","p1t0"):(16,13),
            ("PA1","p0t1"):(-115,-18),
        }[(row.target,row.rep)]
        ax.annotate(label,(row.b_margin,row.delta_c_minus_b_uf1),xytext=xytext,
                    textcoords="offset points",fontsize=6.7,
                    arrowprops={"arrowstyle":"-","linewidth":0.55})

    ax.legend(fontsize=6.8,ncol=5,frameon=False,loc="upper center",bbox_to_anchor=(0.5,-0.16))
    ax.text(FINAL_REFIT,1.01,"full-data refit",transform=ax.get_xaxis_transform(),ha="center",va="bottom",fontsize=6.8)
    ax.text((lo+hi)/2,0.99,"outer-fold threshold range",transform=ax.get_xaxis_transform(),ha="center",va="top",fontsize=6.4)

    fig.tight_layout(pad=0.45)
    fig.savefig(OUT_PDF,bbox_inches="tight")
    fig.savefig(OUT_PNG,dpi=300,bbox_inches="tight")
    plt.close(fig)
    print(f"SOURCE={SOURCE}"); print(f"WROTE={OUT_PDF}")

if __name__=="__main__":
    main()
