# 13 — TDSC Publication Vocabulary Freeze Candidate

Status: **FROZEN PUBLICATION VOCABULARY — USER APPROVED 2026-12-03**

Authority:
- Dec. 2 manual critique, weighted by `12_USER_REVIEW_CROSSWALK.md`;
- exact replication semantics;
- current verified Methodology / Experimental Design semantics;
- TDSC technical and composition exemplar syntheses.

Purpose:
freeze the **reader-facing scientific vocabulary** before article architecture, figures, or prose are rebuilt.

This document distinguishes:
- **FROZEN** — semantics and wording are sufficiently clear to use now;
- **RECOMMENDED** — preferred wording, pending user approval;
- **RETIRED** — must not shape the publication;
- **INTERNAL ONLY** — may remain in code/provenance but not reader-facing prose.

The controlling rule is:

> one scientific concept → one stable public name.

---

# 0. Article-level vocabulary thesis

Vocabulary is not being repaired only for readability. The terminology must expose the article's central scientific advancement over the original DQNGuard study.

The publication-facing paradigm is:

**fixed-surrogate DQNGuard**
→ **surrogate-dependence problem**
→ **two complementary novelty geometries**
→ **target-blind geometry-adaptive surrogate selection**.

The two novelty views are:

1. **confidence-space geometry** — candidate surrogates are evaluated through changes in classifier confidence structure;
2. **feature-space geometry** — candidate surrogates are evaluated through separation in the learned embedding structure.

The final method uses these as complementary experts rather than historical Rules B/C.

This is the article's primary methodological innovation and must control the terminology used in headings, contribution statements, figures, equations, Results, and Discussion.

A/B/C labels may survive only as internal provenance aliases. They must not define the scientific paradigm presented to readers.

---

# 1. Highest-priority vocabulary doctrine

The publication must sound like a scientific article, not an experiment-control system.

Reader-facing language should describe:

- the RF behavior;
- the open-set role;
- the geometric evidence;
- the selector decision;
- the operating cost;
- the residual risk.

It should not expose:

- internal IDs;
- rule letters inherited from experiment history;
- run/seed shorthand;
- code variables;
- JSON/CSV/provenance vocabulary;
- venue-history adjectives.

Vocabulary is allowed to reshape the architecture.
Architecture is **not** allowed to force old vocabulary back into the paper.

---

# 2. Preliminary-action names

| Internal | Public term | Status |
|---|---|---|
| PA1 | **Scan** | FROZEN |
| PA2 | **Burst** | FROZEN |
| PA3 | **Sustain** | FROZEN |
| PA4 | **Hop** | FROZEN |
| PA8 | **Replay** | FROZEN |

Rules:
- no mixed forms such as “Burst/PA2” or “Hop/PA4” in main text;
- numeric IDs may appear only in a reproducibility dictionary if ever necessary.

---

# 3. Open-set roles

## **target unknown**
**Status: FROZEN**

Definition:
the behavior withheld as the true unseen class for evaluation.

Required property:
its samples, labels, and held-out performance outcomes are unavailable to surrogate selection.

Do not alternate routinely with:
- target-open;
- true target;
- held-out target class;
unless grammar requires a one-off descriptive phrase.

---

## **surrogate behavior**
**Status: FROZEN**

Definition:
a non-target behavior used as proxy open-set evidence for DQNGuard.

First definition may say:
“surrogate behavior (proxy open-set behavior).”

After definition, use **surrogate behavior**.

Avoid:
- surrogate-open class as the default noun;
- proxy class;
- calibration-open class.

---

## **candidate surrogate**
**Status: FROZEN**

Definition:
one of the four non-target behaviors eligible to serve as the surrogate for a fixed target unknown.

Use when discussing selection among alternatives.

---

## **known behaviors / known classes**
**Status: FROZEN**

Use:
- **known behaviors** in conceptual prose;
- **known classes** where classifier taxonomy is specifically intended.

Do not treat the two as stylistic synonyms inside the same sentence.

---

# 4. Information-boundary vocabulary

## **target-blind surrogate selection**
**Status: FROZEN**

Meaning:
surrogate selection performed without access to samples, labels, or outcomes from the target unknown.

This is the preferred scientific phrase for the new selection problem.

Avoid:
- target-open firewall;
- blind target selection;
- target-free, unless a later sentence needs a descriptive synonym.

---

## **target quarantine**
**Status: RECOMMENDED**

Meaning:
the procedural exclusion of the target unknown from training, selection, and threshold fitting until evaluation.

Use sparingly as a compact noun after the full target-blind condition has been defined.

Do not rely on “quarantine” alone to explain the information boundary.

---

# 5. Confidence-space geometry

The current implementation combines:
- top-1 confidence decrease;
- top-two confidence-gap decrease;
- predictive entropy increase;
standardized across candidate surrogates.

## **confidence-space geometry**
**Status: FROZEN — central scientific paradigm**

Meaning:
the classifier-output view of candidate-surrogate novelty: how surrogate evidence changes top-class confidence, confidence separation, and predictive uncertainty relative to known-like behavior.

This is the primary conceptual name. The scalar below is one measurement of this geometry.

### **confidence-geometry shift score**
**Status: FROZEN supporting term**

Definition:
a standardized composite score measuring how strongly one candidate surrogate shifts the classifier's confidence structure away from known-like behavior.

Why this name:
- “confidence-space” matches the user's preferred conceptual framing;
- “shift” describes what the score measures;
- avoids the vague phrase “confidence geometry score”;
- avoids code identity.

Retire from publication:
- Rule B;
- `confidence_geometry_score`;
- confidence-geometry shift score, if the user prefers the clearer “confidence-space” form.

---

### **confidence-geometry selector**
**Status: RECOMMENDED supporting term**

Definition:
selects the candidate surrogate with the largest confidence-space shift score.

This is preferred over:
- confidence-geometry selector;
- Rule B;
- confidence selector.

Reason:
the phrase directly names the evidence domain and the decision role.

---

# 6. Feature-space geometry

The current feature-space evidence is based on the median centroid margin of surrogate calibration samples relative to known-class embedding geometry.

## **feature-space geometry**
**Status: FROZEN — central scientific paradigm**

Meaning:
the learned-representation view of candidate-surrogate novelty: how surrogate evidence separates from the known embedding structure.

This is the primary conceptual name. The margin below is one measurement of this geometry.

### **feature-geometry separation margin**
**Status: RECOMMENDED supporting term**

Definition:
the median centroid-based margin describing how strongly a candidate surrogate separates from the known embedding geometry.

Why this name:
- “feature-space” matches the conceptual framing;
- “separation” explains the meaning;
- “margin” preserves the actual statistic.

Alternative if brevity is preferred:
**feature-space margin**.

Retire from publication:
- Rule C;
- `sur_centroid_margin_median`;
- centroid selector;
- feature-geometry margin, if a plainer term is preferred.

---

### **feature-geometry selector**
**Status: RECOMMENDED supporting term**

Definition:
selects the candidate surrogate with the largest feature-space separation margin.

Preferred over:
- feature-geometry selector;
- Rule C.

---

# 7. Adaptive selector vocabulary

The selector compares the top two **confidence-space shift scores**.

## **confidence-space nomination margin**
**Status: RECOMMENDED**

Definition:
difference between the largest and second-largest confidence-space shift scores among the four candidate surrogates.

Why this name:
- “nomination margin” makes clear that the quantity measures how decisively the confidence-space selector favors its top candidate;
- avoids confusion with classifier class-confidence margin;
- avoids the opaque B-margin label.

Retire:
- B-margin;
- Rule-B margin;
- confidence-geometry margin;
- `Frozen_BC_margin_gate_v1`.

---

## **geometry-adaptive surrogate selector**
**Status: FROZEN / CENTRAL CONTRIBUTION**

Definition:
uses the confidence-space nomination margin to choose between:
- the confidence-space selector;
- the feature-space selector.

Frozen evaluated direction:
- below the fitted threshold → confidence-space nomination;
- at or above the fitted threshold → feature-space nomination.

This is the preferred name for the main new selector.

Possible shortened form after first definition:
**geometry-adaptive selector**.

Do not introduce an acronym unless repeated use proves genuinely cumbersome.

---

# 8. Baseline formerly called Rule A

Exact behavior:
for each candidate surrogate, measure the fraction of its calibration samples rejected as unknown at the known-calibrated threshold; select the candidate with the highest recall.

## **surrogate-recall baseline**
**Status: FROZEN**

Why:
- describes the actual measured quantity;
- makes clear this is a baseline;
- avoids letting “Rule A” control the method taxonomy.

Do not give this baseline equal conceptual status with the two geometry experts unless the final evidence architecture requires it.

Retire:
- Rule A as the publication-facing name;
- calibration-open recall rule.

---

# 9. Known-rejection terminology

## **known-rejection budget**
**Status: FROZEN**

Meaning:
the calibration target controlling rejection of known samples.

Preferred prose:
“a 5% known-rejection budget.”

---

## **known rejection**
**Short form: KR**
**Status: FROZEN**

Meaning:
the realized fraction of held-out known samples rejected as unknown.

Important:
the budget is a calibration target;
KR is an observed held-out metric.

Do not imply that a 5% budget guarantees exactly 5% held-out KR.

Retire:
- known-budgeted;
- known-only budget;
- known-reject rate as a display label.

---

# 10. Primary metrics

| Concept | Public name | Short form | Status |
|---|---|---|---|
| unknown-class detection F1 | **Unknown F1** | **U-F1** | FROZEN |
| realized known-sample rejection | **Known rejection** | **KR** | FROZEN |
| joint open-set macro average | **OSR macro-F1** | **OSR macro-F1** | FROZEN |

Rules:
- prefer full names in prose and tables when space permits;
- Unknown F1 should remain near Known rejection when interpretation could otherwise be misleading;
- never shorten OSR macro-F1 to “OSR F1.”

---

# 11. Replication vocabulary

Exact semantics are frozen:

- five data partitions with the backbone training seed fixed;
- one additional retraining of the reference partition with a different backbone training seed;
- DQNGuard evaluator seed fixed.

## Aggregate wording

Preferred:
**six robustness replications**

Status: **FROZEN**

Preferred explanation:
> Five replications vary the train/validation/test partition while holding the backbone training seed fixed; a sixth retains the reference partition and changes the backbone training seed.

Avoid:
- six-rep;
- six seeds;
- six initialization seeds;
- full partition × training-seed factorial.

---

## Individual labels

| Internal | Public label | Status |
|---|---|---|
| p0t0 | **Reference** | FROZEN |
| p1t0 | **Partition 1** | FROZEN |
| p2t0 | **Partition 2** | FROZEN |
| p3t0 | **Partition 3** | FROZEN |
| p4t0 | **Partition 4** | FROZEN |
| p0t1 | **Training-seed replication** | FROZEN |

Do not call the sixth case “initialization seed” alone because the training seed also controls stochastic training and DataLoader behavior.

---

# 12. Selector-evaluation unit

Internal phrases:
- target×rep group;
- decision group;
- selection case.

## **target–replication condition**
**Status: FROZEN**

Definition:
one target behavior under one robustness replication, containing four candidate surrogate choices.

This is preferred when a compact noun is necessary.

Usually, prose should be explicit:
> “for each target behavior under each robustness replication…”

Avoid “decision group.”

---

# 13. Retrospective diagnostic bounds

These quantities use outcomes unavailable to deployable selection.

Two concepts exist:

1. retrospective best of the two geometry experts;
2. retrospective best surrogate among all four candidates.

## Recommended clean scientific names

### **ideal geometry selector**
**Status: FROZEN**

Meaning:
after outcomes are observed, chooses whichever of the confidence-space or feature-space selectors achieved the higher Unknown F1.

Advantages:
- removes B/C legacy;
- reads naturally beside geometry-adaptive selector.

Prior user-preferred alternative:
**ideal B/C selector**.

---

### **ideal all-surrogate selector**
**Status: FROZEN**

Meaning:
after outcomes are observed, chooses the highest-Unknown-F1 candidate among all four surrogates.

At first use:
explicitly call both **retrospective, non-deployable diagnostic upper bounds**.

Retire:
- meta-oracle;
- full four-surrogate oracle;
- retrospective best geometry selector, if the cleaner ideal terminology is approved.

---

# 14. DQN-IDS-derived comparator

The comparison head adapts the confidence-state DQN formulation of Tiwari et al. to the common RF evidence used here.

## **RF-adapted DQN-IDS decision head**
**Status: FROZEN for first definition**

Subsequent compact label:
**RF-adapted DQN-IDS**

Status: **FROZEN**

Required qualification:
this is an adaptation of the confidence-based decision component, not a literal reproduction of the original IIoT deployment.

Retire:
- DQN-IDS-style;
- RF-adapted DQN-IDS-style.

---

# 15. Prior/current study vocabulary

| Referent | Preferred term | Status |
|---|---|---|
| prior publication | **original DQNGuard study** | FROZEN |
| old fixed surrogate result | **original fixed-Scan evaluation** | FROZEN |
| old pairwise matrix | **original Target–Surrogate Matrix** | RECOMMENDED |
| present repeated study | **present robustness study** | RECOMMENDED |
| current article | **this article** / **present study** | FROZEN |

Avoid as scientific adjectives:
- conference evidence;
- journal evidence;
- journal method;
- journal problem;
- journal result;
- journal-specific.

Venue language is allowed only when publication history itself is the subject.

---

# 16. DQNGuard RF representation vocabulary

## **OTA RF window**
Status: FROZEN

Current paper-facing facts:
- 32 ms;
- 12.5 MS/s;
- 400,000 complex I/Q samples.

---

## **eight-channel multi-domain representation**
Status: RECOMMENDED

Composed from:
- raw I/Q;
- FFT real/imaginary;
- DCT of I/Q;
- polar magnitude/phase.

---

## **feature sequence length of 16,384**
Status: FROZEN

Use as current paper truth.

The inherited 8,192 value is historical provenance only and should not be introduced into main prose unless a specific historical comparison requires it.

---

## **256-dimensional learned embedding**
Status: FROZEN

Use when defining feature-space evidence.

---

# 17. Reproducibility vocabulary

Reader-facing:
- public repository;
- PADataset;
- data/code availability;
- figure/table regeneration instructions;
- supplementary material, if applicable.

Internal only:
- CSV/JSON evidence;
- artifact manifest;
- SHA;
- run ID;
- receipt;
- cache key;
- checkpoint filename.

The paper should never ask the reader to understand provenance machinery in order to understand the science.

---

# 18. Banned reader-facing strings

Main manuscript audit should normally return zero hits for:

- PA1
- PA2
- PA3
- PA4
- PA8
- p0t0
- p1t0
- p2t0
- p3t0
- p4t0
- p0t1
- six-rep
- target×rep
- decision group
- Rule A
- Rule B
- Rule C
- B-margin
- confidence_geometry_score
- sur_centroid_margin_median
- Frozen_BC_margin_gate_v1
- DQN-IDS-style
- RF-adapted DQN-IDS-style
- meta-oracle
- B/C meta-oracle
- full four-surrogate oracle
- known-budgeted
- journal evidence
- journal method
- journal problem
- journal performance
- conference evidence

A banned term may appear in internal documentation or a reproducibility mapping, not as the main publication vocabulary.

---

# 19. Three terminology decisions requiring user approval

Most vocabulary can be frozen without ambiguity.

The remaining high-value choices are:

## Decision A — geometry paradigm

**RESOLVED by user clarification.**

Primary article concepts:
- **confidence-space geometry**
- **feature-space geometry**
- **geometry-adaptive surrogate selection**

These are the central scientific paradigm and should recur in the Introduction, Methodology, figures, Results, Discussion, and Conclusion.

Supporting scalar/selector names may use concise forms such as:
- confidence-geometry shift score;
- confidence-geometry selector;
- feature-geometry separation margin;
- feature-geometry selector;
- confidence-geometry nomination margin.

The supporting names must remain subordinate to the two geometry concepts rather than becoming a new project taxonomy.

---

## Decision B — retrospective best-of-two name

**RESOLVED / FROZEN:** **ideal geometry selector**.

The prior **ideal B/C selector** wording is retired from the public vocabulary because B/C is no longer the article-facing paradigm.

---

## Decision C — replication aggregate phrase

**RESOLVED / FROZEN:** use **six replications** in ordinary prose and **six robustness replications** when the experimental role needs emphasis.

---


---

# 19A. Frozen legacy-to-public mapping

| Legacy / internal name | Frozen reader-facing name |
|---|---|
| Rule A | **surrogate-recall baseline** |
| Rule B | **confidence-geometry selector** |
| Rule C | **feature-geometry selector** |
| `confidence_geometry_score` | **confidence-geometry shift score** |
| `sur_centroid_margin_median` | **feature-geometry separation margin** |
| B-margin / Rule-B margin | **confidence-space nomination margin** |
| B/C gate / `Frozen_BC_margin_gate_v1` | **geometry-adaptive surrogate selector** |
| B/C meta-oracle / `BC_retrospective_meta_oracle` | **ideal geometry selector** |
| Full oracle / `Full_four_surrogate_oracle` | **ideal all-surrogate selector** |
| DQN-IDS-style | **RF-adapted DQN-IDS** |

The two primary conceptual objects remain:
- **confidence-space geometry**;
- **feature-space geometry**.

The scalar and selector names above are supporting vocabulary for those two geometries.

# 20. Vocabulary-first architecture rule

Decisions A–C are resolved. Article architecture may now begin.

From this frozen vocabulary onward:
- section headings;
- RQ wording;
- figure labels;
- table labels;
- captions;
- method names;
- Discussion language
must all use this dictionary.

No architecture element may reintroduce old project labels merely because the old manuscript used them.
