# Figure Specifications

All figures must be regenerated from repository evidence, exported as vector PDF, remain legible at IEEE two-column scale, and use the paper-facing behavior names **Scan, Burst, Sustain, Hop, Replay**. Internal numeric behavior identifiers must never appear. Every script must record input paths, output paths, and deterministic style settings. Figure numbering follows first mention.

## Figure 1 — Operational DQNGuard Workflow (locked)

- **Purpose:** Establish the separation between predeployment surrogate configuration and live RF inference, and place the configured detector inside the broader CWoS evidence path.
- **Required hierarchy:** Two major zones: predeployment configuration and live RF interface. Within predeployment, show candidate surrogate evidence, confidence-space geometry, feature-space geometry, geometry-adaptive surrogate selection, and selected deployment configuration. Within live inference, show incoming RF observations, the configured DQNGuard decision path, known preliminary-action evidence, and unknown behavior candidates. Downstream cyber/electromagnetic-spectrum reasoning is context, not an experimentally evaluated component.
- **Source:** `papers/dqnguard_journal_extension/figures/hero_dqnguard_geometry_pipeline_v4.tex`. The user will also provide the accepted rendered Figure 1 if needed.
- **Final asset:** `papers/dqnguard_journal_extension/figures/hero_dqnguard_geometry_pipeline_v4.pdf`.
- **Labels/terminology:** Use exactly `confidence-space geometry`, `feature-space geometry`, `geometry-adaptive surrogate selection`, `selected deployment configuration`, `configured RF decision path`, `Known preliminary-action evidence`, and `Unknown behavior candidate`. The closed red banner is accepted and locked.
- **Caption:** “Operationally situated DQNGuard workflow, separating pre-deployment surrogate configuration from live RF inference within the wider CWoS context. Known preliminary-action evidence and unknown behavior candidates feed downstream cyber and electromagnetic-spectrum reasoning.”
- **Placement:** Top of page 2 is preferred; top of page 3 is acceptable if the Introduction cannot fit naturally before it. It must remain a full-width top-of-page float.
- **Introducing paragraph:** Introduction paragraph beginning “This article addresses the problem through complementary confidence-space and feature-space geometry.” The text must cite the figure before the float.
- **Reader conclusion:** Surrogate selection is a one-time, target-blind configuration step; live inference follows a fixed calibrated path and preserves either supported known evidence or explicit uncertainty.
- **Reproduction:** Compile the standalone TikZ source with a LaTeX engine supporting its current packages; crop to the source bounding box; verify embedded/vector fonts and absence of rasterized text. Do not redesign unless the user explicitly reopens the locked figure.

## Figure 2 — Structured Surrogate Dependence

- **Purpose:** Answer RQ1 by making both direction-specific performance and the size of the selection opportunity immediately visible.
- **Panels/hierarchy:** Full-width two-panel composition without `(a)` or `(b)` panel labels. The dominant 5-by-5 DQNGuard mean Unknown-F1 heatmap uses rows for target unknowns and columns for surrogates. The per-target surrogate dot plot shows all four eligible surrogate means as horizontally offset dots, without range lines. Align target order and share the color language across panels.
- **Underlying data:** `docs/experiments/multisurrogate_dqnguard/results/all_seed_l2o_cell_summary_v1.csv`; verify every plotted mean against `canonical_final_osr_120_v1.csv` before export.
- **Labels:** Axes `Target unknown` and `Surrogate`; behavior order Scan, Burst, Sustain, Hop, Replay. Display `--` on the ineligible diagonal, not zero or an empty colored cell. Bold the maximum eligible value in each row. The dot plot y-axis is `Mean Unknown F1`; each target must show all four candidate means, not a confidence interval over a collapsed method.
- **Caption:** “Surrogate dependence in DQNGuard. Left: target--surrogate heatmap of mean Unknown F1 across six robustness replications. Bold entries mark the best surrogate for each target. Right: per-target surrogate dot plot, with one dot for each of the four eligible surrogate means. The vertical spread shows how much performance varies with surrogate choice.”
- **Placement:** Results, immediately after the opening RQ1 paragraph; full-width top float where feasible.
- **Introducing paragraph:** Results subsection paragraph beginning “Fig. 2 reports DQNGuard target--surrogate transfer.”
- **Reader conclusion:** Surrogate identity produces large, target-structured performance differences that survive replication; selection is therefore scientifically and operationally consequential.
- **Reproduction:** Create a new deterministic script `figures/make_fig02_surrogate_dependence.py`. Read canonical CSVs directly, map internal identifiers to paper-facing names only at render time, group by ordered target/surrogate pair, assert six rows per cell, compute arithmetic means, assert 20 eligible cells, and fail if a diagonal cell is populated. Export PDF plus a machine-readable plotting table under `figures/data/`. Existing older heatmap scripts are references only; they are not the final contract.

## Figure 3 — Geometry-Adaptive Selection Regimes

- **Purpose:** Answer RQ3 by showing when confidence-space versus feature-space nomination is beneficial and how the cross-target threshold chooses between them.
- **Panels/hierarchy:** One dominant scatter/regime map over all 30 target--replication groups. Horizontal axis is the confidence-geometry top-1 minus top-2 shift-score margin. Vertical axis is `Unknown F1(feature nomination) - Unknown F1(confidence nomination)`. Shade a vertical band spanning the five outer-fold thresholds; show the full-data refit as a thin dashed descriptive line. Encode target identity by the fixed fill colors, with one equal-size filled circle per case. When the outer-fold decision chose the strictly lower-Unknown-F1 view, draw that circle with a red edge directly against its fill rather than a detached outer ring. Do not add green outlines. Equal-performance points receive no error outline. The outline indicates a switching error between the two views, not regret to the ideal surrogate. Do not overload the plot with per-point text; annotate only the two severe training-seed cases and the largest residual miss if legible.
- **Underlying data:** `bc_gate_explanation_v1.csv`, `surrogate_all_bc_gate_crossfit_v1.csv`, and `surrogate_all_bc_gate_summary_v1.json`.
- **Labels/terminology:** Use `Confidence-geometry margin`, `Feature minus confidence Unknown F1`, `Confidence nomination`, `Feature nomination`, and `Outer-fold threshold range`. Avoid Rule A/B/C, oracle, and retrospective-selector shorthand.
- **Caption:** “Geometry-adaptive surrogate-selection regime map over the 30 held-out target--replication cases. Positive vertical values indicate that the feature-geometry selector achieved higher held-out Unknown F1; negative values favor the confidence-geometry selector. For each outer fold, cases to the left of its threshold select confidence geometry; cases at or to its right select feature geometry. The shaded band spans the five outer-fold thresholds, and the dashed line marks the descriptive full-data refit. Red outlines mark cases in which the adaptive selector chose the lower-Unknown-F1 geometric view. Performance estimates use the outer-fold decisions.”
- **Placement:** Results RQ3, after the paragraph reporting adaptive means, intervals, and paired improvements.
- **Introducing paragraph:** Paragraph beginning “Fig. 3 shows why the confidence margin is useful as a switching signal.”
- **Reader conclusion:** The two geometric views fail in different regimes, and a leakage-safe cross-target margin recovers most of their complementary value.
- **Reproduction:** Adapt or replace `figures/make_f05_geometry_adaptive_regime.py` with a final deterministic `make_fig03_geometry_adaptive_regime.py`. Join the 30 cases by explicit target/replication keys; assert five targets times six replications, 24/30 higher-view decisions, 22/28 correct decisions among disagreements, and the published threshold/refit semantics. Derive error outlines from the actual outer-fold choice and the two observed Unknown F1 values, not from position relative to the dashed refit line. The shaded band uses the five outer thresholds; the full-data threshold must never be used to recompute reported performance.

## Figure 4 — Residual Selection Risk

- **Purpose:** Answer RQ4 by exposing the distribution and location of the selector's remaining regret rather than reporting only a mean.
- **Panels/hierarchy:** Keep the matrix plot square with the 5-by-6 data layout: rows are target behaviors; columns are `Reference`, `Partition 1`, `Partition 2`, `Partition 3`, `Partition 4`, and `Training-seed replication`. Each cell contains only numeric Unknown-F1 regret. Use the same neutral background at zero and a shared regret intensity scale, shading toward blue for confidence-space selections and orange for feature-space selections. Increase saturation or darkness with regret. Color the numerals by geometry, including at zero, while maintaining print contrast. Outline the maximum-regret cell.
- **Underlying data:** `selector_group_outcomes_v1.csv`, `surrogate_all_bc_gate_crossfit_v1.csv`, and `surrogate_all_bc_gate_summary_v1.json`.
- **Labels/terminology:** Use full paper-facing target names. Include a compact legend for both geometry branches and regret intensity. Define regret as selected Unknown-F1 loss relative to the ideal surrogate upper bound. Omit `Conf.` and `Feat.` cell labels.
- **Caption:** “Residual surrogate-selection risk for the geometry-adaptive selector. Each cell reports Unknown-F1 regret to the ideal surrogate upper bound for one target behavior and robustness replication. Blue and orange color branches indicate confidence-space and feature-space selections, respectively, with increasing intensity representing greater regret; numeric text color preserves the selected geometry at zero regret. The outlined cell marks the largest residual miss.”
- **Placement:** Results RQ4, following the paragraph that introduces case-level residual risk.
- **Introducing paragraph:** Paragraph beginning “Fig. 4 resolves the final selector case by case.”
- **Reader conclusion:** Severe feature-geometry failures are suppressed, median regret is zero, and the remaining maximum error is localized to Hop under Partition 1 rather than hidden by aggregate averages.
- **Reproduction:** Adapt `figures/make_f06_residual_risk_matrix.py` into final `make_fig04_residual_risk.py`. Assert 30 unique target/replication cases; fixed column order; mean regret 0.0314, median 0, maximum 0.2947; 18/30 ideal-surrogate selections; and 24/30 top-two selections. Assert the branch and regret of all 30 plotted cells, render their values without category text, and verify that the outlined cell is the maximum regret. Export PDF and the exact 30-row plotting table.

## Cross-figure visual rules

- Prefer white space, direct labels, and a single visual claim per figure.
- Use the same behavior order and color mapping everywhere.
- Do not encode important meaning by color alone.
- Match IEEE typography; keep final printed text no smaller than approximately 7 pt.
- Captions must state what is measured, the aggregation unit, and the principal interpretation without repeating the Results prose.
- Preserve editable source and generated PDF; PNG may be emitted only as a review preview, never as the paper asset.
