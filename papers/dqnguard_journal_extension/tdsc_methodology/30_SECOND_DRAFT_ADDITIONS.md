# Second-Draft Additions

Updated 2026-12-08 from Adam's discussion with his advisor. This is the living list of changes to consider or make after the first complete draft. Record each new comment from the advisor's first-draft read here with the affected section, evidence needed, proposed action, and disposition. Preserve the first-draft checkpoint as the comparison baseline.

## First-draft decisions and pre-submission follow-through

- **Acknowledgment:** After the Conclusion and before References, include two paragraphs: one explicitly disclosing the MILCOM 2026 DQNGuard precursor and one recognizing both the USMA cooperative agreement and the NSF CyberCorps Scholarship for Service award. The funding paragraph uses the MILCOM wording supplied by Adam, including USMA Cooperative Agreement W911NF-22-2-0160, NSF Grant 2234915, and the disclaimer. Grant 2234915 is UMass Dartmouth's SFS award, not an additional source of funding.
- **CWoS framing and authorship:** Retain the current CWoS framing. Nathaniel D. Bastian, whose concept informs that framing, already appears on the byline. Adam will send him the near-final manuscript for review before submission. This is a submission step, not a blocker for the first draft.
- **Introduction:** Keep the current first-draft wording and argument flow. The acknowledgment handles explicit disclosure now; the Introduction wording review happens after the advisor reads the draft.

## Planned for the second draft

### Backbone performance and Known rejection

Clarify how closed-set backbone quality relates to observed Known rejection at the frozen DQNGuard operating point. Start with existing training logs and evaluation records, not new training.

1. Verify which metric the logged values actually represent (accuracy or F1), the split, and the checkpoint used. Summarize the verified known-validation metric at the selected checkpoint; add held-out known-test performance if available and useful. Do not conflate validation F1 with test accuracy or the 5% calibration budget with measured test rejection.
2. If the scores support a meaningful split, define a transparent near-perfect versus lower-performing grouping from backbone scores alone, before looking at Known rejection. Report group sizes and mean held-out Known rejection at the existing operating point. Pair records by backbone and note any reuse across directional runs; treat the comparison as descriptive, not causal. If scores cluster too tightly or the split is arbitrary, report the range and relationship without forcing a binary split.
3. Prefer one short passage or compact table. Consider training curves only if they answer a question the summary cannot. This is a reporting analysis, not a change to training loss, model selection, calibration, or the target-blind boundary.

### MILCOM-to-TDSC distinction

Ask the advisor whether the first draft's treatment of both works is satisfactory. If clearer wording is needed, use this sequence in the Introduction: **“Our previous work establishes …”** (the fixed-surrogate DQNGuard operating point and observed direction dependence), then **“Our current work extends …”** (the replicated ordered-direction study, complementary geometry views, and target-blind switching). Carry the terminology elsewhere only where it helps readers track the distinction. Retain the explicit acknowledgment and prepare the conference copy for submission disclosure.

## Later experiment candidate: K-means OSR comparison

The advisor endorsed this comparison for the final work. It is out of scope for the first draft and may land after the second. No experiments are started or authorized by this record.

- **Known-calibrated K-means:** Fit centroids using permitted known data and calibrate distance-based rejection thresholds to reject 5% of known calibration data. Keep the current target unknown out of model fitting and calibration. Report observed held-out Known rejection separately from the calibration target.
- **Retrospective K-means upper bound:** Sweep threshold settings using evaluation labels to identify the setting with the best OSR macro-F1, or another objective ratified before running the study. Label this an outcome-informed diagnostic upper bound, never a target-blind or deployable operating point. Report its achieved Known rejection alongside its score.
- Before implementing, settle the feature representation, the clustering and decision rule, the calibration split and threshold grid, and the matched evaluation units and metrics. Keep this runtime baseline conceptually separate from feature geometry used for predeployment surrogate nomination. Preserve existing frozen results.

## Exploratory training-seed sensitivity

See the [exploratory findings](31_EXPLORATORY_TRAINING_SEED_SENSITIVITY.md) for the reference-matched comparisons and the Burst and Hop cases. Both ideal-surrogate change rates were 20%; the single alternate training seed showed larger score shifts, but does not establish greater variance from training seeds than from data partitions. The training seed changes multiple stochastic training operations, so the comparison does not isolate weight initialization. Preserve the first-draft Results. Additional seeds are a later experiment candidate, not a Draft 1 or Draft 2 requirement; the proposed reference-partition design balances the number of seed and partition levels without estimating their interaction.

## Other deferred items

Standalone known-side error decomposition and compute, latency, memory, or energy measurements are not scheduled. The earlier queue is archived; do not reopen these without a concrete need and explicit scope approval.

## Feedback from the first-draft read

No comments logged yet. Add each here with the affected section, evidence needed, intended revision, and status.
