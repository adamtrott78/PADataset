# Journal Extension Plan — Multi-Seed Surrogate Robustness and B/C Gate

## Scope decision

Professor guidance on 2026-12-01: the completed robustness study plus the frozen leakage-safe B/C gate are sufficient scientific scope for the journal extension. Synthetic/generated surrogate construction is **not required** for the journal article and is moved to Future Work.

The journal extension therefore centers on:

1. the original MILCOM DQNGuard result as the historical baseline;
2. the complete leave-two-out target/surrogate robustness matrix;
3. six-replication robustness rather than a single seed;
4. comparison against DQN-IDS-style and VarMax;
5. target-blind surrogate selection with Rules A/B/C;
6. the frozen leakage-safe B/C expert gate;
7. catastrophic-tail suppression, especially PA2;
8. implications for surrogate dependence and open-world RF generalization.

The first sections of the MILCOM paper are expected to require only limited revision. The main expansion is the experimental methodology, robustness analysis, selector/gate method, results, discussion, limitations, and reproducibility material.

## Frozen B/C gate

Each target×replication decision has four eligible surrogate candidates.

- Rule B score: `confidence_geometry_score`.
- Rule C score: `sur_centroid_margin_median`.

Rule B nominates the candidate with highest Rule-B score. Rule C independently nominates the candidate with highest Rule-C score.

Define:

`B_margin = RuleB_top1 - RuleB_top2`

The gate does **not** directly rank all four surrogates. It decides which expert to trust:

- if `B_margin >= threshold`: **TRUST RULE C**;
- otherwise: **TRUST RULE B**.

The Rule-B margin is therefore a **regime indicator**, not a statement that a large Rule-B margin means Rule B itself should be trusted. Empirically, on training targets, large separation in Rule-B scores identifies regimes where Rule C is the better expert.

Outer leave-one-target-out evaluation is used. For each held-out target, all six replications of that target are excluded from threshold fitting. The threshold is fitted using only the other four targets (24 groups) and then applied unchanged to the six held-out groups.

Fold thresholds:

- hold PA1: 43.119873
- hold PA2: 39.370673
- hold PA3: 39.370673
- hold PA4: 39.370673
- hold PA8: 37.094547

Final historical refit threshold:

`39.37067277177854`

The final refit reproduces the same 30 historical decisions as the fold-specific cross-fitted thresholds. Journal performance claims must use the **cross-fitted** predictions, not treat the full-data refit as an independent test.

### Leakage boundary

At inference, the gate uses only surrogate-side / allowed-side geometry:

- Rule-B candidate scores and ranks;
- Rule-B top1/top2 margin;
- Rule-C candidate scores and nomination.

It does not use the held-out target's samples, labels, U-F1, KR, OSR macro-F1, or target-aware test diagnostics.

Target outcomes are used only:
1. on outer-training targets to determine which expert was better while fitting the scalar threshold;
2. after the held-out gate decision is frozen, to evaluate the held-out prediction.

## Frozen gate result

- selected U-F1: **0.9104 ± 0.1093**
- U-F1 95% CI: **[0.8696, 0.9512]**
- selected KR: **0.0562 ± 0.0060**
- KR 95% CI: **[0.0539, 0.0584]**
- OSR macro-F1: **0.9039 ± 0.0718**
- expert-choice accuracy: **24/30**
- disagreement-only expert accuracy: **22/28**
- top-1 surrogate: **18/30**
- top-2 surrogate: **24/30**
- mean / median / worst U-F1 regret: **0.0314 / 0 / 0.2947**

Paired U-F1 improvement:

- vs Rule B: **+0.0570**
- vs Rule C: **+0.0819**
- vs random/all-surrogate: **+0.2129**

Full four-surrogate oracle-gap closure from random: **87.1%**.

### Catastrophic-tail result

Rule C loses to Rule B by at least 0.10 U-F1 in seven groups. The gate demotes Rule C in **7/7**.

PA2 is routed to Rule B on **6/6** replications. This removes the entire Rule-C PA2 catastrophic tail, including p0t1 where C loses 0.6690 U-F1 to B.

This tail suppression is a primary journal result, not only the increase in mean U-F1.

## Relationship to MILCOM

Historical MILCOM fixed-surrogate reference:

- Unknown F1: 0.865 average
- OSR macro-F1: 0.881 average
- realized known rejection: 0.050 average
- Unknown AUROC: 0.891 average

The journal should present these as the **initial fixed-surrogate result**, then explicitly expand the question:

> How robust is DQNGuard to the choice of surrogate unknown, random replication, and target identity, and can target-blind evidence select a safer surrogate without access to the true target?

The new work should not be framed as merely rerunning MILCOM with more seeds. It adds:
- the complete 20-direction leave-two-out transfer problem;
- six-replication robustness;
- full baselines across DQNGuard, DQN-IDS-style, and VarMax;
- surrogate-selection analysis;
- a deployable target-blind B/C gate;
- tail-risk analysis and oracle-gap accounting.

## Figure package

### F1 — Seed-averaged DQNGuard leave-two-out U-F1 matrix

5×5 target×surrogate heatmap, diagonal blank, representing the 20 directed cells. Each cell is the mean over all six replication settings.

Mean U-F1 matrix:

| Target \ Surrogate | PA1 | PA2 | PA3 | PA4 | PA8 |
|---|---:|---:|---:|---:|---:|
| PA1 | — | 0.219 | 0.670 | 0.902 | 0.211 |
| PA2 | 0.677 | — | 0.687 | 0.092 | 0.985 |
| PA3 | 0.953 | 0.887 | — | 0.898 | 0.922 |
| PA4 | 0.867 | 0.269 | 0.548 | — | 0.664 |
| PA8 | 0.774 | 0.977 | 0.894 | 0.854 | — |

Companion cell SDs should be retained in the source table and either:
- shown as mean±SD annotations when legible; or
- presented as a companion SD heatmap / supplementary table.

This is the primary new robustness matrix figure.

### F2 — Three-method all-seed leave-two-out comparison

Aligned DQNGuard / DQN-IDS-style / VarMax 5×5 U-F1 heatmaps using the same target/surrogate ordering and scale.

Purpose: show that method ranking changes by direction and that DQNGuard's strongest advantage is not uniform across surrogate choice.

### F3 — Overall method robustness

Mean ± uncertainty across all 120 directional cases for:
- DQNGuard;
- DQN-IDS-style;
- VarMax.

Show U-F1, known rejection, and OSR macro-F1 with a visually separate treatment for KR because lower is better.

### F4 — Selector progression

Compare:
- random/all-surrogate expectation;
- Rule A;
- Rule B;
- Rule C;
- frozen B/C gate;
- retrospective B/C meta-oracle;
- full four-surrogate oracle.

Primary metric: selected U-F1. Secondary panel/table: KR and OSR macro-F1.

### F5 — Why the B/C gate works

Scatter:
- x-axis: Rule-B top1-minus-top2 margin;
- y-axis: actual held-out `U-F1(C) - U-F1(B)`;
- points colored by target;
- vertical line at the final historical refit threshold 39.370673.

This is a descriptive/explanatory figure only. Cross-fitted performance remains the quantitative evidence.

The plot should make the regime switch visible and highlight PA2 catastrophic Rule-C failures.

### F6 — Per-target B/C/gate performance

For each target, compare Rule B, Rule C, and the cross-fitted gate across six replications.

This should make PA2 tail suppression visually unmistakable while also showing the remaining PA4 miss.

### F7 — Regret / rank distribution

Show selector U-F1 regret for Rule A, Rule B, Rule C, and the B/C gate.

Key gate values:
- median regret 0;
- mean regret 0.0314;
- worst regret 0.2947.

### F8 — Seed responsiveness / surrogate choice

Target × replication choice grid showing which surrogate is selected by:
- Rule A;
- Rule B;
- Rule C;
- frozen gate;
- oracle.

Purpose: separate useful adaptation from noisy selector switching.

## Core tables

### T1 — All-120 method summary
DQNGuard vs DQN-IDS-style vs VarMax:
- U-F1 mean±SD;
- KR mean±SD;
- OSR macro-F1 mean±SD;
- optional within-direction seed SD.

### T2 — Selector summary
Random, A, B, C, frozen gate, B/C meta-oracle, full oracle:
- selected U-F1;
- KR;
- OSR macro-F1;
- top-1/top-2;
- mean/median/worst regret.

### T3 — Frozen gate per target
Five target rows with:
- U-F1;
- KR;
- OSR macro-F1;
- mean/worst regret;
- B/C routing counts.

### T4 — MILCOM reference vs journal extension
Separate historical-reference and expanded-experiment columns. Avoid implying identical evidence partitions where they differ.

## Reuse plan

The same canonical figures/tables should be generated once from machine-readable sources and reused in:

1. MTH602 final presentation;
2. MTH602 final paper/report;
3. IEEE journal manuscript.

Presentation assets may simplify labels or crop panels, but numerical sources and figure-generation scripts should remain identical.

## Journal narrative

The central story is:

1. MILCOM established that DQNGuard can achieve strong open-world rejection with a fixed surrogate under a strict known-rejection budget.
2. The expanded leave-two-out experiment reveals that **surrogate choice is a major source of transfer risk**.
3. Additional seeds show this is a structural target/surrogate effect, not merely a lucky single-seed artifact.
4. No single frozen selector Rule A/B/C is robust enough by itself.
5. Rules B and C fail in complementary regimes.
6. A one-scalar, target-blind confidence-margin gate can identify those regimes without access to the true target.
7. Cross-fitted performance reaches U-F1 0.9104 at KR 0.0562 while eliminating all large Rule-C failures.
8. This converts surrogate choice from an uncontrolled experimental nuisance into an explicit, measurable, deployable calibration decision.

## Future Work

Synthetic/generated surrogate unknowns, learned pseudo-unknown generation, autoencoder-based surrogate synthesis, multiple simultaneous unknown classes, and broader protocol/dataset validation remain valuable future directions, but they are not required to support the present journal contribution.
