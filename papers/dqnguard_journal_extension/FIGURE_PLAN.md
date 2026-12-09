# Frozen figure build order

> **Build status:** F1–F8 and T1–T4 have been generated from tracked data and regenerated successfully on Lambda. This file now records the finalized build contract; it is not the current task queue. Current phase lives in `PAPER_PRODUCTION_CHECKLIST.md`.

Generate figures in this exact order. Each generator must read tracked CSV/JSON inputs and write both publication PDF and review PNG; where useful, also write the exact plotted CSV.

Use the existing MILCOM matrix style as a starting point, not as immutable presentation.

## 1. DQNGuard six-rep averaged 20-cell Target--Surrogate heatmap

**Primary robustness figure.**

Input:
- `docs/experiments/multisurrogate_dqnguard/results/all_seed_l2o_cell_summary_v1.csv`
- filter `method == DQNGuard`

Layout:
- 5×5 matrix;
- rows = target unknown;
- columns = surrogate-open class;
- diagonal blank;
- paper-facing labels Scan/Burst/Sustain/Hop/Replay;
- cell annotation = six-rep mean U-F1;
- retain cell SDs in exported plotted-data CSV;
- fixed U-F1 scale [0,1];
- best surrogate in each target row visually identifiable without relying on color alone.

Outputs:
- `figures/f01_dqnguard_allseed_ts_uf1.pdf`
- `figures/f01_dqnguard_allseed_ts_uf1.png`
- `figures/data/f01_dqnguard_allseed_ts_uf1.csv`

## 2. DQNGuard / DQN-IDS-style / VarMax three-panel heatmap

Input:
- `all_seed_l2o_cell_summary_v1.csv`

Same target/surrogate order and same [0,1] U-F1 color scale for all panels.

Outputs:
- `figures/f02_three_method_allseed_ts_uf1.pdf/png`

## 3. Overall 120-direction method comparison

Input:
- `canonical_final_osr_120_v1.csv`
- summary cross-check: `final_method_comparison_v1.csv`

Show DQNGuard, DQN-IDS-style, VarMax:
- U-F1;
- KR (lower better);
- OSR macro-F1;
- uncertainty/dispersion clearly represented.

## 4. Selector progression

Order:

`Random -> Rule A -> Rule B -> Rule C -> Frozen B/C Gate -> B/C Meta-Oracle -> Full Oracle`

Input:
- `final_method_comparison_v1.csv`

Primary panel: selected U-F1.
Secondary representation/table: KR and OSR macro-F1.
Meta-oracles clearly labeled diagnostic/non-deployable.

## 5. B/C gate explanation

Input:
- `bc_gate_explanation_v1.csv`

Scatter:
- x = Rule-B top1-minus-top2 margin;
- y = held-out U-F1(C) − U-F1(B);
- point color/marker = target;
- vertical reference at final historical refit threshold `39.3706728`;
- horizontal reference at zero.

The descriptive full-data threshold line explains the learned regime. Performance claims remain based on outer cross-fitted thresholds.

Final v2 presentation choice:
- do **not** label individual seed points on the scatter;
- center the "Gate threshold" label above the vertical dashed line and outside the top plotting border;
- explain catastrophic Rule-C misses such as Burst/PA2 p0t1 in the caption/results prose instead of point annotations.

## 6. Per-target B/C/gate performance

Input:
- `selector_group_outcomes_v1.csv`

Compare Rule B, Rule C, frozen gate by target over six reps.
Make Burst/PA2 tail suppression visible without hiding the residual Hop/PA4 miss.
Final v2 presentation choice: place the legend in the upper-left so it does not cover bars.

## 7. Selector regret / rank distribution

Input:
- `selector_group_outcomes_v1.csv`

Compare Rule A, B, C, frozen gate.
Key frozen-gate values:
- median regret 0;
- mean 0.0314;
- worst 0.2947.

Final v2 boxplot presentation:
- orange line = median;
- green triangle = mean;
- hollow black circles = outliers;
- show these three definitions in an upper-left legend.

## 8. Seed responsiveness / surrogate-choice grid

Input:
- `selector_group_outcomes_v1.csv`

Rows/columns should make target and replication explicit.
Show selected surrogate for:
- Rule A;
- Rule B;
- Rule C;
- frozen gate;
- full oracle.

Purpose: separate useful adaptation from noisy selector switching.

## Rendering rules

- Generate from tracked data; never hard-code plotted measurements in the renderer.
- Preserve internal PA IDs in data outputs and map to paper names only for display.
- Use consistent PA ordering: Scan, Burst, Sustain, Hop, Replay.
- Use consistent method/selector terminology across paper, MTH602 report, and presentation.
- Save vector PDF for manuscript and high-resolution PNG for review/slides.
- Put generated source-data extracts under `figures/data/`.
- Every figure gets a caption draft only after the plotted data and visual output are reviewed.
