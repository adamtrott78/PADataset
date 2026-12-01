# Journal manuscript adaptation plan

> **Status note:** Phase 10 synthesis and Phase 11 blueprint are complete. For section order, page budget, RQ structure, visual placement, conference-extension disclosure, and limitations, `MANUSCRIPT_BLUEPRINT.md` now governs this plan.

## Principle

Do not rewrite the MILCOM paper from scratch.

Use the MILCOM manuscript as a verified technical/compositional starting point, then expand only where the new evidence changes the scientific story.

The journal extension is expected to have substantially more space than MILCOM, but the exact venue/page policy remains provisional until the venue is finalized.

## Section adaptation

### Abstract

Rewrite after figures/tables are frozen.

New arc:
fixed-surrogate DQNGuard success -> surrogate-transfer risk -> six-rep Target--Surrogate study -> target-blind B/C gate -> robustness/tail-suppression result.

### 1. Introduction

Retain much of the operational motivation and PA/open-world framing.

Add:
- surrogate choice as an unresolved deployment/calibration problem;
- robustness across target/surrogate identity and seeds;
- contribution statement for the target-blind gate and catastrophic-tail suppression.

### 2. Related Work

Retain core OSR/OOD, VarMax, DQN-IDS, RF/Cyber-EMS lineage.

Targeted additions only where needed for:
- robustness/generalization;
- calibration/model selection under domain shift;
- mixture/expert selection if a suitable close reference is found.

Do not perform a broad literature rewrite solely because the venue is longer.

### 3. Methodology

Retain:
- PA definition;
- multi-domain encoder;
- backbone outputs;
- baseline OSR heads;
- DQNGuard stages;
- known-only budget semantics.

Add new subsection:
**Target-blind surrogate selection and B/C expert gate**.

Explain:
- four candidate surrogates per target;
- Rules A/B/C;
- Rule B and Rule C as complementary experts;
- `B_margin`;
- outer leave-one-target-out threshold fitting;
- target leakage firewall.

### 4. Experimental Design

Expand substantially.

Include:
- full 20 ordered target-surrogate cells;
- six replication settings;
- 120 directional cases;
- three methods;
- selector evaluation protocol;
- random expectation, diagnostic meta-oracles;
- outer leave-one-target-out cross-fitting;
- metrics and uncertainty;
- exact evidence/provenance boundary.

### 5. Results

Build around Figures 1–8 and Tables T1–T4.

Narrative order:
1. surrogate dependence in DQNGuard;
2. method-level robustness comparison;
3. why individual selectors are insufficient;
4. B/C complementarity;
5. frozen gate performance;
6. catastrophic-tail suppression and residual misses;
7. oracle-gap interpretation.

### 6. Discussion

Expand over MILCOM.

Discuss:
- why surrogate identity matters;
- why seed expansion shows structural rather than purely random instability;
- why direct VarMax-style common-threshold competition is not mechanically transferable to surrogate-specific DQNGuard scorers;
- why the B/C gate is an expert-selection adaptation of the surrogate-all philosophy;
- limitations: five PA taxonomy, one dataset/capture lineage, residual Hop miss, diagnostic oracles;
- deployment implications and calibration boundaries.

### 7. Conclusion

Update only after the results/discussion stabilize.

### Future Work

Include:
- generated/synthetic surrogate unknowns;
- learned pseudo-unknown generation;
- multiple simultaneous unknown classes;
- broader datasets/capture conditions/protocols;
- potential learned expert gates once a larger number of independent targets/groups exists.

These are not required experiments for the present manuscript.

## MTH602 / journal unification

The MTH602 final report is **not** a separate course-only report. It is the actual IEEE-style journal manuscript draft built from this plan.

Working target:
- approximately 10–12 IEEE-style pages for the first complete MTH602/journal draft;
- remain under the course 20-page maximum unless absolutely necessary;
- do not treat 12 pages as an official IoT-J hard limit.

The MTH602 presentation should be derived from the same manuscript narrative and exact generated figures/tables. Do not create a second scientific storyline.

## Composition gate before drafting

Broad manuscript drafting must wait until:
1. the six priority journal exemplars have been ingested as exact PDF + per-page PNG + Mathpix MMD;
2. individual exemplar cards are complete;
3. `reference_notes/JOURNAL_COMPOSITION_HEURISTICS.md` has synthesized the transferable lessons;
4. a manuscript blueprint/page architecture has been written.

Authoritative production sequence:
- `PAPER_PRODUCTION_CHECKLIST.md`
