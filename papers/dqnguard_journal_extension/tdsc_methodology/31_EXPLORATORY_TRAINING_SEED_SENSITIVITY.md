# Exploratory Model-Initialization Variance Findings

## Status

This is an exploratory second-draft analysis. It does not alter the first-draft experimental claims.

The existing robustness design contains five data partitions at backbone training seed 0 and one additional backbone training seed on the reference partition. Consequently, the study provides 20 partition-change comparisons but only five training-seed-change comparisons. The present evidence can identify initialization-sensitive cases, but it cannot yet estimate initialization variance as reliably as partition variance.

## Questions

This analysis examines whether changing the backbone initialization:

1. perturbs the four-surrogate DQNGuard performance landscape more than changing the data partition;
2. changes confidence-geometry, feature-geometry, ideal-surrogate, or geometry-adaptive choices more frequently;
3. affects one geometric view more strongly than the other;
4. causes the geometry-adaptive selector to change its selected expert or surrogate appropriately; and
5. motivates additional training-seed replications.

## Canonical Inputs

- `docs/experiments/multisurrogate_dqnguard/results/canonical_final_osr_120_v1.csv`
- `docs/experiments/multisurrogate_dqnguard/results/selector_group_outcomes_v1.csv`
- `docs/experiments/multisurrogate_dqnguard/results/surrogate_all_bc_gate_crossfit_v1.csv`
- `docs/experiments/multisurrogate_dqnguard/results/bc_gate_explanation_v1.csv`
- `docs/experiments/multisurrogate_dqnguard/results/surrogate_all_bc_gate_summary_v1.json`

## Comparison Design

The reference condition is `p0t0`.

Partition variation compares `p1t0`, `p2t0`, `p3t0`, and `p4t0` with `p0t0` for each of the five target behaviors, producing 20 comparisons.

Initialization variation compares `p0t1` with `p0t0` for each target behavior, producing five comparisons.

The candidate-landscape displacement is the mean absolute change in DQNGuard Unknown F1 across the four eligible surrogate configurations for the same target. Choice-change rates compare each selector’s nominated surrogate with its nomination under `p0t0`.

## Aggregate Findings

| Measure | Partition changes | Training-seed change |
|---|---:|---:|
| Comparisons | 20 | 5 |
| Mean candidate-landscape displacement | 0.1416 | 0.1776 |
| Mean largest candidate shift per target | 0.3026 | 0.3768 |
| Confidence-geometry mean absolute Unknown-F1 change | 0.0926 | 0.1144 |
| Feature-geometry mean absolute Unknown-F1 change | 0.1873 | 0.1990 |
| Ideal-surrogate mean absolute Unknown-F1 change | 0.1077 | 0.1234 |
| Geometry-adaptive mean absolute Unknown-F1 change | 0.1167 | 0.1423 |
| Confidence nomination changed | 4/20 (20%) | 1/5 (20%) |
| Feature nomination changed | 7/20 (35%) | 2/5 (40%) |
| Ideal surrogate changed | 4/20 (20%) | 1/5 (20%) |
| Adaptive selected surrogate changed | 7/20 (35%) | 1/5 (20%) |
| Gate chose higher-performing geometry | 16/20 (80%) | 4/5 (80%) |
| Adaptive choice was ideal surrogate | 12/20 (60%) | 3/5 (60%) |
| Mean adaptive regret | 0.0415 | 0.0209 |
| Maximum adaptive regret | 0.2947 | 0.0587 |

Initialization produced approximately 25% greater mean candidate-landscape displacement than partition changes (`0.1776` versus `0.1416`) and approximately 25% greater mean maximum candidate shift (`0.3768` versus `0.3026`). The confidence, feature, ideal, and adaptive selected-performance changes were also descriptively larger under the training-seed replication.

These differences are not statistically established. After averaging the four partition comparisons within each target, the paired target-level difference in candidate-landscape displacement was `0.0360`, with a 95% confidence interval of approximately `[-0.0518, 0.1237]`. The corresponding difference in maximum candidate shift was `0.0742`, with a 95% confidence interval of approximately `[-0.1054, 0.2538]`. Both intervals include zero, and only one nonreference training seed is available.

The choice-change rates also do not support a claim that initialization changes the ideal surrogate more frequently. The ideal surrogate changed in 20% of both partition and initialization comparisons. Confidence geometry changed its nomination in 20% of both conditions. Feature geometry was more choice-sensitive than confidence geometry under both partition changes and initialization, changing in 35% and 40% of the respective comparisons.

## Training-Seed Cases

### Scan

The confidence nomination remained Sustain, while the feature nomination and ideal surrogate remained Hop. Hop’s Unknown F1 increased from `0.8001` to `0.9594`. The adaptive selector retained feature geometry, selected Hop, and incurred zero regret.

### Burst

The confidence nomination remained Replay and retained Unknown F1 near `0.983`. The feature nomination remained Sustain, but its Unknown F1 fell from `0.9075` to `0.3139`, a decrease of `0.5936`.

Feature geometry therefore lost `0.6690` Unknown F1 relative to confidence geometry in the training-seed replication. The adaptive selector retained confidence geometry, selected Replay, and incurred zero regret.

This is the strongest evidence that geometry adaptation protects against an initialization-sensitive feature-geometry failure even when the feature nomination itself does not change.

### Sustain

The confidence nomination remained Replay. The feature nomination changed from Scan to Hop, while the ideal surrogate changed from Burst to Scan. Feature geometry outperformed confidence geometry by approximately `0.0436`, but the adaptive gate retained confidence geometry.

The selected Replay configuration incurred regret of `0.0458`. This is the only training-seed case in which the adaptive gate selected the lower-performing geometric view.

### Hop

The confidence nomination changed from Replay to Scan, while the feature nomination changed from Scan to Sustain. The ideal surrogate remained Scan.

The cross-fitted gate switched from feature geometry under the reference condition to confidence geometry under the training-seed replication. Consequently, the adaptive selector continued to select Scan even though the geometric view supplying that nomination changed. Scan achieved Unknown F1 `0.9755` with zero regret, while the feature nomination achieved `0.3911`.

Feature geometry therefore lost `0.5844` Unknown F1 relative to confidence geometry. The adaptive gate fully absorbed this initialization-induced reversal and preserved the ideal surrogate.

This is the clearest case supporting the robustness value of geometry-adaptive switching.

### Replay

The confidence nomination remained Sustain, the feature nomination remained Hop, and the ideal surrogate remained Burst. The gate switched from feature geometry to confidence geometry and correctly chose the better of the two geometric nominations. However, neither nomination was ideal. The selected Sustain configuration incurred regret of `0.0587`.

## Interpretation

The training-seed replication reveals larger average numerical shifts than the partition comparisons, particularly in the feature-geometry outcomes. Feature geometry is also more variable than confidence geometry under both sources of variation, indicating that its sensitivity is not unique to model initialization.

The strongest result is not that initialization changes the ideal surrogate more frequently. It does not in the current evidence. The stronger result is that initialization can dramatically change which geometric view is reliable:

- Burst produces a `0.6690` feature-geometry loss;
- Hop produces a `0.5844` feature-geometry loss;
- the adaptive selector chooses confidence geometry in both cases; and
- both selections achieve zero regret.

Across all five training-seed cases, the adaptive gate selects the higher-performing geometric view in 4/5 cases, exactly matching its 80% success rate across the 20 partition-change comparisons. It captures both severe initialization-induced feature-geometry failures, but it does not eliminate all initialization-related error: Sustain retains `0.0458` regret, and Replay retains `0.0587` regret because neither geometric nomination selects the ideal surrogate.

The current evidence therefore supports the following bounded conclusion:

> The additional training-seed replication exposes two severe changes in the relative reliability of confidence-space and feature-space geometry. Geometry-adaptive selection responds correctly in both cases and preserves the ideal surrogate, demonstrating robustness to consequential initialization-sensitive geometry changes.

It does not yet support the broader conclusion that model initialization is generally more variable than data partitioning.

## Recommended Second-Draft Experiment

Add three backbone training seeds on the reference partition, producing five total initialization seeds (`t0` through `t4`) and balancing the existing five partition realizations.

For every additional seed, rerun all 20 ordered target--surrogate directions and regenerate:

1. the four-surrogate Unknown-F1 landscape for every target;
2. confidence-geometry and feature-geometry nominations;
3. ideal-surrogate identity;
4. cross-fitted geometry choice;
5. adaptive selected surrogate, rank, and regret; and
6. Known rejection and OSR macro-F1.

The balanced design would support direct comparison of:

- candidate-landscape variance attributable to partition and initialization;
- confidence- and feature-nomination stability;
- ideal-surrogate turnover;
- geometry-switching accuracy;
- severe-loss coverage;
- selected-surrogate rank and regret; and
- whether feature geometry is disproportionately sensitive to initialization.

## Figure Recommendation

Do not add a standalone initialization-variance figure to the first draft. One nonreference training seed is insufficient for a general variance-source claim.

If the three additional seeds confirm the current signal, create a compact two-panel robustness figure:

- **Panel 1:** Per-target candidate-landscape displacement under partition changes versus initialization changes.
- **Panel 2:** Confidence-geometry, feature-geometry, and geometry-adaptive regret distributions under the two variation sources.

The visual conclusion should be whether geometry-adaptive selection reduces sensitivity to the source of robustness variation, not merely whether one source produces larger raw changes.

## First-Draft Manuscript Guidance

Retain the existing Burst and Hop training-seed examples because their exact claims are supported.

The paragraph may be strengthened to read:

> The additional training-seed replication exposes two severe changes in the relative reliability of the geometric views. For Burst, feature geometry loses 0.6690 Unknown F1 to the confidence-geometry nomination, and the adaptive selector retains confidence geometry with zero regret. For Hop, the confidence and feature nominations change to Scan and Sustain, respectively, while Scan remains the ideal surrogate. The adaptive selector switches from feature geometry in the reference condition to confidence geometry in the training-seed replication, preserves the ideal Scan surrogate, and avoids a 0.5844 Unknown-F1 loss.

Do not claim in the first draft that initialization produces more variation than data partitioning.