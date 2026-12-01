# DQNGuard journal extension context

This workspace is the paper-production owner for the post-MILCOM DQNGuard robustness and target-blind surrogate-selection extension.

Venue is currently expected to be an IEEE journal in the IoT/RF-security space; final venue/template details are intentionally not frozen here yet.

## Governing methodology

Use the repository's proven paper-composition workflow:

1. scientific ground truth and claim boundaries first;
2. evidence map tying every numerical claim to exact tracked data/provenance;
3. generated figures/tables from reviewed machine-readable inputs;
4. technically complete evidence-driven draft;
5. targeted revision using suitable IEEE/MILCOM/journal exemplars;
6. reviewer-style audit, page-budget review, and final three-view verification.

Primary methodology owner:
- `papers/CONTEXT.md`

Historical manuscript/source model:
- `papers/milcom2026/`

Do **not** overwrite the MILCOM paper. Reuse its technical exposition and composition methodology only where scientific truth is unchanged.

## Scientific scope

The journal extension uses **existing completed data only**. No new training or synthetic-surrogate generation is required for the current contribution.

Core additions beyond MILCOM:

- complete 20-direction Target--Surrogate / leave-two-out robustness matrix;
- six replication settings per direction (120 directional cases);
- DQNGuard, RF-adapted DQN-IDS-style, and VarMax comparison;
- Rules A/B/C surrogate-selection study;
- leakage-safe B/C expert gate;
- tail-risk/catastrophic-failure analysis;
- target-blind oracle-gap accounting.

Synthetic/generated surrogate unknowns remain Future Work.

## Shared deliverables

The same canonical data/figures should feed:

1. MTH602 final presentation;
2. MTH602 final paper/report;
3. journal manuscript.

Do not manually re-enter numerical values in slides or LaTeX when a generated asset/table can be reused.

## Current next action

Generate **Figure 1 only** first:

**DQNGuard six-rep averaged 20-cell Target--Surrogate U-F1 heatmap.**

Input:
- `docs/experiments/multisurrogate_dqnguard/results/all_seed_l2o_cell_summary_v1.csv`

Figure order and output contract:
- `FIGURE_PLAN.md`

Data/provenance:
- `DATA_REGISTRY.md`
- `PAPER_EVIDENCE_MAP.md`
