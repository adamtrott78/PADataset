# DQNGuard journal extension evidence map

This file connects paper-facing claims and figures to exact tracked evidence.

## Evidence hierarchy

1. evaluator/run provenance and scientific execution checkpoints;
2. canonical per-direction result rows;
3. reviewed derived tables;
4. generated figure/table assets;
5. manuscript prose.

A later layer must not override an earlier layer.

## Core claim map

| Claim / artifact | Primary evidence | Supporting evidence |
|---|---|---|
| Historical DQNGuard architecture, OTA setup, fixed-surrogate MILCOM result | `papers/milcom2026/PAPER_GROUND_TRUTH.md` | `papers/milcom2026/PAPER_EVIDENCE_MAP.md`, historical sections |
| Paper-composition methodology | `papers/CONTEXT.md` | `papers/milcom2026/CONTEXT.md` |
| Numerical result provenance rules | `experiments/context/RESULTS.md` | reducer/generator sources |
| 120 directional robustness cases | `docs/experiments/multisurrogate_dqnguard/results/canonical_final_osr_120_v1.csv` | PADataset execution SHA `befe383fd67c8bca8d8ce370344b33c7e13cd52f` |
| Six-rep cell means/SDs | `docs/experiments/multisurrogate_dqnguard/results/all_seed_l2o_cell_summary_v1.csv` | canonical 120-direction table |
| Overall method comparison | `docs/experiments/multisurrogate_dqnguard/results/final_method_comparison_v1.csv` | canonical 120-direction table |
| Frozen B/C protocol and thresholds | `docs/experiments/multisurrogate_dqnguard/results/surrogate_all_bc_gate_summary_v1.json` | `SURROGATE_ALL_BC_GATE_V1.md` |
| Exact 30 cross-fitted gate decisions | `docs/experiments/multisurrogate_dqnguard/results/surrogate_all_bc_gate_crossfit_v1.csv` | gate summary JSON |
| B-margin vs C-minus-B relationship | `docs/experiments/multisurrogate_dqnguard/results/bc_gate_explanation_v1.csv` | canonical selector outcomes |
| Rule A/B/C/gate rank and regret | `docs/experiments/multisurrogate_dqnguard/results/selector_group_outcomes_v1.csv` | canonical 120-direction table + frozen selector decisions |
| MTH602 stop-rule decision | `docs/experiments/multisurrogate_dqnguard/TASK.md` | Workspace Control durable task |
| Journal scope / Future Work boundary | `docs/experiments/multisurrogate_dqnguard/JOURNAL_EXTENSION_PLAN.md` | professor guidance recorded 2026-12-01 |

## Figure evidence map

| Figure | Claim role | Data input |
|---|---|---|
| F1 DQNGuard six-rep 20-cell heatmap | Surrogate identity strongly changes DQNGuard transfer | `all_seed_l2o_cell_summary_v1.csv`, method=DQNGuard |
| F2 three-method heatmaps | Directional robustness differs across DQNGuard, DQN-IDS-style, VarMax | `all_seed_l2o_cell_summary_v1.csv` |
| F3 overall 120-direction comparison | Mean/dispersion and KR tradeoffs across methods | `canonical_final_osr_120_v1.csv` + `final_method_comparison_v1.csv` |
| F4 selector progression | A/B/C improve over random; B/C gate approaches diagnostic oracles | `final_method_comparison_v1.csv` |
| F5 gate-explanation scatter | Rule-B score margin acts as expert-regime indicator | `bc_gate_explanation_v1.csv` |
| F6 per-target B/C/gate | Gate suppresses Burst/PA2 catastrophic Rule-C behavior | `selector_group_outcomes_v1.csv` |
| F7 regret/rank distribution | Gate sharply reduces typical selector regret | `selector_group_outcomes_v1.csv` |
| F8 seed responsiveness / choice grid | Distinguish real target/seed changes from unstable selector switching | `selector_group_outcomes_v1.csv` |

## Table evidence map

| Table | Input |
|---|---|
| T1 all-120 method summary | `final_method_comparison_v1.csv` method-baseline rows |
| T2 selector summary | `final_method_comparison_v1.csv` selector/oracle rows |
| T3 frozen gate per target | `surrogate_all_bc_gate_crossfit_v1.csv`, grouped by target |
| T4 MILCOM reference vs expanded journal evidence | historical MILCOM ground truth + current ground truth; label evidence partitions explicitly |

## Writing boundary

The new manuscript should start from the historical MILCOM technical content only after checking it against the current evidence files. The initial problem framing, PA definition, DQNGuard architecture, and much related work can be retained with targeted revision.

The journal-specific novelty must come from the new robustness design, all-seed evaluation, selector analysis, B/C gate, and tail-risk discussion.

No prose should claim a figure/table result before the corresponding generated asset has been rebuilt from its tracked input and visually reviewed.
