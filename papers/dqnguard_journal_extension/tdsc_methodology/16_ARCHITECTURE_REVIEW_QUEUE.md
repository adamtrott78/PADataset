# 16 — TDSC Architecture Review Queue

Status: **ACTIVE RECONCILIATION QUEUE — 2026-12-04**

Purpose:
convert the user's full architecture review into discrete, reviewable amendments against the frozen baseline in `15_TDSC_ARTICLE_ARCHITECTURE_BASELINE.md`.

Rule:
the frozen architecture changes only when an item below is explicitly reconciled.

Priority:
- **P0** — can materially change the article's scientific framing or architecture;
- **P1** — important interpretation / figure / discussion issue;
- **P2** — useful improvement, optional experiment, or production detail.

---

## AR-01 — Cyber/EW / CWoS operational framing
**Priority:** P0  
**Status:** LOCKED / CLOSED

User concern:
the article must preserve and strengthen the battlefield rationale for DQNGuard, especially the role of rapid RF sensing and open-world inference in cyberspace windows of superiority.

Key ideas supplied by user:
- communications/networked sensing are central to battlefield operations;
- distributed edge sensing can feed higher-level reasoning;
- edge systems are latency/compute constrained;
- closed-set unknown misclassification can corrupt downstream reasoning;
- explicit unknown routing preserves ambiguity and supports later analysis/label-making;
- this matters because useful cyberspace windows are time-bounded.

Evidence-bound caution:
do not claim DQNGuard implements the entire autonomous command/reasoning hierarchy, guarantees confidentiality/integrity, or itself creates a CWoS.

Resolution:
1. CWoS framing strengthened in Introduction, a compact Section II bridge, Discussion, and Conclusion;
2. DQNGuard remains an RF sensing/triage layer, not an end-to-end CWoS system;
3. Fig. 1 uses a light outer **CWoS operational context** frame, an inner evaluated RF system split into **pre-deployment configuration** and **live RF inference**, and one **downstream cyber/EMS reasoning** consumer;
4. geometry-adaptive surrogate selection and DQNGuard calibration are explicitly pre-deployment; the selector is not shown as a per-window live inference operation;
5. timing and scope semantics are defined in prose before Fig. 1; the figure visually separates pre-deployment configuration from live inference; the caption stays concise and descriptive rather than carrying first-time clarification;
6. full battlefield hierarchy/LLM/vehicle/CWoS-estimation pipeline remains excluded.

Promoted heuristic: **positive semantic definition in prose → visual reinforcement → concise caption → corrective negation only for a genuine remaining ambiguity**.

---

## AR-02 — Prior MILCOM paper is supplied with TDSC submission
**Priority:** P0  
**Status:** LOCKED / CLOSED

Verified IEEE Computer Society policy:
- prior related published work must be cited;
- copies must be supplied as supporting documentation;
- authors must describe differences from the preliminary/conference version.

Architecture consequence to reconcile:
- article remains self-contained;
- extension delta must be reviewer-obvious;
- use concise prior-work delta in Introduction rather than a study-evolution table;
- detailed delta belongs in cover letter/submission documentation.

Locked AR-02 resolution:
- attached MILCOM paper is comparison evidence, not prerequisite reading;
- cite original DQNGuard and state predecessor → unresolved problem → present response in the Introduction;
- keep inherited foundation needed for reader independence;
- make new geometry-adaptive technical/evaluation territory visually and structurally obvious;
- put detailed paper-to-paper differences in submission documentation.

---

## AR-03 — Twelve-page overlength threshold
**Priority:** P1  
**Status:** VERIFIED / BASELINE UPDATED

Verified IEEE Computer Society policy:
- regular Transactions threshold = 12 formatted pages including references;
- $220 mandatory charge per page or fraction beyond threshold after final editing/layout;
- submission-page limits may differ.

Working policy:
draft naturally, tolerate temporary page 13, strategically compress after complete draft.

---

## AR-04 — Why problem formulation precedes Related Work
**Priority:** P0  
**Status:** LOCKED / CLOSED

User request:
explain which exemplar papers and heuristics justify Section II before Related Work.

Reconciliation requires:
- distinguish TDSC convention from DQNGuard-specific epistemic need;
- cite exemplar patterns and synthesis heuristics;
- decide whether baseline placement survives review.

Locked AR-04 resolution:
- baseline ordering does **not** survive unchanged;
- move Related Work to Section II;
- move Background + Surrogate-Selection Problem to Section III;
- preserve the distinction between those sections;
- establish the surrogate-dependence problem and conceptual geometry response in the Introduction before Related Work;
- rationale: most TDSC exemplars use early Related Work, the closest extension exemplar Perception-Aware uses Intro → Related Work → Background/Design Motivation, and vCNN shows that conceptual “Main Idea” can be established before Related Work while detailed prerequisites follow later.

---

## AR-05 — Clustering / K-means / multi-domain feature-geometry alternative
**Priority:** P0/P1  
**Status:** LOCKED / CLOSED

User concern:
signal practitioners naturally ask why feature-space clustering alone is not sufficient for anomaly detection / CWoS use.

Potential article value:
- explain limitations/assumptions of clustering-only OSR;
- distinguish live anomaly detection from our use of feature geometry for **pre-deployment surrogate selection**;
- show why confidence-space evidence remains necessary;
- connect this directly to RQ3 complementarity.

Do not claim:
- K-means is inherently too energy-intensive;
- our method is lower-energy;
unless evidence supports the claim.

Need:
targeted literature review before changing Related Work or claims.

Locked AR-05 resolution:
- treat K-means / feature-distance OSR as legitimate, not a strawman;
- explain that its effectiveness depends on useful learned geometry and an added rejection/calibration rule;
- distinguish runtime clustering-based rejection from this article's pre-deployment feature-geometry surrogate selection;
- use confidence-space geometry as a complementary evidence view rather than claiming feature geometry is intrinsically inferior;
- add compact Related Work + Discussion treatment;
- make no K-means energy/runtime inferiority claim;
- add no new clustering experiment before the initial draft unless advisor/reviewer later requires it.

---

## AR-06 — Known-rejection interpretation vs backbone classification error
**Priority:** P1  
**Status:** LOCKED / CLOSED

User hypothesis:
some observed known-side error may be attributable to the closed-set classifier itself, and this might establish a floor separate from OSR rejection.

Need to distinguish:
- known-class misclassification;
- known rejection as unknown;
- 5% known-rejection calibration target;
- OSR macro-F1.

Do not launch new experiments until checking whether existing frozen artifacts already contain enough data.

Potential outputs:
- clarification in Discussion without new data;
- optional error decomposition if data already exist;
- advisor-gated follow-on measurement if it requires reruns.

Locked AR-06 resolution:
- KR is distinct from closed-set misclassification;
- backbone-only known error is a floor on final known-label error, not on KR;
- the 5% KR budget does not mechanically add five percentage points to classifier error;
- incremental known-accuracy loss from OSR rejection is `known_closed_acc - known_osr_acc`;
- evaluator summaries already contain the required per-case fields, so an exact aggregate decomposition may require only post-processing, not model reruns;
- whether that decomposition earns manuscript space is advisor-gated after the initial draft.

Draft-surface constraint: do not add a new backbone-error/KR decomposition discussion before advisor review. Keep the ordinary KR budget/metric where scientifically required; defer the new decomposition/interpretation surface to AQ-03.

---

## AR-07 — What “deployment / information boundary” means
**Priority:** P1  
**Status:** PROPOSED RESOLUTION — AWAITING USER REVIEW

Need reader-facing definition:
- what information exists when the selector is fit/used;
- what target-unknown information is unavailable;
- which quantities are evaluation-only;
- when target outcomes become visible;
- what candidate-surrogate availability the deployment scenario assumes.

This is a validity boundary, not a claim that the paper implements the whole battlefield deployment system.

Locked AR-07 resolution:
- use **target-blind information boundary** as the primary public concept;
- explicitly separate backbone training, pre-deployment candidate-surrogate evidence, geometry-adaptive selection, DQNGuard configuration, live RF inference, and evaluation-only target outcomes;
- state that the switch threshold is learned from historical outcomes of other target behaviors under leave-one-target-out fitting;
- avoid the broader claim that no unknown outcomes are ever used;
- freeze the precise claim: no samples, labels, or outcomes from the **current target unknown** influence its surrogate choice;
- full-data threshold refit is future-deployment form only and is not used for reported performance;
- finite labeled candidate-surrogate availability is an explicit deployment assumption/limitation.

---

## AR-08 — Optional lightweight edge-compute / energy evidence
**Priority:** P2  
**Status:** LOCKED / CLOSED — DEFERRED TO ADVISOR GATE

Potential value:
support edge-deployment relevance with latency, compute, memory, or energy evidence.

Risks:
- new measurement campaign;
- hardware dependence;
- four-day initial-draft deadline;
- may broaden scope away from frozen contribution.

Locked resolution:
- no edge-compute/latency/memory/energy experiment before the initial draft;
- keep AQ-02 as a post-draft advisor decision;
- any future measurement must separate pre-deployment configuration cost from live per-window inference cost;
- make no efficiency claim without measurements.

---

## AR-09 — Figure 1 operational framing vs mechanism clarity
**Priority:** P1  
**Status:** LOCKED / CLOSED — RENDERING REMAINS FOR FIGURE REVIEW

User agrees:
surrogate-selector logic deserves its own clear visual and the old all-in-one hero was too sprawling.

Locked resolution:
AR-01 already resolved this dependency.
- retain the light outer **CWoS operational context** frame;
- retain one **downstream cyber/EMS reasoning** consumer;
- keep the evaluated pre-deployment/live DQNGuard mechanism visually dominant;
- rendering may change during figure review, but the semantic context/mechanism boundary is frozen.

---

## AR-10 — Figure 3 must prove geometric complementarity
**Priority:** P0/P1  
**Status:** LOCKED / CLOSED — REQUIREMENT FROZEN

Figure 3 is the visual heart of RQ3.

It must make immediately legible:
- neither geometry is sufficient across all cases;
- which cases favor confidence geometry;
- which favor feature geometry;
- threshold direction;
- correct switching;
- switching failures;
- why adaptive selection improves surrogate choice.

This requirement is frozen; rendering remains open.

---

## AR-11 — Figure 4 residual failure and error attribution
**Priority:** P1  
**Status:** LOCKED / CLOSED

Figure 4 must show exactly:
- where geometry-adaptive selection fails;
- by how much;
- where it succeeds.

Locked resolution:
- Figure 4 remains an RQ4 **surrogate-selection regret/residual-risk** figure;
- it does not decompose backbone error, Known rejection, or all system error;
- AR-06's optional known-side decomposition is advisor-gated and excluded from the initial figure;
- prose must avoid attributing every residual system error to surrogate selection.

---

## AR-12 — Minimal figure count / no clutter
**Priority:** P1  
**Status:** LOCKED / CLOSED

Default main-text inventory remains intentional and sparse.
Do not add figures until figure review demonstrates a missing reader job.

Removed default artifacts remain removed:
- study-evolution table;
- duplicate DQNGuard heatmap;
- aggregate duplicate of Table I;
- selector duplicate of Table II;
- separate gate/per-target/regret figures unless the four primary visuals fail.

---

## AR-13 — Holistic figure-review protocol
**Priority:** P1  
**Status:** LOCKED / CLOSED — BASELINE CODIFIED

Reviewer starts with zero local figure knowledge and reads sequentially:
intro prose → figure → caption → figure → continuation/interpretation → optional return to figure.

A figure passes only if the full prose+caption+visual system lets the reviewer explain:
- encodings;
- purpose;
- evidence;
- RQ answer;
- limitation.

---

## AR-14 — Contributions ↔ RQs ↔ evidence objects
**Priority:** P1  
**Status:** ACCEPTED

Maintain explicit alignment:
- C1 / RQ1 / Fig. 2 — surrogate dependence;
- C2+C3 / RQ3 / Fig. 1 + Fig. 3 + Table II — complementary geometry and adaptive selection;
- RQ2 / Table I — comparative operating context;
- C4 / RQ4 / Fig. 4 + Table II — operating cost and residual risk.

Do not force one contribution bullet per RQ if that creates artificial symmetry.

---

## AR-15 — Reproducibility / GitHub handling
**Priority:** P1/P2  
**Status:** LOCKED / CLOSED — SMALL SURFACE

User preference:
make code/data public but avoid an internal-provenance-heavy section.

Locked resolution:
- one concise **Data and Code Availability** paragraph at the end of Discussion, immediately before Conclusion;
- include the public code/PADataset repository and public dataset location when finalized;
- prefer a persistent dataset DOI/formal citation if available at submission time;
- no CSV/JSON/SHA/run-ID/checkpoint provenance in manuscript prose;
- no reproducibility contribution bullet;
- exact URLs/citations remain open only until the public package is finalized.

---

## AR-16 — Conclusion must return to CWoS operational significance
**Priority:** P1  
**Status:** LOCKED / CLOSED

Locked resolution:
Conclusion reconnects target-blind unknown handling, preservation of known evidence, and geometry-adaptive robustness to time-sensitive downstream cyber/EMS reasoning under the AR-01 CWoS boundary. It does not claim end-to-end CWoS creation or autonomous command.

---

## AR-17 — Discussion wording
**Priority:** P2  
**Status:** LOCKED / CLOSED

Avoid awkward repeated-root phrase such as “dependence as a dependability issue.”

Locked job:
explain **why surrogate dependence threatens reliable open-world operation**. Exact prose remains a drafting decision; avoid repeated-root phrasing such as “dependence as a dependability issue.”

---

## AR-18 — Deadline / experiment-freeze discipline
**Priority:** P0 PROCESS  
**Status:** FROZEN

Initial draft deadline: approximately four days.

Policy:
- no new experiments before initial draft unless a genuine fatal evidence gap is discovered;
- optional experiment ideas go to advisor-gated queue;
- prefer existing frozen evidence and conceptual clarification;
- after initial draft, present optional additions to advisor with cost/benefit.

---

# Reconciliation order

Recommended order:

1. **AR-01** — CWoS operational framing;
2. **AR-02** — conference-extension submission context/delta;
3. **AR-04** — Section II before Related Work rationale;
4. **AR-05** — clustering/K-means literature gap;
5. **AR-06 + AR-07** — KR/backbone error and deployment-information boundary;
6. **AR-08** — optional edge-compute experiment decision;
7. **AR-09–AR-13** — figure system during figure review;
8. **AR-15** — data/code availability;
9. page-budget check after first complete draft.

This ordering protects the frozen architecture from being rewritten wholesale while still allowing evidence-backed amendments.
