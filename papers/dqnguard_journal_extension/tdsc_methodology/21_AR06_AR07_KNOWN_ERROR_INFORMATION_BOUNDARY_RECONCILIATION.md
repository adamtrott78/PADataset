# 21 — AR-06 / AR-07 Reconciliation Candidate: Known-Side Error and Target-Blind Information Boundary

Status: **LOCKED / CLOSED — USER APPROVED 2026-12-04**

Purpose:
reconcile:
- **AR-06** — Known rejection versus closed-set backbone classification error;
- **AR-07** — exact deployment / information boundary for target-blind surrogate selection.

No new experiment is authorized by this note.

---

# 1. AR-06 — Metric semantics from the executable evaluator

The shared OSR evaluator records separate known-side quantities:

- `known_closed_acc`: backbone-only known accuracy **before** open-set rejection;
- `known_osr_acc`: known accuracy **after** the OSR decision may reject a sample as unknown;
- `known_reject_rate`: fraction of known samples whose final prediction is the unknown label;
- `osr_macro_f1`: macro-F1 over all known classes plus the unknown class.

Therefore:

**Known rejection is not closed-set misclassification.**

A known sample can:
1. be correctly classified and accepted;
2. be incorrectly classified as another known class and accepted;
3. be rejected as unknown.

The evaluator distinguishes these outcomes.

---

# 2. Correct relationship among backbone error, rejection, and final known error

Let:

- (A_{mathrm{closed}}) = backbone-only known accuracy;
- (A_{mathrm{OSR}}) = known accuracy after rejection;
- (mathrm{KR}) = Known rejection.

Because accepted samples retain the backbone's closed-set prediction and rejected known samples are assigned the unknown label:

[
A_{mathrm{closed}} - A_{mathrm{OSR}}
=
P(	ext{rejected} land 	ext{backbone-correct} mid 	ext{known}).
]

This is the **additional known-label accuracy loss caused by the OSR rejection layer**.

It follows that:

[
0 le A_{mathrm{closed}} - A_{mathrm{OSR}} le mathrm{KR}.
]

The total final known-side error is:

[
1-A_{mathrm{OSR}}.
]

The backbone-only error is:

[
1-A_{mathrm{closed}}.
]

Thus the backbone error is a floor on final known-label error, but **not** a floor on KR.

---

# 3. Correction to the “5% sits on top of classifier error” intuition

The 5% known-rejection budget does **not** mechanically add five percentage points to the classifier's known-class error.

Some rejected known samples may already have been misclassified by the backbone. Rejecting those samples changes the type of error but does not create a new known-label error.

The exact additional accuracy loss caused by rejection is:

**backbone known accuracy − post-rejection known accuracy**,

not KR itself.

Operational interpretation:

- **backbone error** = wrong semantic known-class evidence before OSR;
- **KR** = known windows diverted out of the known channel by the OSR layer;
- **post-rejection known accuracy / OSR macro-F1** = resulting correctness after both effects.

This is stronger and more precise than describing KR alone as “known evidence preservation.”

---

# 4. What the manuscript should say about Known rejection

Keep KR as a primary operating-cost metric because it answers a distinct question:

> How much known traffic/evidence does the open-set layer divert from the known channel?

But avoid implying:

> (1-mathrm{KR}) is the fraction of known evidence that is correct.

It is only the fraction **accepted as known**.

Recommended interpretation:

- U-F1 measures unknown detection quality;
- KR measures known-sample abstention/rejection burden;
- OSR macro-F1 captures joint known/unknown classification behavior;
- where needed, backbone-only known accuracy establishes the pre-OSR classification ceiling/floor.

A strong reader-facing sentence can say conceptually:

**Known rejection measures the additional abstention imposed by open-set routing, while closed-set backbone error remains a separate source of incorrect known evidence.**

No anti-strawman phrasing is needed.

---

# 5. Do we already have the data for an exact decomposition?

Yes at the evaluator-output level.

`pa_eval_dqn_guard_surrogate_open.py` writes the complete metric dictionary from `evaluate_osr_predictions` into each `osr_summary.csv`, including:
- `known_closed_acc`;
- `known_osr_acc`;
- `known_reject_rate`.

Therefore an exact per-case decomposition does **not** require model retraining or new RF inference **if the frozen final-study summary files remain available**.

What is not currently present in the manuscript's selector tables is the aggregate decomposition across the selected 30 cases / complete 120-case study.

A later post-processing pass could compute:
- mean backbone known error;
- mean post-rejection known error;
- mean incremental rejection-induced accuracy loss;
- relationship between that loss and KR.

This is an analysis addition, not a new model experiment.

Whether it earns manuscript space is an advisor/user decision after the initial draft.

---

# 6. Consequence for Figure 4 / residual-risk interpretation

Current Figure 4 is a **surrogate-selection U-F1 regret** figure.

It should not be described as decomposing all sources of open-set or known-side error.

Its job remains:
- where the adaptive selector chooses a suboptimal surrogate;
- by how much U-F1 is lost relative to the retrospective best surrogate.

If known-side error is discussed near Figure 4, the prose should distinguish:
- selector regret;
- known rejection;
- backbone known-class error.

Do not imply that all residual system error is caused by surrogate selection or the OSR layer.

---

# 7. AR-07 — Replace vague “deployment/information boundary” with a lifecycle boundary

Recommended public concept:

**target-blind information boundary**

Use “deployment boundary” only when discussing how the evaluated lifecycle maps to actual pre-deployment configuration and live inference.

The core question is:

> What information may influence the choice before the future target unknown is observed?

---

# 8. Target-blind lifecycle

## Stage 1 — Backbone training for one candidate configuration

Available:
- the three behaviors assigned to the closed known set;
- their training data;
- their known-validation data.

Unavailable:
- target-unknown samples;
- target-unknown labels/outcomes;
- target-open validation.

Candidate surrogate:
- intentionally excluded from that configuration's closed-set backbone training.

Checkpoint selection:
- known-validation evidence only.

This is stronger than older `open_conf` development paths; the finalized robustness campaign uses known-only checkpoint selection.

---

## Stage 2 — Candidate-surrogate evidence / pre-deployment configuration

Available:
- fixed trained backbone;
- known calibration evidence;
- labeled candidate-surrogate calibration examples;
- confidence-space quantities for each candidate;
- feature-space quantities for each candidate.

Unavailable:
- current target-unknown samples;
- current target labels;
- current target U-F1/KR/OSR outcomes.

Each candidate surrogate is a **proxy-open behavior available before deployment**.

This is an explicit deployment assumption.

---

## Stage 3 — Geometry-adaptive selection

For the current held-out target:

Available:
- four candidate confidence-geometry scores;
- four candidate feature-geometry scores;
- the confidence-space nomination;
- the feature-space nomination;
- confidence-space nomination margin;
- a switching threshold learned from **other historical target behaviors**.

Unavailable:
- current held-out target samples;
- current held-out target outcomes;
- retrospective best-surrogate identity for the current target.

Important wording:

**target-blind does not mean the selector was trained without any historical unknown-outcome supervision.**

The switching threshold is a cross-target learned rule:
historical outcomes from other target behaviors identify which geometry expert was better during fitting.

The current target is excluded from its own threshold fit.

---

## Stage 4 — DQNGuard configuration

After the surrogate is selected:

Available:
- selected surrogate calibration evidence;
- known calibration evidence.

DQNGuard:
- fits its learned confidence component using known + selected-surrogate proxy-open evidence;
- fits predicted-class bands from known calibration;
- sets the final score cutoff from known calibration under the known-rejection budget.

Still unavailable:
- future target-unknown samples/outcomes.

This is completed before live inference.

---

## Stage 5 — Live RF inference

Available:
- incoming RF window;
- already configured backbone + DQNGuard decision path.

Output:
- known PA prediction/evidence;
- or unknown behavior candidate.

Not executed per window:
- candidate-surrogate comparison;
- geometry-adaptive surrogate selection;
- cross-target threshold fitting;
- DQNGuard recalibration.

---

## Stage 6 — Evaluation only

Only after configuration is fixed are held-out target samples used to compute:
- U-F1;
- KR;
- OSR macro-F1;
- surrogate rank/regret;
- retrospective ideal-selector diagnostics.

These quantities may evaluate the decision but may not retroactively alter it.

---

# 9. Cross-fitting versus deployment-form refit

During the reported study:

- one target behavior is held out;
- all six cases for that target are excluded from switch-threshold fitting;
- the threshold is learned from 24 cases belonging to the other four target behaviors;
- performance is measured on the held-out target's six cases.

This provides leakage-safe performance estimation for the target-blind rule.

After evaluation:

- a scalar threshold may be refit on all 30 historical cases;
- that refit is a **future-deployment configuration** learned from historical tasks;
- it must not be used to report performance on those same 30 cases.

The manuscript should say this positively and explicitly.

---

# 10. Candidate-surrogate availability assumption

The method assumes a finite, labeled pool of proxy-open behaviors is available before deployment.

For each candidate configuration:
- the candidate surrogate is withheld from the closed-set backbone;
- it supplies proxy-open evidence during configuration;
- the true future unknown remains unavailable.

This assumption belongs in:
- Section III problem formulation;
- Section V experimental protocol;
- Section VII limitations/deployment interpretation.

The method does not yet:
- synthesize a surrogate when no candidate exists;
- search an unbounded behavior space;
- learn directly from the future target unknown.

---

# 11. Manuscript consequences

## Section III — Background and Surrogate-Selection Problem

Add an explicit target-blind lifecycle / information-boundary description before the formal selection problem.

Define separately:
- closed known set;
- candidate surrogate pool;
- target unknown;
- historical cross-target selector-training evidence;
- evaluation-only outcomes.

## Section IV — Method

When explaining cross-target threshold fitting, explicitly state:
- historical outcomes from other targets are used to learn the switch;
- the current held-out target is excluded.

Avoid overly broad:
> no unknown outcomes are used.

Prefer:
> no samples, labels, or outcomes from the current target unknown influence its surrogate choice.

## Section V — Experimental Design

Retain:
- known-only checkpoint selection;
- target-open validation disabled;
- leave-one-target-out selector fitting;
- target outcomes revealed only after choices are fixed.

## Section VII — Discussion

Interpret the boundary as:
- a validity condition for target-blind selection;
- a pre-deployment/live-inference lifecycle distinction;
- a candidate-surrogate availability assumption.

---

# 12. Proposed AR-06 disposition

**LOCKED / CLOSED — ACCEPTED WITH METRIC-SEMANTICS CORRECTION**

Freeze:
- KR and backbone misclassification are distinct;
- backbone error is a floor on final known-label error, not on KR;
- the 5% KR budget does not simply add 5 percentage points of total known error;
- OSR-induced incremental known-accuracy loss can be computed as `known_closed_acc - known_osr_acc`;
- no model rerun is required if frozen summary files remain available.

Add a post-first-draft advisor question on whether this exact decomposition earns manuscript space.

---

# 13. Proposed AR-07 disposition

**LOCKED / CLOSED — TARGET-BLIND LIFECYCLE BOUNDARY ACCEPTED**

Freeze:
- target-blind information boundary as the public concept;
- explicit pre-deployment versus live-inference lifecycle;
- known-only backbone checkpoint selection;
- candidate-surrogate evidence is allowed pre-deployment;
- current target samples/labels/outcomes are unavailable until evaluation;
- switching threshold is learned from other historical target outcomes under leave-one-target-out fitting;
- full-data refit is future-deployment form only, not evidence for the reported 30 cases;
- finite candidate-surrogate availability is an explicit assumption/limitation.


---

# 14. Final disposition

User explicitly approved and locked AR-06 and AR-07.

## AR-06 — LOCKED

Internal scientific semantics are frozen:
- KR and backbone misclassification are distinct;
- backbone error is a floor on final known-label error, not on KR;
- the 5% KR budget does not mechanically add five percentage points of error;
- an exact rejection-induced known-accuracy loss can be computed from existing evaluator outputs if later desired.

**Initial-draft constraint:** do not add a new backbone-error/KR decomposition discussion, table field, or training/model-selection interpretation before advisor review. The standard KR budget/metric remains in the manuscript where the existing method and Results require it. The optional AR-06 expansion is deferred to AQ-03.

## AR-07 — LOCKED

The article now uses **target-blind information boundary** as the primary validity concept.

Frozen lifecycle:
1. known-only backbone training/model selection;
2. pre-deployment candidate-surrogate evidence;
3. geometry-adaptive selection using a cross-target switch learned from other historical target outcomes;
4. DQNGuard configuration;
5. live RF inference with no per-window surrogate reselection/recalibration;
6. evaluation-only revelation of the current target outcomes.

Frozen claim:
**no samples, labels, or outcomes from the current target unknown influence its surrogate choice.**

Finite labeled candidate-surrogate availability is an explicit assumption/limitation. Full-data switch refitting is future-deployment configuration, not reported historical performance evidence.
