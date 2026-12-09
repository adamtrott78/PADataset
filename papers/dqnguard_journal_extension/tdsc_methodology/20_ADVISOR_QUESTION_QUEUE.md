# 20 — Advisor Question Queue

Status: **CLOSED to active questions as of 2026-12-08.** The entries below preserve the prior discussion agenda for provenance. For current decisions see the [decision register](24_STEP1_AUTHORITATIVE_DECISION_REGISTER.md) and [Second-draft additions](30_SECOND_DRAFT_ADDITIONS.md). The old edge-cost and standalone known-side decomposition questions are deferred, not first- or second-draft commitments. No new experiment is authorized here.

Purpose:
preserve optional scientific additions that should **not** block the initial TDSC draft.

Policy:
- finish the evidence-complete initial draft first;
- present each item to the advisor with a clear scientific benefit, cost, and scope consequence;
- do not launch new experiments from this queue without explicit advisor/user authorization;
- items may be added as later architecture reconciliations expose additional advisor-gated decisions.

---

## Ratified review gates added 2026-12-07

These were the questions before the December 8 advisor discussion:

1. Should Known rejection ever be incorporated or discussed as part of training, rather than remaining a calibration/evaluation operating constraint?
2. Is the journal extension sufficiently distinguished from the MILCOM conference contribution?
3. Should the operational/battlefield framing be increased or reduced in the submitted article?

The 12-page policy, 95% confidence-interval policy, and Figure 1 banner are no longer open advisor questions.

---

## AQ-01 — Resolved: plan a later K-means runtime OSR comparison

**Origin:** AR-05

### Question for advisor

Would a direct K-means or centroid-distance live OSR baseline materially strengthen the TDSC submission, or would it broaden the paper beyond the surrogate-selection contribution without enough benefit?

### Why it might help

- signal/RF practitioners may naturally ask why live feature-space clustering is not sufficient;
- a direct baseline could make the distinction between clustering-based rejection and DQNGuard especially concrete;
- it could test whether a simple embedding-distance rejector remains competitive on PADataset.

### Why it may not be necessary

- clustering-based runtime rejection answers a different question from target-blind **pre-deployment surrogate selection**;
- RQ3 already tests whether the feature-geometry expert alone is sufficient for surrogate selection;
- RQ2 already compares live OSR methods;
- the Related Work/Discussion can answer the clustering question accurately without manufacturing a weak baseline;
- adding it requires new experiment design, threshold semantics, implementation, validation, and manuscript space.

### Current recommendation

**Do not add before the initial draft.**
Superseded by the December 8 decision: see the second-draft additions for the two planned operating points.

---

## AQ-02 — Should we add edge-compute / latency / energy measurements?

**Origin:** AR-08

### Question for advisor

Would measured deployment-cost evidence—latency, memory, compute, or energy per live RF inference—materially strengthen the CWoS/edge-deployment claim enough to justify a new measurement campaign?

### Why it might help

- the Introduction motivates resource-constrained, low-latency edge sensing;
- measured deployment cost could convert that motivation into direct feasibility evidence;
- it could strengthen the distinction between pre-deployment configuration cost and live inference cost.

### Why it may not be necessary

- the central article contribution is surrogate-selection robustness, not model compression or hardware acceleration;
- geometry-adaptive surrogate selection is pre-deployment and does not automatically add per-window selector cost;
- hardware/energy measurements can become platform-specific and expand the paper's claim surface;
- the initial draft deadline is short and the experiments have been frozen.

### If advisor wants it

Measure separately:
1. pre-deployment surrogate-selection/configuration cost;
2. live DQNGuard per-window inference latency;
3. memory footprint;
4. energy/power only if the measurement method is defensible;
5. any alternative runtime detector cost only if a direct baseline is also authorized.

### Current recommendation

**Do not add before the initial draft.**
Ask advisor after reviewing the complete paper.

---

# Pending additions

Later reconciliation items may add advisor questions here, especially if AR-06 reveals that known-class/backbone error decomposition would require new measurement.


---

## AQ-03 — Should we add an explicit known-side error decomposition?

**Origin:** AR-06

### Question for advisor

Would the paper benefit from explicitly decomposing known-side error into:
- backbone-only known-class error;
- additional accuracy loss caused by OSR rejection;
- total post-rejection known error?

### Why it might help

- prevents readers from interpreting KR as total known-side error;
- makes the 5% known-rejection budget operationally precise;
- separates classifier limitations from open-set routing cost;
- could strengthen the CWoS argument about preserving useful known evidence.

### Why it may not be necessary

- KR and OSR macro-F1 already expose the principal operating tradeoff;
- adding another metric family may increase table/Discussion complexity;
- the article's central contribution is surrogate selection, not error-accounting methodology.

### Existing data status

The evaluator already writes:
- `known_closed_acc`;
- `known_osr_acc`;
- `known_reject_rate`

for each case.

Therefore, if the frozen final-study `osr_summary.csv` files remain available, the key incremental quantity

`known_closed_acc - known_osr_acc`

can be computed by post-processing existing results without model retraining.

### Current recommendation

**Historical recommendation:** defer this standalone decomposition.
Do not add a new backbone-error/KR decomposition paragraph, table value, or training/model-selection discussion to the initial draft.

The existing manuscript may still define and report the ordinary Known rejection budget/metric where the current DQNGuard method and Results require it; that is not the optional AR-06 expansion.

After the advisor reviews the first draft, ask whether the explicit decomposition should appear as a table value, short paragraph, supplement item, or not at all.


---

## AQ-04 — CLOSED: Figure 1 target-unknown banner

**Origin:** Figure 1 component review / AR-07

### Question for advisor

Should Figure 1 keep a dedicated visual banner stating that the target unknown is unavailable during configuration, or should that target-blind boundary be communicated more subtly through the figure structure plus the surrounding prose/caption?

### Why the banner may help

- the target-blind information boundary is a load-bearing validity condition;
- it makes current-target exclusion immediately visible during a figure-only skim;
- it reduces the risk that a reviewer assumes target examples or target outcomes influenced surrogate selection.

### Why the banner may hurt

- it can become the most visually salient object even though the two-geometry adaptive selector is the article's technical center of gravity;
- it consumes vertical space in the already information-dense pre-deployment region;
- the same semantic boundary is already defined positively in the surrounding prose and can be reinforced in the caption;
- a heavy red treatment can read like a warning/disclaimer rather than part of the scientific mechanism.

### Final disposition

**CLOSED by user ratification on 2026-12-07.** Retain and lock the corrected Figure 1, including the current banner. The target-blind semantic boundary remains mandatory. Any later cosmetic change requires the user to reopen the locked figure explicitly.
