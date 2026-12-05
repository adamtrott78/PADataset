# DQNGuard Journal Manuscript Blueprint

## Status

**Phase 11 — FROZEN WORKING BLUEPRINT**

This blueprint converts the frozen scientific evidence and the completed exemplar synthesis into the exact first-draft architecture for the MTH602 final report / journal manuscript.

It is a working manuscript plan, not a substitute for the evidence map.

Authority order for drafting:

1. PAPER_GROUND_TRUTH.md
2. PAPER_EVIDENCE_MAP.md / DATA_REGISTRY.md
3. reference_notes/JOURNAL_COMPOSITION_HEURISTICS.md
4. this blueprint
5. PAPER_PLAN.md / FIGURE_PLAN.md
6. inherited MILCOM prose only where still scientifically unchanged

---

# 1. Working article title

## Frozen working title

**DQNGuard: Robust Target-Blind Surrogate Selection for Open-World RF Preliminary-Action Detection**

Reasoning:

- retains the established DQNGuard identity;
- names the actual archival novelty: robust target-blind surrogate selection;
- preserves the original open-world RF preliminary-action task;
- avoids claiming universal robustness or solved open-set recognition.

The final venue submission title may change after the complete draft is rendered, but drafting should use this title unless a later title review finds a concrete clarity problem.

---

# 2. Core journal narrative

Freeze the article around these four sentences:

1. The prior MILCOM DQNGuard study established strong open-world RF preliminary-action detection under a fixed surrogate-open calibration choice, but it did not establish that performance was stable to the identity of that surrogate.
2. A complete 20-direction target-surrogate study across six replications reveals that surrogate identity is a major and structured source of transfer risk rather than a minor seed effect.
3. Target-blind Rules B and C capture complementary surrogate evidence, and a leakage-safe outer-cross-fitted B-margin gate combines them to reach 0.9104 U-F1 with 0.0562 known rejection and 0.9039 OSR macro-F1 while suppressing the catastrophic Rule-C tail.
4. The journal contribution is therefore a robustness and selection characterization—not a universal solution—with explicit residual Hop/PA4 failure, diagnostic-oracle boundaries, and five-PA / one-dataset scope limits.

Every major section must advance one of these four sentences.

---

# 3. Conference-to-journal disclosure

## Required placement

End of the first half of the Introduction, before the new contribution list.

## Frozen disclosure content

Use wording equivalent in substance to:

> An earlier version of DQNGuard was presented at MILCOM 2026 and established the feasibility of the fixed-surrogate open-world RF preliminary-action detector. The present journal extension addresses a different question: whether that result remains reliable across surrogate identity, target identity, and replication, and whether surrogate selection can be performed using target-blind evidence without observing the held-out unknown.

Then state explicitly that the new 120-direction evidence partition is not a direct repetition of the historical fixed-surrogate comparison.

Do not imply that the historical and expanded experiments are identical.

---

# 4. Frozen contribution list

The Introduction should present approximately six archival contributions.

## C1 — Complete surrogate-transfer robustness characterization

Evaluate every ordered target-surrogate pairing over five PA identities:

- 20 ordered directions;
- six replications per direction;
- 120 directional cases.

Use this to establish that surrogate identity materially changes DQNGuard transfer.

## C2 — Robustness comparison across three decision-head families

Compare:

- DQNGuard;
- RF-adapted DQN-IDS-style;
- VarMax.

Report U-F1, KR, and OSR macro-F1 under the expanded evidence partition.

The DQN-IDS-style comparator must be labeled as RF-adapted rather than presented as a literal reproduction.

## C3 — Target-blind surrogate selector study

Evaluate Rules A/B/C over 30 target×rep decision groups and show that target-blind surrogate evidence substantially improves over uniform random selection.

## C4 — Leakage-safe complementary-expert gate

Introduce the B/C expert interpretation:

- Rule B: confidence_geometry_score;
- Rule C: sur_centroid_margin_median;
- B-margin = Rule-B top1 minus top2;
- choose C above the fold-fit threshold, otherwise B.

Fit the scalar threshold with outer leave-one-target-out cross-fitting.

## C5 — Tail-risk and oracle-gap analysis

Show that the gate:

- selects U-F1 = 0.9104 ± 0.1093;
- preserves KR = 0.0562 ± 0.0060;
- reaches OSR macro-F1 = 0.9039 ± 0.0718;
- closes 87.1% of the full four-surrogate oracle gap from random selection;
- demotes Rule C in 7/7 groups where C loses to B by at least 0.10 U-F1;
- still has a residual Hop/PA4 p1t0 miss with regret 0.2947.

## C6 — Auditable claim boundaries and reproducibility

Keep separate:

- historical MILCOM evidence;
- current 120-direction evidence;
- cross-fitted deployable/evaluation decisions;
- diagnostic meta-oracles;
- Future Work such as generated surrogates and multiple simultaneous unknowns.

---

# 5. Frozen research questions

Use exactly four RQs.

## RQ1 — Surrogate sensitivity

**How strongly does surrogate identity affect DQNGuard across target PAs and replications?**

Primary evidence:
- F1;
- seed/cell summaries.

## RQ2 — Method robustness

**How do DQNGuard, RF-adapted DQN-IDS-style, and VarMax behave across the complete transfer matrix when unknown detection is interpreted together with known rejection?**

Primary evidence:
- F2;
- F3;
- T1.

## RQ3 — Target-blind selection

**Can target-blind surrogate evidence improve DQNGuard selection without observing the held-out unknown target?**

Primary evidence:
- F4;
- F5;
- T2;
- cross-fit protocol.

## RQ4 — Residual risk

**Which failure regimes remain after the cross-fitted B/C gate, and what do they imply about deployment and generalization?**

Primary evidence:
- F6;
- F7;
- F8 if retained;
- T3 if retained.

Do not create additional RQs for secondary diagnostics.

---

# 6. Frozen section order

## Abstract

No subsection.

## I. Introduction

Suggested internal paragraph jobs:

1. operational RF / open-world PA problem;
2. DQNGuard sensing/triage role and prior fixed-surrogate feasibility;
3. unresolved surrogate-transfer problem;
4. explicit MILCOM-to-journal extension boundary;
5. archival contribution list;
6. RQ1–RQ4;
7. compact article organization sentence if space permits.

## II. Related Work

Suggested compact organization:

A. RF open-set recognition / unknown rejection  
B. Confidence/VarMax and DQN-style decision heads  
C. Robustness, calibration, and target-blind model/surrogate selection  
D. One synthesis paragraph stating the unresolved gap

Do not exceed ~1 page without a concrete need.

## III. Methodology

A. DQNGuard evidence flow and surrogate-selection problem  
B. Target-blind surrogate rules A/B/C  
C. Complementary B/C experts and B-margin gate  
D. Cross-fitted evaluation rule, deployment-form refit, and diagnostic quantities

## IV. Experimental Design

A. PA taxonomy and target-surrogate construction  
B. 20 directions × six replications × three methods  
C. Selector decision groups and cross-fitting protocol  
D. Metrics: U-F1, KR, OSR macro-F1, regret/rank  
E. Evidence partition and provenance boundary

## V. Results

A. RQ1 — Surrogate-transfer heterogeneity  
B. RQ2 — Method robustness and known-rejection cost  
C. RQ3 — Target-blind selectors and cross-fitted B/C gate  
D. RQ4 — Tail suppression, regret, seed responsiveness, and residual failure

## VI. Discussion and Limitations

A. Why surrogate identity matters  
B. Why B and C are complementary  
C. Leakage/deployment interpretation  
D. Residual failures and evidence limits  
E. Future Work

## VII. Conclusion

One compact synthesis; no new claim.

---

# 7. Working page / column budget

This is a composition target, not an official venue limit.

| Section | Approx. pages | Approx. IEEE two-column columns | Priority |
|---|---:|---:|---|
| Abstract + Introduction | 1.4 | 2.8 | Mandatory |
| Related Work | 0.8 | 1.6 | Compressible |
| Methodology | 1.6 | 3.2 | Mandatory |
| Experimental Design | 1.3 | 2.6 | Mandatory |
| Results | 3.8 | 7.6 | Highest |
| Discussion / Limitations | 1.0 | 2.0 | Mandatory |
| Conclusion | 0.3 | 0.6 | Mandatory |
| References | 1.1–1.4 | 2.2–2.8 | Variable |
| **Working total** | **11.3–11.6** | — | Target |

Page-pressure policy:

1. compress inherited MILCOM architecture;
2. trim Related Work;
3. demote F8/T3/T4;
4. reduce redundant prose around visuals;
5. preserve no-leakage explanation, KR interpretation, tail failure, and Discussion.

Do not cut the Discussion merely to keep an arbitrary 12-page target.

---

# 8. Figure / table architecture

## 8.1 Optional inherited orientation figure

Reuse at most **one** compact MILCOM DQNGuard/evidence-flow figure if it remains scientifically unchanged and materially reduces Methodology prose.

It should show only what the journal reader needs to understand the evidence feeding surrogate selection.

Do not add multiple inherited architecture figures.

## 8.2 Main-text frozen priority

### F1 — DQNGuard target-surrogate U-F1 heatmap

**Section:** V-A / RQ1  
**Width:** double-column  
**Job:** establish the primary phenomenon—surrogate identity changes transfer dramatically.

Reader must know before F1:

- rows = target unknown PA;
- columns = surrogate-open PA;
- diagonal is invalid;
- cells are six-rep mean U-F1;
- same PA name ordering is used everywhere.

### F2 — three-method target-surrogate heatmaps

**Section:** V-B / RQ2  
**Width:** double-column  
**Job:** show that directional robustness structure differs across DQNGuard, DQN-IDS-style, and VarMax.

Reader must know:

- common [0,1] U-F1 scale;
- same target/surrogate ordering;
- all methods evaluated on the current expanded evidence partition.

### F3 — overall 120-direction method comparison

**Section:** V-B / RQ2  
**Width:** single-column if legible  
**Job:** summarize U-F1, KR, and OSR macro-F1 tradeoffs and dispersion.

Reader must know definitions of all three metrics before F3.

### F4 — selector progression

**Section:** V-C / RQ3  
**Width:** single-column  
**Job:** show random -> A/B/C -> gate -> diagnostic oracle progression.

Reader must already know:

- selectors operate over four surrogate candidates;
- meta-oracles are non-deployable diagnostics.

### F5 — B/C gate explanation

**Section:** V-C / RQ3  
**Width:** double-column preferred  
**Job:** explain why B-margin acts as a regime indicator between Rules B and C.

Reader must know:

- x = Rule-B top1-minus-top2 margin;
- y = held-out U-F1(C) minus U-F1(B);
- performance claims use outer cross-fitted thresholds;
- the plotted historical full-data refit threshold is descriptive, not the held-out test threshold.

### F6 — per-target B/C/gate

**Section:** V-D / RQ4  
**Width:** double-column  
**Job:** make Burst/PA2 tail suppression and residual Hop/PA4 weakness visible.

### F7 — selector regret / rank

**Section:** V-D / RQ4  
**Width:** single-column or compact double-column combined panel  
**Job:** quantify typical and worst selector error relative to the diagnostic full-surrogate oracle.

Reader must know the regret definition before F7.

## 8.3 Secondary / page-pressure candidates

### F8 — seed responsiveness / surrogate-choice grid

**Default:** appendix/supplement or secondary main-text figure if page budget survives.

Use when the manuscript needs direct visual evidence that selector choices respond to target/replication rather than random switching.

### T3 — gate per-target summary

**Default:** optional/appendix if F6 communicates the same target-level story.

Retain if exact per-target numbers are difficult to recover from F6.

### T4 — MILCOM versus journal evidence partition

**Default:** optional/appendix.

The evidence-partition distinction is mandatory in prose even if T4 is omitted.

## 8.4 Main-text tables

### T1 — all-120 method summary

**Section:** V-B  
**Job:** exact U-F1/KR/OSR values for DQNGuard, RF-adapted DQN-IDS-style, VarMax.

### T2 — selector summary

**Section:** V-C  
**Job:** exact random/A/B/C/gate/meta-oracle/full-oracle comparison with diagnostic labels.

## 8.5 Visual sequence

Main-text target sequence:

**F1 -> F2/F3/T1 -> F4/T2 -> F5 -> F6 -> F7**

This sequence follows:

**phenomenon -> method comparison -> selector progression -> gate mechanism -> tail behavior -> regret/residual risk.**

Do not sequence visuals by filename alone if final layout forces a different local order; preserve this argumentative order.

---

# 9. Methodology reader-dependency map

Before the selector equations, the reader must understand:

- why a surrogate-open PA exists;
- for a target PA there are four candidate surrogate PAs;
- what data/evidence is available without using the held-out unknown target;
- why better unknown rejection can be invalid if it simply rejects known samples;
- why B and C are alternative target-blind experts.

## Rule A/B/C definitions

Define each first in plain language, then notation.

Do not present all three as unexplained formulas.

## B-margin

Before the equation:

- Rule B has ranked four candidates;
- top1 and top2 are its two highest scores;
- the margin is a confidence-gap signal, not unknown-target performance.

## B/C gate

Before the decision rule:

- Rule B and Rule C can prefer different surrogates;
- C can be valuable but has catastrophic regimes;
- B-margin is used to decide when C is trusted.

## Outer cross-fitting

Before any threshold fitting notation:

- five target identities exist;
- each target contributes six decision groups;
- all six groups of the held-out target are excluded;
- the threshold is fit using the other 24 groups;
- held-out target outcomes are never used to tune its threshold.

## Diagnostic oracles

Define after deployable selectors/gate.

Never use an oracle to explain the method before the deployable decision rule is clear.

---

# 10. Results claim map

## V-A / RQ1 — phenomenon

Primary claim:

> Surrogate identity is a major source of DQNGuard transfer variability.

Evidence:

- F1;
- representative row extremes.

Boundary:

- do not infer universal pair ordering beyond the five-PA evaluated taxonomy.

## V-B / RQ2 — method robustness

Primary claim:

> DQNGuard and VarMax have similar all-direction mean U-F1, but their operating-cost and directional behavior differ; DQN-IDS-style is substantially weaker and has much higher known rejection.

Evidence:

- F2;
- F3;
- T1.

Boundary:

- DQN-IDS-style is RF-adapted;
- current all-120 results are not directly equivalent to historical MILCOM results.

## V-C / RQ3 — selector/gate

Primary claim:

> Target-blind surrogate evidence materially improves over random selection, and B/C complementarity can be exploited by a leakage-safe cross-fitted B-margin gate.

Evidence:

- F4;
- T2;
- F5;
- cross-fit protocol.

Required headline:

- gate U-F1 0.9104;
- KR 0.0562;
- OSR macro-F1 0.9039;
- +0.2129 U-F1 versus random expectation;
- 87.1% oracle-gap closure.

Boundary:

- meta-oracle and full oracle are diagnostic only.

## V-D / RQ4 — tail and residual risk

Primary claim:

> The gate suppresses catastrophic Rule-C regimes but does not eliminate all surrogate-selection error.

Evidence:

- F6;
- F7;
- F8 if retained;
- T3 if retained.

Required tail facts:

- C loses to B by >=0.10 in seven groups;
- gate demotes C in 7/7;
- Burst/PA2 routed B in 6/6;
- Hop/PA4 p0t1 severe C loss demoted;
- residual worst gate miss Hop/PA4 p1t0 regret 0.2947.

Boundary:

- do not describe the gate as universally optimal.

---

# 11. Historical MILCOM placement

## Introduction

Use historical fixed-surrogate DQNGuard only to establish feasibility and motivate the unresolved robustness question.

Do not open the paper with a long replay of MILCOM metrics.

## Experimental Design

State explicitly that:

- the historical fixed-surrogate partition and current all-direction partition are different;
- current journal claims use the 20-direction × six-rep evidence.

If T4 is omitted, this statement remains mandatory prose.

## Discussion

Use MILCOM only to interpret what changed scientifically:

- prior evidence said the approach can work strongly;
- current evidence says reliability depends strongly on surrogate identity;
- the journal contribution characterizes and mitigates that dependence.

---

# 12. Discussion blueprint

Discussion should answer these ten questions.

1. Why is surrogate identity a structural risk rather than harmless seed noise?
2. Why do Rules B and C provide complementary evidence?
3. Why does B-margin plausibly identify when Rule C is safe/useful?
4. Why is the cross-fitted evaluation target-blind?
5. Why is the historical full-data refit rule different from cross-fitted performance evidence?
6. Why do U-F1 gains with KR near 0.056 rule out trivial over-rejection as the explanation?
7. Why is direct common-threshold VarMax intuition not mechanically transferable to surrogate-specific DQNGuard scorers?
8. What does the residual Hop/PA4 miss tell us about the remaining selection problem?
9. Which conclusions are limited by the five-PA / one-dataset/capture evidence?
10. What should be tested next rather than claimed now?

Discussion should cite existing evidence where useful, but should not invent a new experiment.

---

# 13. Frozen limitations list

The first complete draft must explicitly contain all of these.

1. **Five-PA taxonomy:** evidence covers Scan, Burst, Sustain, Hop, Replay only.
2. **One dataset / capture lineage:** no claim of broad protocol/dataset universality.
3. **Candidate-surrogate availability:** the gate assumes a finite candidate surrogate pool is available.
4. **Residual gate failure:** Hop/PA4 p1t0 remains the worst gate miss.
5. **Surrogate dependence not eliminated:** the gate reduces risk; it does not make all surrogates equivalent.
6. **Diagnostic oracle:** retrospective B/C meta-oracle and full four-surrogate oracle are not deployable policies.
7. **Generated surrogates untested:** synthetic/pseudo-unknown generation remains Future Work.
8. **Multiple simultaneous unknowns untested:** present evidence uses one held-out target unknown at a time.
9. **Broader protocols/capture conditions untested:** Future Work only.
10. **Adapted comparator boundary:** RF-adapted DQN-IDS-style is not claimed as a literal reproduction of the original non-RF system.

---

# 14. Drafting order after this blueprint

Broad drafting may begin only after this file is committed.

Recommended order:

1. Methodology additions;
2. Experimental Design;
3. Results RQ1–RQ4;
4. Discussion / Limitations;
5. Related Work;
6. Introduction;
7. Conclusion;
8. Abstract last.

Reason:

- evidence-heavy sections constrain the story;
- front matter should summarize the manuscript that actually exists, not a speculative plan.

---

# 15. First-draft definition of done

The first complete MTH602/journal draft is not done until:

- all frozen contributions are represented;
- all four RQs are answered;
- every headline number traces to tracked evidence;
- KR is visible beside key unknown-detection claims;
- diagnostic oracles are labeled;
- conference/journal evidence partitions are distinct;
- no-target-leakage rule is recoverable without inference;
- residual Hop/PA4 failure is explicit;
- all mandatory limitations are present;
- no generated-surrogate or multi-unknown result is implied;
- figures/tables are introduced by question, not merely cited;
- the rendered PDF is reviewed page by page.
