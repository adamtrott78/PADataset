# Figure build status — v1

Status: **FIRST-PASS FIGURE PACKAGE COMPLETE**

The eight planned figure concepts in `FIGURE_PLAN.md` have been rendered from the frozen tracked data with no new model training or experiment execution.

## Completed renderers

1. `make_f01_dqnguard_allseed_ts_uf1.py`
   - DQNGuard six-rep averaged 20-cell Target--Surrogate U-F1 heatmap.
2. `make_f02_three_method_allseed_ts_uf1.py`
   - separate DQNGuard, DQN-IDS-style, and VarMax heatmap panels with a common [0,1] scale.
3. `make_f03_overall_120_method_comparison.py`
   - separate U-F1, KR, and OSR macro-F1 mean±SD plots over all 120 directional cases.
4. `make_f04_selector_progression.py`
   - Random → A → B → C → deployable B/C gate → B/C meta-oracle → full oracle progression.
5. `make_f05_bc_gate_explanation.py`
   - Rule-B top1–top2 margin vs U-F1(C)−U-F1(B), with target identity and threshold reference.
6. `make_f06_per_target_bc_gate.py`
   - per-target Rule B / Rule C / B-C gate comparison across six reps.
7. `make_f07_selector_regret_rank.py`
   - selector regret distribution and selected-surrogate rank distribution.
8. `make_f08_seed_responsiveness_choice_grid.py`
   - target × selector × replication selected-surrogate grid.

## First-pass review findings

- F1 clearly exposes the central surrogate-transfer problem. Burst/PA2 ranges from mean U-F1 0.092 with Hop as surrogate to 0.985 with Replay.
- F2 shows qualitatively different directional behavior across DQNGuard, DQN-IDS-style, and VarMax under the same 20-cell structure.
- F3 confirms the all-120 operating-point tradeoff:
  - DQNGuard U-F1 0.6975 ± 0.3056, KR 0.0557 ± 0.0090, OSR macro-F1 0.8037 ± 0.1375.
  - DQN-IDS-style U-F1 0.3106 ± 0.3477, KR 0.1782 ± 0.3042, OSR macro-F1 0.5579 ± 0.1449.
  - VarMax U-F1 0.7184 ± 0.2099, KR 0.1459 ± 0.0289, OSR macro-F1 0.7599 ± 0.0867.
- F4 makes the oracle-gap result explicit: random 0.6975 → Rule B 0.8534 → B/C gate 0.9104 → B/C meta-oracle 0.9278 → full oracle 0.9418.
- F5 visually supports the gate interpretation and exposes the avoided Burst p0t1 and Hop p0t1 Rule-C catastrophes.
- F6 makes Burst tail suppression visible: the gate equals Rule B across Burst and avoids Rule C's high-variance collapse.
- F7 shows the gate's regret distribution is substantially tighter, with median regret 0 and 18/30 rank-1 choices.
- F8 documents selector/seed responsiveness and shows which surrogate identities drive each target's decisions.

## Artifact package

Conversation export package SHA-256:

`7461fee76ec254fd6f9be65efa8978456b60b44596533bffa517fb31720feb2d`

The package contains first-pass PNG/PDF outputs, plotted-data CSVs, and a SHA-256 manifest. The repository renderers plus tracked canonical data remain the reproducibility authority.

## Next step

Do **not** run more experiments.

Next:
1. review figure presentation/caption choices and freeze publication versions;
2. generate T1–T4 from the tracked sources;
3. use the frozen figures/tables to write the MTH602 presentation/report and the journal Methods/Experimental Design/Results/Discussion in parallel;
4. preserve synthetic/generated surrogate work as Future Work.
