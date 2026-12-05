# Journal exemplar candidate search log

## Admission rule

Do not collect papers randomly. Every candidate must fill a named manuscript-design gap.

Status vocabulary:

- INGEST_NEXT: obtain exact PDF + page PNGs + MMD and analyze.
- CANDIDATE: metadata/abstract promising; close reading not yet complete.
- CARRY_FORWARD: prior MILCOM exemplar whose heuristics remain relevant.
- TECHNICAL_ONLY: useful citation/definition but not a composition model.
- REJECT: does not fill a current gap.

## Priority new IoT-J candidates

| Paper | Venue/year | Length | Primary gap | Status |
|---|---|---:|---|---|
| Catching Hackers by Watching Watts: A Measurement Study of Power-Only Attack Detection on Consumer IoT Devices | IEEE IoT-J 2026 | 14 pp. | ROBUSTNESS_STUDY_MODEL; FAILURE_REGIME_MODEL; RESULTS_NARRATIVE_MODEL; DISCUSSION_LIMITATIONS_MODEL | ANALYZED |
| A Novel Radio Frequency Fingerprint Identification Scheme for Few-Shot Open-Set Recognition | IEEE IoT-J 2025 | 16 pp. | JOURNAL_VENUE_STYLE_MODEL; RF_OPEN_SET_MODEL; METHOD_EXPOSITION_MODEL; EXPERIMENT_DESIGN_MODEL | ANALYZED |
| Deep Q-Network-Based Open-Set Intrusion Detection Solution for Industrial Internet of Things | IEEE IoT-J 2024 | 15 pp. | DQN_OPEN_SET_MODEL; LONG_FORM_METHOD_EXPOSITION_MODEL; BASELINE_NARRATIVE_MODEL | ANALYZED |
| An Open-Set Supervised Anomaly Detection Method for Unauthorized Broadcasting Identification | IEEE IoT-J 2025 | 13 pp. | RF_OPEN_SET_MODEL; JOURNAL_VENUE_STYLE_MODEL; RESULTS_NARRATIVE_MODEL; CLAIM_BOUNDARY_MODEL | ANALYZED |
| GRETEL: A Graph Attention Network for Low-SNR Spectrum Anomaly Detection in IoT Communications | IEEE IoT-J 2026 | 14 pp. | RF_ROBUSTNESS_MODEL; COMPUTATIONAL_ANALYSIS_MODEL; MULTI_FIGURE_RESULTS_NARRATIVE_MODEL; FIXED_OPERATING_POINT_MODEL; ERROR_ANALYSIS_MODEL | ANALYZED |
| HADES-IoT: A Practical and Effective Host-Based Anomaly Detection System for IoT Devices (Extended Version) | IEEE IoT-J 2022 | 19 pp. | CONFERENCE_EXTENSION_MODEL; LONG_FORM_SYSTEM_EVALUATION_MODEL; DISCUSSION_LIMITATIONS_MODEL; CLAIM_BOUNDARY_MODEL | ANALYZED |

## Secondary candidates

| Paper | Venue/year | Length | Potential role | Status |
|---|---|---:|---|---|
| Empowering Anomaly Detection in IoT Traffic Through Multiview Subspace Learning | IEEE IoT-J 2025 | 15 pp. | MULTIVIEW_METHOD_MODEL; EXPERIMENT_DESIGN_MODEL; COMPUTATIONAL_COMPARISON_MODEL | CANDIDATE |
| Device Identification and Anomaly Detection in IoT Environments | IEEE IoT-J 2025 | 19 pp. | LONG_FORM_EXPERIMENT_MODEL; SYSTEM_EVALUATION_MODEL | CANDIDATE |
| Multi-Channel CNN-Based Open-Set RF Fingerprint Identification for LTE Devices | IEEE TCCN 2024 | 13 pp. | RF_OPEN_SET_MODEL; CROSS_CONDITION_ROBUSTNESS_MODEL | CANDIDATE |
| Meta-RFF: Meta-Task Adaptive-Based Few-Shot Open-Set Incremental Learning for RF Fingerprint Recognition | IEEE TCCN 2025 | 16 pp. | RF_OPEN_SET_THRESHOLD_MODEL; GENERALIZATION_MODEL | CANDIDATE |
| CAUTION: A Robust WiFi-Based Human Authentication System via Few-Shot Open-Set Recognition | IEEE IoT-J 2022 | 11 pp. | PAGE_BUDGET_MODEL; OPEN_SET_THRESHOLD_MODEL | CANDIDATE |

## Carry-forward MILCOM exemplars

Searchlight, Stitching the Spectrum, SpecForce, HyperAdv, Stealth Spectrum Sensing, Sensing-Throughput Tradeoffs, Wei multi-domain EMS, plus the technical OSR/OOD/calibration lineage already preserved under `papers/milcom2026/reference_notes/`.

Do not automatically duplicate all old papers into the journal library. Link to their existing packages and carry forward only the heuristics needed by the current manuscript.

## First journal-specific heuristic discovered

The 2026 IoT-J paper *Catching Hackers by Watching Watts* provides a highly relevant archival-extension pattern:

> feasibility has already been demonstrated; the journal contribution is a systematic characterization of when the approach remains reliable under realistic variation, when it degrades, and what structural factors explain those regimes.

This maps naturally to DQNGuard:

- MILCOM: fixed-surrogate feasibility and strong initial OSR result.
- Journal: surrogate/target/replication robustness characterization.
- Journal mechanism: target-blind selector evidence and B/C expert gate.
- Journal limitations: residual target-specific failures and restricted PA/dataset scope.

This is a composition analogy only, not a scientific equivalence.


## Exemplar 4 extracted heuristic — Unauthorized Broadcasting

This paper contributes a useful five-stage long-form Results pattern:

1. evaluate the main method under the hardest operational condition;
2. test temporal/distribution shift explicitly;
3. isolate component and boundary behavior with ablation/sensitivity evidence;
4. validate transfer on a distinct public RF dataset;
5. close with adaptation/efficiency cost rather than accuracy alone.

For DQNGuard, transfer the sequencing discipline, not the paper's lack of a dedicated Discussion. Our manuscript should preserve the corresponding operating-cost signal (KR), residual failure cases, no-leakage boundary, and explicit limitations beside the robustness results.


## Exemplar 5 extracted heuristic — GRETEL

GRETEL's strongest transferable pattern is **reviewer-question decomposition under a declared operating constraint**. Rather than reporting one aggregate benchmark, it separately asks about:

1. computational/edge feasibility;
2. end-to-end qualitative behavior;
3. uncertainty and teacher-student bias under low SNR;
4. component necessity through ablation;
5. calibration/reliability;
6. aggregate benchmark performance;
7. severe-interference degradation at a fixed 1% false-alarm rate;
8. false-positive/false-negative structure through confusion matrices.

For DQNGuard, reuse the decomposition discipline: keep the known-rejection operating cost visible while separately answering heterogeneity, method comparison, selector mechanism, cross-fitted gate behavior, tail suppression, and residual failures.

Important non-transfer lessons from close reading:
- Eq. (12) and Algorithm 2 specify different anomaly-score terms;
- the reliability diagram uses anomaly probabilities without clearly defining the score-to-probability mapping;
- most robustness plots use a threshold calibrated to 1% false-alarm rate, while the confusion-matrix analysis switches to a fixed threshold of 0.5;
- the text says "six baseline anomaly detectors" while naming five;
- there is no dedicated post-results Discussion/limitations section.

These are useful hostile-reviewer traps to prevent in the DQNGuard manuscript.


## Exemplar 6 extracted heuristic — HADES-IoT Extended

HADES-IoT is the strongest direct conference-to-journal extension model in the current library.

Its Introduction first lists the core HADES-IoT contributions and then separately states seven journal extensions beyond the preliminary AsiaCCS paper. Those extensions are not presented as a generic claim of "more experiments"; they map to concrete additions in preliminaries, deployability, remote reporting/control, authentication, firmware-update handling, signal monitoring, evaluation, and Discussion.

The most useful transfer for DQNGuard is:

1. disclose the prior conference contribution explicitly and early;
2. state the archival extension as a distinct list of new scientific questions/evidence;
3. let each extension map to a concrete section, experiment, figure/table, or Discussion question;
4. use Evaluation to establish deployability/effectiveness/cost;
5. use Discussion to test assumptions that the benchmark does not resolve;
6. label proposed-but-unevaluated ideas as future/practical extensions rather than blending them into demonstrated capability.

HADES-IoT's Discussion is particularly strong because it names specific boundaries: firmware-update/reprofiling burden, unsuitable volatile PC environments, code-injection attacks that do not spawn a new binary, living-off-the-land behavior, dynamic-library side loading, /dev/kmem attacks, and physical-access attackers.

For DQNGuard, the analogous Discussion should name the five-PA taxonomy, one capture/dataset lineage, surrogate-availability assumption, residual PA4/Hop miss, diagnostic-oracle boundary, generated-surrogate future work, and multi-unknown future work.

Important non-transfer lessons:
- do not spend three pages on Related Work or multiple pages of inherited preliminaries in a 10–12-page working draft;
- avoid absolute language such as "tamper-proof" or "100% effectiveness" when the stated attacker/evidence scope is narrower;
- do not substitute estimated deployment cost for measured cost when a claim depends on it;
- do not let proposed extensions blur into evaluated contributions.


## Priority exemplar set synthesis decision

Phase 9/10 completion review found no remaining named communication gap that justifies another priority exemplar before drafting.

The six-paper set collectively covers:
- conference-to-journal extension framing;
- RF/open-set terminology and method density;
- known-vs-unknown operating tradeoffs;
- hard-condition and distribution-shift Results sequencing;
- fixed-operating-point robustness/calibration/error analysis;
- Discussion/limitations/deployment claim boundaries.

Cross-paper rules are synthesized in:
`reference_notes/JOURNAL_COMPOSITION_HEURISTICS.md`

**Stop rule satisfied:** do not add another exemplar unless manuscript construction exposes a specific uncovered communication problem.
