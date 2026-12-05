# 15 — Frozen TDSC Article Architecture Baseline

Status: **FROZEN ARCHITECTURE BASELINE — USER REVIEWED 2026-12-04**

This file freezes the article's structural bones after the first full user architecture review.

It is deliberately **not immutable**. Changes are permitted only through explicit reconciliation items recorded in `16_ARCHITECTURE_REVIEW_QUEUE.md`. Stream-of-consciousness ideas, new experiments, or legacy manuscript structure do not silently override this baseline.

## Governing scientific spine

**surrogate dependence**
→ **target-blind surrogate-selection problem**
→ **confidence-space geometry + feature-space geometry**
→ **geometry-adaptive surrogate selection**
→ **replicated operating evidence**
→ **residual risk and deployment meaning**

The article remains self-contained even though the original MILCOM DQNGuard paper will be supplied as prior-work documentation during IEEE Computer Society submission.

## Section architecture

### I. Introduction

Jobs:
- establish the cyber/EW operational importance of RF preliminary-action sensing;
- connect the problem to cyberspace windows of superiority without claiming that DQNGuard is the entire CWoS system;
- explain why closed-set misclassification of novel RF behavior is dangerous to downstream reasoning;
- cite the original DQNGuard study, state what it established, and make the unresolved surrogate-dependence problem explicit;
- introduce target-blind surrogate selection;
- preview confidence-space and feature-space geometry as complementary novelty views;
- make the predecessor → unresolved problem → present technical response legible without a study-evolution table;
- state contributions and RQs.

Operational framing is resolved by AR-01: CWoS motivates time-sensitive trustworthy RF evidence, while DQNGuard remains an RF sensing/triage layer rather than an end-to-end CWoS system.

### II. Related Work

Jobs:
- position OSR/calibration;
- VarMax;
- learned decision heads / RF-adapted DQN-IDS;
- RF open-set sensing;
- feature-/distance-based OSR and clustering alternatives, including RF K-means/centroid methods and their representation-dependence;
- original DQNGuard relation where needed;
- distinguish runtime clustering-based rejection from this article's pre-deployment feature-geometry surrogate selection;
- establish that confidence-space and feature-space evidence are distinct families without claiming clustering is intrinsically inferior.

This section functions as a deficiency/positioning map, not a literature inventory. The Introduction must already establish the surrogate-dependence problem and preview the complementary-geometry response so the literature can be interpreted against the paper's actual scientific question.

### III. Background and Surrogate-Selection Problem

Jobs:
- make inherited DQNGuard/data/model context self-contained even though the MILCOM paper is supplied with the submission;
- define target unknown, surrogate behavior, candidate surrogate, known behavior/class;
- explain the OTA/eight-channel evidence path at the level needed for the new method;
- define the known-rejection budget and original fixed-surrogate configuration;
- define the **target-blind information boundary** before solution details;
- distinguish the lifecycle stages: known-only backbone training/model selection → candidate-surrogate evidence → geometry-adaptive selection → DQNGuard configuration → live RF inference → evaluation-only target outcomes;
- state that historical outcomes from other target behaviors may fit the cross-target switch, while no samples, labels, or outcomes from the current target unknown influence its surrogate choice;
- define finite labeled candidate-surrogate availability as a pre-deployment assumption;
- distinguish pre-deployment configuration from live RF inference;
- state the exact surrogate-selection problem.

This section remains distinct from Related Work. The attached MILCOM paper is comparison evidence for novelty review, not prerequisite reading.

### IV. Target-Blind Geometry-Adaptive Surrogate Selection

Conceptual order:

candidate-surrogate selection problem

→ **confidence-space geometry**
→ confidence-geometry shift score
→ confidence-geometry selector

→ **feature-space geometry**
→ feature-geometry separation margin
→ feature-geometry selector

→ confidence-space nomination margin
→ **geometry-adaptive surrogate selector**
→ cross-target / leave-one-target-out fitting

The two geometries are the scientific concepts. Scores and selectors operationalize them.

For the cross-target switch, historical outcomes from other target behaviors may be used during fitting; the current held-out target's samples, labels, and outcomes remain unavailable to its own surrogate choice. The full-data threshold refit is deployment-form configuration only and is not used to report performance on the same historical cases.

### V. Experimental Design

Jobs:
- five behaviors;
- 20 ordered target–surrogate directions;
- six replications and exact partition/training-seed semantics;
- target isolation with known-only backbone checkpoint selection and target-open validation disabled;
- DQNGuard, RF-adapted DQN-IDS, VarMax;
- surrogate-recall baseline;
- leave-one-target-out switch-threshold fitting with current-target outcomes revealed only after choices are fixed;
- ideal geometry selector and ideal all-surrogate selector as retrospective non-deployable diagnostics;
- Unknown F1, Known rejection, OSR macro-F1;
- statistical reporting.

No study-evolution table in main text.

### VI. Results

Four evidence-driven RQs:

**RQ1 — Surrogate dependence**
How strongly and consistently does surrogate choice affect DQNGuard across target behaviors and robustness replications?

**RQ2 — Operating robustness**
How do DQNGuard, RF-adapted DQN-IDS, and VarMax behave across the complete robustness study when Unknown F1 is interpreted together with Known rejection and OSR macro-F1?

**RQ3 — Target-blind geometry-adaptive selection**
Can complementary confidence-space and feature-space geometry support surrogate selection without observing the target unknown, and how much does geometry-adaptive selection improve over either geometry alone?

**RQ4 — Residual risk**
Where does geometry-adaptive selection still fail, and what do those failures reveal about residual surrogate risk and deployment/generalization limits?

RQ3 is the center of gravity of the article.

### VII. Discussion

Required jobs:
- interpret structured surrogate dependence as an operational reliability/dependability concern without repetitive wording;
- explain why confidence-space and feature-space geometry complement one another;
- answer the practitioner question about clustering-based RF OSR without anti-clustering rhetoric;
- interpret Known rejection as a co-equal operating cost;
- explain the target-blind information boundary and pre-deployment/live-inference lifecycle;
- interpret residual failures/regret;
- bound the finite labeled candidate-surrogate availability assumption;
- bound generalization beyond the historical target behaviors;
- clearly localized limitations;
- concise data/code availability statement.

AR-06 is locked internally: Known rejection and backbone misclassification are distinct error channels. The first draft does **not** add a new backbone-error/KR decomposition surface; that optional analysis remains advisor-gated in AQ-03. Standard KR budget/metric definitions remain where required by the existing method and Results.

### Data and Code Availability surface

Use one compact **Data and Code Availability** paragraph at the end of Discussion, immediately before Conclusion.

It should:
- point to the public PADataset/code repository and public dataset location once finalized;
- identify the availability of regeneration/evaluation materials at a reader-facing level;
- use a persistent dataset DOI/citation if one exists at submission time;
- avoid internal CSV/JSON/SHA/run-ID/checkpoint provenance;
- avoid becoming a contribution bullet or standalone reproducibility narrative.

Exact URLs/citations remain unfrozen until the public package is finalized.

### VIII. Conclusion

Jobs:
- restate the operational problem;
- restate target-blind geometry-adaptive response;
- couple Unknown F1 gains with Known rejection;
- reiterate the wider cyber/EW/CWoS significance at the evidence-supported level, using the AR-01 boundary that DQNGuard supplies RF evidence to downstream reasoning rather than implementing the full CWoS system;
- state residual boundary succinctly;
- end on dependable open-world RF sensing significance, not a future-work list.

## Frozen initial main-text evidence inventory

### Figure 1 — operationally situated mechanism / information boundary

Visual scope:
- light outer frame: **CWoS operational context**;
- inner evaluated-system frame: **RF preliminary-action sensing and open-world decision configuration**;
- the inner frame is explicitly split by deployment phase:

  **Pre-deployment configuration**
  - trained multi-domain backbone provides confidence-space and feature-space evidence for the four candidate surrogates;
  - geometry-adaptive surrogate selection chooses the surrogate configuration without access to the future target unknown;
  - the selected surrogate is then used to configure/calibrate the DQNGuard open-set decision layer.

  **Live RF inference**
  - OTA RF windows pass through the already configured backbone + DQNGuard decision path;
  - live outputs are **known PA evidence** or **unknown behavior candidates**;
  - the geometry-adaptive surrogate selector is **not rerun for each live RF window**.

- one downstream contextual consumer outside the evaluated-system frame but inside the CWoS frame: **downstream cyber/EMS reasoning**.

The outer frame is context, not a computational stage. The phase split must make clear that surrogate selection is a pre-deployment configuration operation, while live inference uses the selected/configured DQNGuard path.

Timing/scope communication rule:
- **primary explanation belongs in the prose immediately before Fig. 1**, after the pre-deployment/live distinction has been defined in Section II;
- the figure itself must visibly label **Pre-deployment configuration** and **Live RF inference**;
- the caption should describe those visible phases concisely rather than introduce a defensive scope/timing disclaimer;
- avoid “locate.”

Preferred prose semantics before the figure:
**After model training, surrogate selection is performed once as a pre-deployment configuration step. The selected surrogate determines the DQNGuard configuration used during live operation; incoming RF windows then follow the fixed calibrated inference path, without rerunning surrogate selection online.**

Preferred caption semantics:
**Operationally situated DQNGuard workflow, separating pre-deployment surrogate configuration from live RF inference within the wider CWoS context. Known PA evidence and unknown behavior candidates feed downstream cyber/EMS reasoning.**

Whether the pre-deployment/live split ultimately renders as two visual lanes, two subpanels, or one annotated flow remains deferred to figure review.

AR-09 is closed: the outer CWoS frame and downstream cyber/EMS reasoning cue are retained because they communicate operational context, while the inner evaluated mechanism remains visually dominant. Figure review may change rendering, not this semantic boundary.

### Figure 2 — replicated target–surrogate matrix
Primary RQ1 evidence proving structured surrogate dependence.

### Table I — method operating comparison
Exact U-F1 / KR / OSR macro-F1 for DQNGuard, RF-adapted DQN-IDS, and VarMax.

### Table II — surrogate-selection comparison
Exact results for random selection, surrogate-recall baseline, confidence-geometry selector, feature-geometry selector, geometry-adaptive selector, and retrospective ideal diagnostics. Conventional readable layout required.

### Figure 3 — geometry-adaptive regime map
Primary RQ3 mechanism/evidence figure. Must make expert disagreement, threshold direction, correct switching, incorrect switching, and need for adaptation immediately legible. This figure must prove complementarity from the present study rather than relying on literature claims.

### Figure 4 — residual-risk matrix
Primary RQ4 evidence. Must localize where the adaptive policy fails and by how much.

Its job is specifically **surrogate-selection residual risk / U-F1 regret**, not decomposition of backbone error, Known rejection, or all sources of system error. The optional AR-06 known-side decomposition remains advisor-gated and does not expand Figure 4 in the initial draft.

## Removed from default main text

- study-evolution table;
- duplicate DQNGuard panel in cross-method heatmaps;
- aggregate performance figure duplicating Table I;
- selector progression figure duplicating Table II;
- separate per-target gate artifact unless Figure 3 cannot do its job;
- separate regret/rank figure unless Figure 4 + Table II cannot communicate the tail.

Additional figures are admitted only after holistic figure review demonstrates a missing reader job.

## Contribution architecture

1. replicated characterization of surrogate dependence;
2. complementary target-blind confidence-space and feature-space geometry;
3. geometry-adaptive surrogate selection with leakage-safe cross-target fitting;
4. operating-cost and residual-risk evaluation.

Reproducibility is not a co-equal scientific contribution by default.

## Figure-review protocol

Every retained figure will be audited as a sequential reviewer experience:

1. reviewer reaches the prose introducing the figure with only prior-paper context already supplied by the article;
2. reviewer reads the introduction to the figure;
3. reviewer inspects the figure;
4. reviewer reads the caption;
5. reviewer re-inspects the figure;
6. reviewer returns to the prose and reads through the interpretation;
7. reviewer should now be able to state:
   - what question the figure answers;
   - how its encodings work;
   - what evidence it provides;
   - how it answers the corresponding RQ;
   - what limitation/exception remains.

If not, repair the prose/figure/caption system before adding another figure.

## Page policy

The current IEEE Computer Society Transactions regular-paper overlength threshold is 12 formatted pages including references; pages or fractions beyond that threshold incur mandatory overlength charges.

Working drafting policy:
- allow the first complete draft to breathe, including temporary spill to page 13;
- compress only after the full scientific story exists;
- target a final paper near 12 formatted pages;
- cut duplicated evidence before cutting definitions, information-boundary explanation, RQ setup, figure interpretation, or limitations.


## Advisor-gated post-draft additions

The initial draft does **not** add new measurement campaigns for:
- direct K-means runtime OSR comparison;
- edge compute / latency / memory / energy;
- explicit known-side error decomposition.

These remain in `20_ADVISOR_QUESTION_QUEUE.md` and may be authorized only after advisor review of the complete first draft.
