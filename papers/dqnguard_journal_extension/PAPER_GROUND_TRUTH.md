# DQNGuard journal extension ground truth

Do not add a numerical or methodological journal claim unless it is supported by the tracked evidence in `PAPER_EVIDENCE_MAP.md` and `DATA_REGISTRY.md`.

## Dataset / method facts retained from MILCOM

The journal extension retains the underlying RF preliminary-action problem, five PA classes (Scan, Burst, Sustain, Hop, Replay), DQNGuard decision-layer architecture, known-only budgeted threshold semantics, and historical OTA setup unless a later verified source explicitly changes them.

For historical constants and the 16,384-versus-8,192 manuscript-provenance conflict, consult:
- `papers/milcom2026/PAPER_GROUND_TRUTH.md`
- `experiments/context/RESULTS.md`

Do not silently “fix” historical values while adapting prose.

## New robustness design

- Five PA identities.
- Every target PA is evaluated against each of the other four PAs as surrogate.
- 20 ordered target-surrogate directions.
- Six replications per direction.
- Exactly 120 directional cases.
- Three evaluated decision-head families in the canonical robustness table: DQNGuard, RF-adapted DQN-IDS-style, VarMax.

The target and surrogate are excluded from the three-class known set in each Target--Surrogate cell, consistent with the existing Target--Surrogate Matrix design.

## Overall all-direction results

Across all 120 directional cases:

| Method | U-F1 mean ± SD | KR mean ± SD | OSR macro-F1 mean ± SD |
|---|---:|---:|---:|
| DQNGuard | **0.6975 ± 0.3056** | **0.0557 ± 0.0090** | **0.8037 ± 0.1375** |
| DQN-IDS-style | 0.3106 ± 0.3477 | 0.1782 ± 0.3042 | 0.5579 ± 0.1449 |
| VarMax | 0.7184 ± 0.2099 | 0.1459 ± 0.0289 | 0.7599 ± 0.0867 |

These all-direction means are not equivalent to the MILCOM fixed-Scan-surrogate comparison and must not be presented as if the evidence partitions are identical.

## Seed-averaged DQNGuard Target--Surrogate U-F1

Each value below is the mean of six replications.

| Target / surrogate | Scan | Burst | Sustain | Hop | Replay |
|---|---:|---:|---:|---:|---:|
| Scan | — | 0.2191 | 0.6696 | **0.9019** | 0.2113 |
| Burst | 0.6774 | — | 0.6870 | 0.0920 | **0.9847** |
| Sustain | **0.9528** | 0.8873 | — | 0.8975 | 0.9221 |
| Hop | **0.8666** | 0.2690 | 0.5485 | — | 0.6645 |
| Replay | 0.7744 | **0.9770** | 0.8935 | 0.8543 | — |

Primary interpretation: surrogate choice can alter target U-F1 dramatically; Burst/Hop is especially poor while Burst/Replay is near-perfect.

## Frozen selectors

Across 30 target×rep decision groups:

| Selector | U-F1 | KR | OSR macro-F1 |
|---|---:|---:|---:|
| Uniform random surrogate expectation | 0.6975 | 0.0557 | 0.8037 |
| Rule A | 0.8289 | 0.0580 | 0.8585 |
| Rule B | 0.8534 | 0.0571 | 0.8707 |
| Rule C | 0.8285 | 0.0549 | 0.8532 |
| Frozen B/C margin gate | **0.9104** | **0.0562** | **0.9039** |
| Retrospective B/C meta-oracle | 0.9278 | 0.0562 | 0.9163 |
| Full four-surrogate oracle | 0.9418 | 0.0553 | 0.9321 |

The meta-oracles are diagnostics, not deployable methods.

## Frozen B/C gate

For each target×rep group:

1. Rule B ranks the four surrogate candidates using `confidence_geometry_score`.
2. Rule C ranks them independently using `sur_centroid_margin_median`.
3. Define `B_margin = RuleB_top1 - RuleB_top2`.
4. Use Rule C's nominated surrogate when the margin exceeds the training-fold threshold; otherwise use Rule B's nominated surrogate.

Outer leave-one-target-out cross-fitting holds out all six groups for one target while fitting the scalar threshold on the remaining four targets (24 groups).

Held-out-target thresholds:

- Scan/PA1: 43.119873
- Burst/PA2: 39.370673
- Sustain/PA3: 39.370673
- Hop/PA4: 39.370673
- Replay/PA8: 37.094547

Historical full-data refit threshold: `39.37067277177854`.

Journal performance claims use the cross-fitted decisions. The full-data refit is a deployment-form rule fit after evaluation, not an independent test result.

## Gate result

- expert-choice accuracy: **24/30 (80.0%)**
- disagreement-only expert accuracy: **22/28 (78.6%)**
- selected U-F1: **0.9104 ± 0.1093**, 95% CI **[0.8696, 0.9512]**
- selected KR: **0.0562 ± 0.0060**, 95% CI **[0.0539, 0.0584]**
- selected OSR macro-F1: **0.9039 ± 0.0718**
- top-1 selected surrogate: **18/30**
- top-2 selected surrogate: **24/30**
- mean / median / worst U-F1 regret: **0.0314 / 0 / 0.2947**

Paired U-F1 gain:
- vs Rule B: **+0.0570**
- vs Rule C: **+0.0819**
- vs random surrogate expectation: **+0.2129**

The gate closes **87.1%** of the full four-surrogate oracle gap from the random-surrogate expectation.

## Tail-risk ground truth

Rule C loses to Rule B by at least 0.10 U-F1 in seven groups. The frozen gate demotes Rule C in **7/7** of those groups.

Burst/PA2 is routed to Rule B in **6/6** replications. The gate therefore avoids the complete Rule-C Burst tail, including the `p0t1` case where Rule C is **0.6690 U-F1** worse than Rule B.

Hop/PA4 `p0t1`, where Rule C is **0.5844 U-F1** worse than Rule B, is also demoted.

Residual worst gate miss: Hop/PA4 `p1t0`, regret **0.2947**.

## Journal claim boundary

Supported central claim:

> Surrogate identity is a major source of DQNGuard transfer risk, but complementary target-blind surrogate selectors can be combined with a single cross-fitted confidence-margin gate to substantially recover oracle performance while preserving a low known-rejection operating point and suppressing catastrophic selector failures.

Do not claim:
- the gate removes all surrogate dependence;
- the full four-surrogate oracle is deployable;
- generated/synthetic surrogate unknowns were evaluated;
- performance on additional datasets/protocol taxonomies not present in the evidence;
- direct equality between the historical fixed-surrogate MILCOM comparison and the new 120-direction experiment.
