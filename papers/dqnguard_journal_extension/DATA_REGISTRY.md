# Journal data registry

## Evidence rule

Preserve the same chain used for the MILCOM paper:

`source revision -> data/cache identity -> config/checkpoint -> evaluator/calibration -> per-run result -> reviewed aggregate -> paper asset -> paper claim`

Generated figures are never the authority for a numerical claim. Their tracked input table and upstream provenance are.

## Historical MILCOM evidence

| Role | Location |
|---|---|
| Historical paper ground truth | `papers/milcom2026/PAPER_GROUND_TRUTH.md` |
| Historical claim/evidence map | `papers/milcom2026/PAPER_EVIDENCE_MAP.md` |
| Historical methodology | `papers/milcom2026/sections/3-methodology.tex` |
| Historical experiments | `papers/milcom2026/sections/4-experiments.tex` |
| Historical results | `papers/milcom2026/sections/5-results.tex` |
| Historical discussion | `papers/milcom2026/sections/6-discussion.tex` |
| Historical TS matrix generator | `papers/milcom2026/figures/target_surrogate_matrix/make_target_surrogate_matrix.py` |
| Historical main-table generator | `papers/milcom2026/tables/main_results/make_main_results_table.py` |
| Reusable paper methodology | `papers/CONTEXT.md` |
| Result/provenance methodology | `experiments/context/RESULTS.md` |

## New canonical result data

| Dataset | Rows | Purpose |
|---|---:|---|
| `docs/experiments/multisurrogate_dqnguard/results/canonical_final_osr_120_v1.csv` | 120 | Canonical directional evaluation table: 20 target-surrogate directions × 6 reps; DQNGuard, DQN-IDS-style, VarMax U-F1/KR/OSR-F1 |
| `docs/experiments/multisurrogate_dqnguard/results/all_seed_l2o_cell_summary_v1.csv` | 60 | 20 directed cells × 3 methods, each aggregated over six reps with mean and SD; primary heatmap source |
| `docs/experiments/multisurrogate_dqnguard/results/final_method_comparison_v1.csv` | 10 | Overall method/selector/oracle comparison used for progression and summary tables |
| `docs/experiments/multisurrogate_dqnguard/results/surrogate_all_bc_gate_crossfit_v1.csv` | 30 | Exact held-out cross-fitted gate decisions and outcomes |
| `docs/experiments/multisurrogate_dqnguard/results/surrogate_all_bc_gate_summary_v1.json` | 1 summary | Frozen gate protocol, thresholds, uncertainty, paired gains, oracle-gap closure, tail suppression |
| `docs/experiments/multisurrogate_dqnguard/results/bc_gate_explanation_v1.csv` | 30 | Rule-B top1-top2 margin vs actual C-minus-B outcome; source for gate-explanation scatter |
| `docs/experiments/multisurrogate_dqnguard/results/selector_group_outcomes_v1.csv` | 180 | 30 groups × 6 selector/baseline rows; choices, selected U-F1/KR/OSR, rank, regret, oracle identity |
| `docs/experiments/multisurrogate_dqnguard/SURROGATE_ALL_BC_GATE_V1.md` | — | Human-readable frozen gate method/result |
| `docs/experiments/multisurrogate_dqnguard/JOURNAL_EXTENSION_PLAN.md` | — | Journal narrative and initial figure/table plan |
| `docs/experiments/multisurrogate_dqnguard/TASK.md` | — | Scientific task state and stop-rule decision |

## Provenance anchors

- PADataset scientific execution checkpoint: `befe383fd67c8bca8d8ce370344b33c7e13cd52f`.
- Final non-p0t0 selector-geometry Actions lineage head: `7cfe0ab61cc16785f4d267273b48a63361c595dd`.
- Frozen B/C gate branch lineage begins after the verified execution checkpoint; use Git history of `mth602-final-multisurrogate-dqnguard-v1` for exact derived-data commits.
- Historical MILCOM surviving experiment lineage uses pooled length 16,384. The accepted manuscript's 8,192 wording remains a known manuscript-provenance conflict and must not silently relabel measured results.

## PA naming

Internal IDs and paper-facing names:

| Internal | Paper-facing |
|---|---|
| PA1 | Scan |
| PA2 | Burst |
| PA3 | Sustain |
| PA4 | Hop |
| PA8 | Replay |

Plot generators should accept internal IDs as source data and convert labels only at presentation time.

## Replications

The robustness dataset contains exactly six replication settings per directed cell:

- `p0t0`
- `p1t0`
- `p2t0`
- `p3t0`
- `p4t0`
- `p0t1`

No replication may be silently omitted from the journal all-seed matrices.

## Current data boundary

No new data collection, model training, generated unknown, or synthetic-surrogate experiment is required for the present paper package.

Figure/table generation is a deterministic reduction/rendering step over the tracked data above.
