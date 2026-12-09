# DQNGuard TDSC Step 2 — Authoritative Manuscript Skeleton

Status: **LOCKED — USER RATIFIED 2026-12-07**

Purpose: Fix the article’s section order, argument flow, evidence placement, visual introductions, and approximate page allocation before section prose is drafted and locked.

This skeleton is not final prose. It is the contract each drafted section must satisfy. The December 8 advisor decisions add an unnumbered acknowledgment after the Conclusion and before the references. Keep the first-draft Introduction as written; see [Second-draft additions](30_SECOND_DRAFT_ADDITIONS.md) for the later wording pass.

## 1. Global narrative sequence

The reader should experience the argument in this order:

1. RF preliminary-action decisions influence time-sensitive downstream cyber/EMS reasoning.
2. Closed-set confidence does not provide a dependable response to unseen RF behavior.
3. Conference DQNGuard introduced budgeted open-set routing using a fixed surrogate.
4. The fixed surrogate creates a deployment/configuration risk because transfer varies by target–surrogate direction.
5. The current unknown cannot be observed while choosing its surrogate.
6. Confidence-space and feature-space geometry expose complementary known-data structure.
7. Geometry-adaptive surrogate selection uses those views without current-target leakage.
8. The complete replicated study tests dependence, operating robustness, selector benefit, and residual failures.
9. The adaptive mechanism improves Unknown F1 while maintaining low Known rejection, but residual regret identifies remaining deployment limits.

## 2. Planned article order and page budget

| Section | Draft target | Primary job |
|---|---:|---|
| Abstract + index terms | 0.35 page | State problem, mechanism, protocol, result, and significance |
| I. Introduction | 1.20 pages | Establish stakes, gap, response, contributions, and RQs |
| II. Related Work | 1.00 page | Position the article against the closest method families |
| III. Background and Problem Formulation | 1.25 pages | Define DQNGuard, lifecycle, information boundary, and selection problem |
| IV. Geometry-Adaptive Surrogate Selection | 1.75 pages | Present both geometries, selectors, and leakage-safe switch |
| V. Experimental Design | 1.35 pages | Make the complete study auditable |
| VI. Results | 2.65 pages | Answer RQ1–RQ4 using retained evidence |
| VII. Discussion and Limitations | 1.05 pages | Interpret mechanism, operating cost, assumptions, and residual risk |
| VIII. Conclusion | 0.30 page | Close on supported dependable-RF significance |
| References and layout reserve | 1.10 pages | Preserve the 12-page total |

Working sum: approximately 12 pages including references. During initial drafting, remain below 12.25 pages when feasible and never exceed 12.5 pages.

## 3. Abstract

Draft last.

Required five-part arc:
1. operational problem: unseen RF preliminary actions can corrupt closed-set decisions;
2. unresolved limitation: fixed-surrogate DQNGuard is direction-dependent;
3. mechanism: complementary confidence-space and feature-space geometry with target-blind adaptive selection;
4. protocol: five named behaviors, 20 ordered directions, six robustness replications, 120 fixed-surrogate cases;
5. result and meaning: geometry-adaptive Unknown F1 0.9104 with Known rejection 0.0562, together with residual-risk characterization.

Do not overload the abstract with every baseline number, internal selector names, or implementation details.

## 4. I. Introduction

### Paragraph 1 — Operational need

Establish RF preliminary-action sensing as a dependable-input problem for time-sensitive cyber/EMS reasoning and QR-CWoS. Keep DQNGuard scoped as an evidence-producing edge layer.

### Paragraph 2 — Open-world failure mode

Explain why forcing unseen behavior into a known class can contaminate downstream reasoning. Introduce open-set rejection as a routing function, not merely a classification metric.

### Paragraph 3 — Conference precursor

State what MILCOM DQNGuard established: budgeted open-set routing over multi-domain RF representations using a fixed surrogate. Cite and disclose the precursor positively and concisely.

### Paragraph 4 — Unresolved surrogate dependence

Expose the extension problem: surrogate transfer varies strongly by ordered target–surrogate relationship, yet the future unknown target is unavailable during configuration.

### Paragraph 5 — Present response

Preview confidence-space and feature-space geometry as complementary known-data views. Introduce geometry-adaptive surrogate selection and its pre-deployment role.

### Paragraph 6 — Contribution list

Present the four locked contributions separately: dependence characterization, complementary geometry, target-blind selection, and reliability-oriented evaluation.

### Paragraph 7 — RQs and organization

State RQ1–RQ4 compactly. Make RQ3 the center of gravity without diminishing the evidence needed by RQ1, RQ2, and RQ4.

Figure 1 should be mentioned early enough for final LaTeX assembly to place the wide figure as a top-of-page float. Preferred placement is the **top of page 2**. If the Introduction's necessary length makes that placement untenable without distorting or overcompressing the prose, the accepted fallback is the **top of page 3**. The figure must remain at the top of its page rather than being forced into a crowded mid-page position. Its formal explanatory introduction may be completed in Section III after lifecycle terminology is defined.

## 5. II. Related Work

Use a deficiency/positioning map rather than an inventory.

### II-A. Open-set recognition and calibrated rejection

Cover open-space risk, deep OSR, confidence/energy calibration, and the principle that unknown detection must be interpreted with known-class preservation.

### II-B. Confidence-based RF and security decision heads

Position VarMax, VarMax Surrogate-all, and the RF-adapted DQN-IDS confidence head. Explain inheritance and difference without strawmen.

### II-C. Feature-space and clustering-based alternatives

Discuss distance, centroid, and clustering approaches as representation-dependent alternatives. Distinguish live clustering-based rejection from pre-deployment feature-geometry surrogate selection.

### II-D. Gap statement

End with the unresolved problem: prior families do not answer how to choose a surrogate for DQNGuard without observing the current unknown target while accounting for direction-dependent transfer.

Do not include the NUWC anecdote.

## 6. III. Background and Surrogate-Selection Problem

### III-A. RF preliminary actions and representations

Define Scan, Burst, Sustain, Hop, and Replay. Introduce Wi-Fi, Bluetooth, Zigbee, digital/OTA pathways, sampling rates, window duration, and the multi-domain representation only to the depth needed by the new contribution.

First-use expansions are mandatory: Fast Fourier Transform (FFT), Discrete Cosine Transform (DCT), and all other abbreviations.

### III-B. DQNGuard decision path

Describe the inherited DQNGuard stages and the 5% known-only calibration budget. Define Unknown F1, Known rejection, and OSR macro-F1 at the first appropriate point.

### III-C. Lifecycle and target-blind boundary

Define:
known-only backbone preparation → candidate-surrogate evidence → geometry-adaptive surrogate selection → DQNGuard configuration → live RF inference → evaluation-only target outcomes.

State positively which information the selector uses and when target outcomes become available.

### III-D. Formal selection problem

Define one target, four eligible candidate surrogates, one selected configuration, and the objective of achieving strong unknown detection without sacrificing known traffic.

### Figure 1 introduction

The paragraph immediately before Figure 1 must state:

> After model training, surrogate selection is performed once as a pre-deployment configuration step. The selected surrogate determines the DQNGuard configuration used during live operation; incoming RF windows then follow the fixed calibrated inference path without rerunning surrogate selection online.

Then introduce locked Figure 1 as the visual separation of pre-deployment configuration, live inference, and downstream cyber/EMS use.

Caption job: summarize visible phases and the target-blind boundary; do not introduce new method details.

## 7. IV. Target-Blind Geometry-Adaptive Surrogate Selection

### IV-A. Candidate evidence

Define the quantities available for each candidate surrogate and why all four candidates can be evaluated pre-deployment without current-target data.

### IV-B. Confidence-space geometry

Define the confidence-geometry shift score, its intended interpretation, and the primary confidence-based nomination. Avoid reader-facing Rule B terminology.

### IV-C. Feature-space geometry

Define the feature-geometry separation margin and its complementary nomination. Explain why it is a different evidence view rather than a duplicate score.

### IV-D. Complementarity and nomination confidence

Define the confidence-view top-one versus top-two nomination margin. Explain how the margin estimates when the primary view is decisive or uncertain.

### IV-E. Geometry-adaptive surrogate selection

State the switch direction correctly: use feature geometry under the frozen confidence-margin regime established by the method; otherwise use the confidence nomination. Preserve exact implementation semantics from the frozen method record when drafting equations.

### IV-F. Leakage-safe cross-target fitting

Explain outer leave-one-target-out fitting, the target firewall, and the distinction between cross-fitted evaluation decisions and the deployment-form full-data refit.

End the section with a short algorithmic summary. Add pseudocode only if it replaces more prose than it costs in space.

## 8. V. Experimental Design

### V-A. Dataset and evaluated behaviors

State PADataset scope and the five paper-facing behavior names. Never print PA indices.

### V-B. Directional study

Define the 20 ordered target–surrogate directions and empty matrix diagonal. Explain why reversal creates a different direction.

### V-C. Robustness replications

Use the locked wording: five partitions at fixed training seed plus one additional training-seed replication on the reference partition. State that the design is not a full factorial.

### V-D. Methods and comparison units

Define fixed-surrogate DQNGuard, geometry-adaptive DQNGuard, RF-adapted DQN-IDS confidence head, VarMax Surrogate-all, individual geometry selectors, random expectation, geometry selector upper bound, and ideal surrogate upper bound.

State the 30 matched target–replication comparison construction explicitly.

### V-E. Metrics and statistics

Define Unknown F1, Known rejection, OSR macro-F1, regret, and selector failure. State 95% Student-t intervals, paired differences for matched comparisons, no primary null-hypothesis tests, and the generalization boundary.

### V-F. Research-question mapping

End with one compact sentence or table mapping evidence to RQ1–RQ4. Use a table only if it reduces prose and remains legible.

## 9. VI. Results

Use question → evidence → finding → implication → boundary for every subsection.

### VI-A. RQ1: Surrogate dependence

Introduce the replicated target–surrogate matrix before displaying it. Explain the axes, six-replication averaging, and `--` diagonal.

Required conclusion: surrogate identity produces structured, direction-dependent variation large enough to make fixed selection a reliability concern.

Required visual concepts:
- replicated heatmap;
- direct surrogate-dependence visualization if it adds a distinct reader job rather than duplicating the heatmap.

### VI-B. RQ2: Operating robustness

Present the operating comparison table using Unknown F1, Known rejection, and OSR macro-F1 together.

Do not claim VarMax Surrogate-all and DQN-IDS are budget-matched to DQNGuard.

Explain that fixed-surrogate DQNGuard’s all-direction mean is 0.6975, not the stale 0.7055 value.

### VI-C. RQ3: Complementary geometry and adaptive selection

Show why neither geometry dominates in every group. Introduce the complementarity/regime visual and explain its encodings before the reader reaches it.

Then present the selector table and the geometry-adaptive result:
- Unknown F1 0.9104 ± 0.1093;
- 95% CI [0.8696, 0.9512];
- Known rejection 0.0562 ± 0.0060;
- OSR macro-F1 0.9039 ± 0.0718.

Compare geometry-adaptive DQNGuard with the mean of four fixed-surrogate outcomes within each of the same 30 target–replication groups.

Interpret gains jointly with Known rejection.

### VI-D. RQ4: Residual risk

Localize failure frequency, magnitude, and target/replication position. Report mean and worst regret and distinguish common success from the residual worst miss.

Required visual: residual-risk matrix or equivalent localization view.

End with the bounded result: adaptive selection substantially reduces surrogate risk but does not erase it.

## 10. VII. Discussion and Limitations

### VII-A. Why surrogate dependence matters

Translate the direction matrix into an operational dependability concern.

### VII-B. Why the geometries complement one another

Connect observed regime behavior to the distinct information represented by confidence and feature space. Do not overclaim causal explanation.

### VII-C. Operating cost and lifecycle

Interpret Known rejection as a co-equal operating cost. Reiterate that selection is pre-deployment and does not run per live RF window.

### VII-D. Clustering practitioner question

Explain how feature geometry relates to clustering without claiming that clustering is intrinsically inferior or that it alone solves live OSR.

### VII-E. Limitations

Localize concise limitations:
- five-behavior taxonomy;
- one dataset/capture lineage;
- finite labeled candidate-surrogate availability;
- non-factorial replication design;
- residual selector regret;
- generalization beyond historical targets;
- retrospective upper bounds are not deployable.

### VII-F. Data and code availability

Use one compact paragraph at the end of Discussion. Provide reader-facing repository and dataset locations when finalized. Do not expose internal CSV names, SHAs, run IDs, or checkpoint mechanics in the manuscript.

## 11. VIII. Conclusion

Use one compact paragraph:
1. restate the surrogate-dependence problem;
2. restate the target-blind geometry-adaptive response;
3. couple improved Unknown F1 with low Known rejection;
4. acknowledge residual risk in one clause;
5. end on dependable open-world RF evidence for downstream cyber/EMS reasoning.

Do not end with a future-work list.

## 12. Visual and table appearance order

### Figure 1 page-placement rule

- Preferred: top of page 2.
- Accepted fallback: top of page 3 when required by the Introduction's necessary length.
- Preserve top-of-page placement in either case.
- During final IEEEtran assembly, treat Figure 1 as a top-priority wide float and adjust only non-substantive local spacing before considering prose compression.
- Do not move Figure 1 later merely to simplify LaTeX float handling.

Provisional order, governed by first mention:

1. **Figure 1:** locked operational geometry pipeline.
2. **Figure 2:** replicated target–surrogate matrix.
3. **Table I:** operating comparison.
4. **Figure 3:** geometry complementarity/regime evidence.
5. **Table II:** selector comparison.
6. **Figure 4:** residual-risk localization.

The separate surrogate-dependence visualization is admitted only if Figure 2 cannot communicate both magnitude and structure without overload. If retained, renumber later items by appearance.

## 13. Section-lock workflow

Draft and ratify sections in this order:

1. Introduction;
2. Background and Surrogate-Selection Problem;
3. Geometry-Adaptive Surrogate Selection;
4. Experimental Design;
5. Results;
6. Discussion and Limitations;
7. Related Work;
8. Conclusion;
9. Abstract and index terms.

This order follows dependency rather than final appearance. Related Work is drafted after the core claims are stable so it positions the actual article instead of steering it into a literature inventory.

For each section, lock:
- paragraph jobs;
- exact prose;
- claims and evidence;
- citations;
- terminology;
- visual/table introduction and interpretation;
- approved disclosure and acknowledgment requirements.

## 14. Step 2 completion and next action

Step 2 was fully ratified by the user on 2026-12-07, including:
- section order;
- section jobs;
- RQ placement;
- contribution placement;
- evidence-to-section mapping;
- provisional page allocation;
- visual/table appearance order;
- section drafting/locking order.

Next action: begin Step 3 with the Introduction. Draft the section under this locked skeleton, then present it for exact-prose review and section lock.
