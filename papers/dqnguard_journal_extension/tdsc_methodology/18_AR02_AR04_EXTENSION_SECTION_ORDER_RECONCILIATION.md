# 18 — AR-02 / AR-04 Reconciliation Candidate: Extension Delta and Related-Work Placement

Status: **LOCKED / CLOSED — USER APPROVED 2026-12-04**

This note reconciles:
- AR-02 — prior MILCOM paper supplied with the TDSC submission;
- AR-04 — whether Background + Surrogate-Selection Problem should precede Related Work.

No architecture amendment is applied until user approval.

---

# 1. AR-02 — What the attached MILCOM paper actually changes

IEEE Computer Society policy requires:
- citation of the prior paper;
- copies of related prior work as supporting documentation;
- a brief description of how the new submission differs;
- substantively novel or different contributions beyond the prior publication.

A current TDSC special-issue CFP uses an approximate 30% new-material criterion, but the general IEEE Computer Society author policy does **not** state a universal numeric threshold for regular TDSC submissions. Therefore the article should not be architected around a generic “30% rule.”

The scientific standard we should design for is stronger:
**a reviewer should be able to identify the new technical territory without counting pages or experiments.**

## Direct extension-exemplar evidence

### SMILE → TDSC

Pattern:
conference mechanism
→ exposed deployment limitation
→ Hyper-SMILE
→ new trust/security boundary
→ new evaluation regime
→ comparative deployment trade-off.

The archival article retains the inherited conceptual backbone instead of pretending it is new.

### Perception-Aware → TDSC

Pattern:
conference insight/mechanism
→ explicit computational/method limitation
→ differentiable SNN perception model
→ CEMF-PA multi-feature attack
→ implemented defense
→ new evaluation territory.

The TDSC article keeps substantial inherited foundation because the new contribution depends on it.

## DQNGuard consequence

The attached MILCOM paper changes the review context:
the editor/reviewer can directly compare the two papers.

It does **not** justify:
- assuming the reviewer remembers the MILCOM architecture;
- deleting inherited definitions needed for comprehension;
- reducing the article to only new equations/results.

It **does** require:
- explicit citation of original DQNGuard at first use;
- one concise predecessor→limitation→present-response passage in the Introduction;
- contribution bullets that correspond to visible new technical/evaluation territory;
- clear new method and Results surfaces;
- a separate detailed difference statement for submission/cover-letter documentation.

Recommended manuscript delta statement, conceptually:

**original DQNGuard**
→ established budgeted open-world RF preliminary-action detection and exposed target-dependent surrogate behavior;

**present article**
→ replicates and characterizes that dependence;
→ formalizes target-blind surrogate selection;
→ introduces complementary confidence-space and feature-space geometry;
→ introduces geometry-adaptive selection with leakage-safe cross-target fitting;
→ evaluates operating cost and residual selector risk.

Do **not** use a study-evolution table merely to prove novelty.

---

# 2. AR-04 — What the exemplar evidence actually says about section order

The technical synthesis explicitly concluded:
**Related Work placement is not a fixed TDSC convention.**

Observed TDSC patterns:
- Perception-Aware: Introduction → Related Work → Background and Design Motivation;
- RearView: Introduction → Related Work → Threat Model and Design Goals → Method;
- KARMA: Introduction → Related Work → Overview/Method;
- CARD: early Related Work;
- vCNN: Introduction with Main Idea → Related Work → Preliminaries;
- IS-WARS: Related Work later;
- SMILE: Related Work later.

Therefore:
**“Background before Related Work” is not supported as a general TDSC rule.**

## What originally motivated the baseline order

The original proposed order:
Introduction
→ Background and Surrogate-Selection Problem
→ Related Work
→ Method

came from two valid principles:

### CW-S6 — order by epistemic dependency

The reader should learn concepts in the order needed to understand the next claim.

### Invisible Finger / system-background pattern

System/signal background can precede the security boundary when the boundary would otherwise be unintelligible.

Applied to DQNGuard, this suggested defining:
- target unknown;
- candidate surrogate;
- fixed-surrogate dependence;
- target-blind information access

before asking the reader to interpret literature through those distinctions.

That reasoning was defensible, but it is not the only way to satisfy the dependency.

---

# 3. Why the ordering should now change

The revised Introduction already has enough work assigned to it to establish:
- CWoS operational motivation;
- DQNGuard's sensing/triage role;
- original DQNGuard result;
- fixed-surrogate dependence;
- why target-blind selection is necessary;
- confidence-space + feature-space geometry as the conceptual response;
- contribution/RQ contract.

Therefore the reader can enter Related Work already knowing:
**what problem this article solves and what kind of solution it proposes.**

That is exactly the vCNN “Main Idea before Related Work” pattern:
the conceptual shape is established before literature positioning, while detailed prerequisites come later.

It also aligns directly with the closest conference→TDSC extension exemplar:

**Perception-Aware**
Introduction
→ Related Work
→ Background and Design Motivation
→ inherited foundation
→ new extension method.

---

# 4. Recommended revised architecture

## I. Introduction

Must define enough to make Related Work interpretable:
- CWoS / cyber-EMS significance;
- closed-set open-world failure;
- original DQNGuard;
- surrogate-dependence problem;
- target-blind selection constraint;
- two complementary geometry views;
- extension delta;
- contributions;
- RQs.

Do not front-load detailed architecture/equations.

## II. Related Work

Organize around the problem the reader now understands:
1. open-set / uncertainty / confidence-based novelty;
2. learned open-set decision mechanisms;
3. RF open-set / multi-domain sensing;
4. clustering / feature-geometry alternatives if AR-05 supports it;
5. original DQNGuard relation where needed.

The section should function as a **deficiency/positioning map**, not a literature inventory.

## III. Background and Surrogate-Selection Problem

Now provide the self-contained technical foundation:
- OTA RF window and eight-channel representation;
- inherited DQNGuard backbone / open-set decision role;
- known behavior, target unknown, surrogate behavior, candidate surrogate;
- known-rejection budget;
- original fixed-surrogate configuration;
- formal target-blind information boundary;
- pre-deployment configuration versus live inference;
- exact surrogate-selection problem statement.

This section remains separate from Related Work, preserving the user's approved architectural distinction.

## IV. Target-Blind Geometry-Adaptive Surrogate Selection

Unchanged.

---

# 5. Why this is stronger than the original order

It satisfies all relevant heuristics simultaneously:

**CW-S1 / problem funnel**
The Introduction earns the technical problem first.

**CW-S3 / conceptual model before detail**
The reader sees the two-geometry solution concept before formalism.

**CW-S6 / epistemic dependency**
Related Work is now interpretable because the Intro has already established the problem; detailed inherited machinery is deferred until it is needed by the method.

**TDSC-H10 / self-contained reading**
Section III still re-explains enough MILCOM-era DQNGuard to stand alone.

**TDSC-H11 / named new technical objects**
The new geometry-adaptive objects occupy visible Section IV territory.

**K2 reader independence**
The attached MILCOM paper is comparison evidence, not prerequisite reading.

**K3 extension boundary**
The Introduction explicitly states predecessor contribution → unresolved problem → present technical response.

---

# 6. AR-02 recommended disposition

**LOCKED / CLOSED**

The manuscript remains self-contained.
The predecessor is cited and its limitation/new response are explicit in the Introduction.
Detailed paper-to-paper differences live in submission documentation rather than a manuscript history table.

---

# 7. AR-04 recommended disposition

**LOCKED / CLOSED — BASELINE AMENDED**

Change:

I. Introduction  
II. Background and Surrogate-Selection Problem  
III. Related Work  
IV. Method

to:

I. Introduction  
II. Related Work  
III. Background and Surrogate-Selection Problem  
IV. Method

The key idea is preserved:
**the problem is established before Related Work**—but it is established in the **Introduction**, not by forcing a dedicated Background section ahead of the literature.

This is better supported by the TDSC exemplar set and preserves the user's preference that Background/Problem remain distinct from Related Work.


---

# 8. Final disposition

User explicitly approved both reconciliation items.

## AR-02 — LOCKED

The original MILCOM DQNGuard paper is treated as:
- required prior-work comparison material for submission;
- explicitly cited scientific lineage;
- **not** prerequisite reading.

The TDSC article remains self-contained and makes the predecessor → unresolved problem → present response visible in the Introduction. Detailed paper-to-paper differences remain a submission-documentation responsibility rather than a manuscript history table.

## AR-04 — LOCKED

Frozen top-level sequence:

I. Introduction  
II. Related Work  
III. Background and Surrogate-Selection Problem  
IV. Target-Blind Geometry-Adaptive Surrogate Selection  
V. Experimental Design  
VI. Results  
VII. Discussion  
VIII. Conclusion

The Introduction establishes the scientific problem and conceptual response before Related Work. Section III then supplies the detailed inherited machinery, information boundary, lifecycle, and formal surrogate-selection problem needed by Section IV.
