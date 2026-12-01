# Rule A selector provenance

## Purpose

This note closes the manuscript-provenance gap for the historical Rule-A surrogate selector.

The tracked journal summary tables preserve Rule-A decisions and aggregate outcomes but label the mechanism only as a frozen historical Rule A. The exact definition was recovered from the archived project analysis:

`MTH602_robustness_selector_analysis_2026-11-30(1).md`

## Frozen definition

**Rule A:** surrogate calibration-open recall at the known-only threshold; higher is better.

For each target×replication selector group:

1. there are four eligible surrogate candidates;
2. compute each candidate's calibration-open recall using the known-only rejection threshold;
3. choose the surrogate with the highest Rule-A score.

The archived analysis also freezes the adjacent definitions:

- Rule B: confidence-geometry score = standardized P1 drop + standardized top-two-gap drop + standardized entropy rise; higher is better;
- Rule C: `sur_centroid_margin_median`; higher is better.

## Claim boundary

Rule A is target-blind in the selector study because its score is computed from surrogate calibration behavior at the known-only threshold. Held-out target U-F1 is used only to evaluate the chosen surrogate, not as the Rule-A score.

Do not reconstruct additional tie-breaking or a more granular recall formula unless a lower-level executable provenance source is later recovered. The archived analysis establishes the selector score and ordering rule, not an extra tie-break contract.

## Source status

Recovered on 2026-12-01 from the user's archived project file:
`MTH602_robustness_selector_analysis_2026-11-30(1).md`.

This note is paper-production provenance. It does not override machine-readable selector outcomes or scientific result tables.
