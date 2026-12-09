# Table Specifications

## Table I — Operating comparison over 120 directional cases

- **Purpose:** Answer RQ2 with a compact joint view of unknown detection and known-evidence retention.
- **Rows:** DQNGuard; RF-adapted DQN-IDS confidence head; VarMax Surrogate-all.
- **Columns:** Unknown F1 mean $\pm$ sample SD; Known rejection mean $\pm$ sample SD; OSR macro-F1 mean $\pm$ sample SD; evaluation unit `120 directional cases` may appear in caption rather than as a column.
- **Exact values:** DQNGuard `0.6975 ± 0.3056`, `0.0557 ± 0.0090`, `0.8037 ± 0.1375`; RF-adapted DQN-IDS `0.3106 ± 0.3477`, `0.1782 ± 0.3042`, `0.5579 ± 0.1449`; VarMax Surrogate-all `0.7184 ± 0.2099`, `0.1459 ± 0.0289`, `0.7599 ± 0.0867`.
- **Sources:** `final_method_comparison_v1.csv` and `canonical_final_osr_120_v1.csv`.
- **Output:** `papers/dqnguard_journal_extension/tables/t01_operating_comparison.tex`.
- **Interpretation:** VarMax Surrogate-all's small Unknown-F1 advantage over unselected DQNGuard occurs with higher Known rejection and lower OSR macro-F1; no method should be called budget-matched.

## Table II — Target-blind selector comparison over 30 matched groups

- **Purpose:** Answer RQ3 and summarize RQ4 with comparable target--replication units.
- **Rows:** Uniform random surrogate expectation; surrogate-recall selector; confidence-space geometry; feature-space geometry; geometry-adaptive surrogate selection; geometry selector upper bound; ideal surrogate upper bound.
- **Core columns:** Unknown F1; Known rejection; OSR macro-F1; top-1 count; top-2 count; mean regret. Include 95% confidence intervals in compact form for the adaptive row and paired-gain text in Results if table width becomes excessive.
- **Sources:** `final_method_comparison_v1.csv`, `selector_group_outcomes_v1.csv`, and `surrogate_all_bc_gate_summary_v1.json`.
- **Output:** `papers/dqnguard_journal_extension/tables/t02_selector_comparison.tex`.
- **Comparison rule:** The fixed-surrogate DQNGuard reference is the mean of the four eligible fixed configurations within each target--replication group. Geometry-adaptive DQNGuard contributes the single chosen configuration. Overall comparisons use 30 matched groups; do not compare an adaptively chosen configuration with itself under a different label.
- **Locked adaptive values:** Unknown F1 `0.9104 ± 0.1093`, 95% CI `[0.8696, 0.9512]`; Known rejection `0.0562 ± 0.0060`, 95% CI `[0.0539, 0.0584]`; OSR macro-F1 `0.9039 ± 0.0718`, 95% CI `[0.8771, 0.9307]`; mean regret `0.0314`; median regret `0`; worst regret `0.2947`; top-1 `18/30`; top-2 `24/30`.
- **Interpretation:** The adaptive selector recovers most of the available selection opportunity without raising Known rejection materially.

## Formatting rules

- Use `booktabs`-style visual restraint without vertical rules; if `booktabs` is added, update `main.tex` explicitly.
- Bold only values whose emphasis helps the stated comparison; do not bold a metric mechanically when its operating cost differs.
- Use `--` for inapplicable entries.
- Table captions appear above the table and must define the aggregation unit.
- Generate fragments from canonical data with assertions against all locked headline values; do not hand-copy values into the final `.tex` fragments.
