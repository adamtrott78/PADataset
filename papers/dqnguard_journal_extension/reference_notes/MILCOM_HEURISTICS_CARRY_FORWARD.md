# MILCOM heuristics to carry forward

These are reusable lessons recovered from the prior DQNGuard composition workflow. They are starting hypotheses for the journal, not immutable rules.

## Problem framing

- Start from an operational RF failure mode rather than generic ML progress.
- State what DQNGuard observes, emits, and supports downstream.
- Make the narrow sensing/triage component important by locating it precisely inside the larger RF/EMS system.
- Treat target/surrogate dependence as a deployment risk and scientific result, not an embarrassment.
- Distinguish optimistic calibration assumptions from deployable assumptions.

## Method exposition

- Let one readable pipeline/evidence-flow figure organize the method.
- Follow the pipeline in reader order.
- Compress the multi-domain backbone to the evidence it produces unless detailed architecture is needed for reproducibility.
- Present the known-rejection budget as an operating constraint, not an arbitrary hyperparameter.
- Define the DQN-style comparison as a decision head over confidence evidence, not as the center of the contribution.

## Experimental design

- Explain the evaluation condition before asking the reader to interpret scores.
- Compare methods at the same operating condition.
- Preserve exact target/surrogate/seed evidence boundaries and no-target-leakage rules.
- Use real OTA/RF conditions to explain why open-set routing matters.

## Results

- Explain why a result happens and what tradeoff it represents, not merely which number wins.
- Explicitly rule out the trivial solution of improving unknown detection by rejecting excessive known samples.
- Use matrices as failure analyses, not decorative heatmaps.
- Pair aggregate performance with per-condition failure evidence.
- Mechanistic explanation belongs beside the numerical result that motivates it.

## Figures and tables

- A figure should reduce ambiguity or carry an argument; do not add decorative architecture.
- Bold/visual emphasis should identify the comparison the prose actually discusses.
- Tables are useful for compact operating-point comparisons; figures are better for heterogeneity, regimes, and failure structure.
- Captions must state scope and claim boundaries.

## Discussion and claims

- State what the method does not decide.
- Separate evaluated capability from downstream system context.
- Limitations strengthen credibility when tied to the actual evidence boundary.
- Conclusion introduces no new claims.

## Strong inherited exemplars

- Searchlight: practical RF failure framing, pipeline exposition, operating behavior.
- Stitching the Spectrum: strongest visual/methodology model, OTA realism.
- SpecForce: system-component and claim-boundary framing.
- HyperAdv: constrained tradeoff/results narrative.
- Stealth Spectrum Sensing: failure-mode narration.
- Sensing-Throughput Tradeoffs: operating constraint before metrics.
- Wei multi-domain EMS: RF-facing multi-domain representation and page economy.
- Baye/Broggi varMax, Tiwari DQN-IDS, Trott RF-varMax: technical lineage rather than primary long-form style models.
