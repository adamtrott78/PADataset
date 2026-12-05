# Exemplar 04 — Perception-Aware Attack Against Music Copyright Detection: Impacts and Defenses

## Status

**COMPLETE — TECHNICAL, WRITING, SOURCE, AND PAGE-BY-PAGE VISUAL AUDIT COMPLETE**

Primary role:
**A — conference-to-TDSC extension**

Secondary roles:
- C — signal / physical-signal security
- B — robustness / attack-defense tradeoff
- D — security mechanism design

This card compares the published TDSC article against its ACM CCS 2022 predecessor. It is exemplar-specific analysis only. No observation below becomes a final DQNGuard/TDSC heuristic until the full exemplar set is analyzed and synthesized.

---

# 1. Bibliographic identity

## TDSC article

**Title:** Perception-Aware Attack Against Music Copyright Detection: Impacts and Defenses

**Authors:** Rui Duan, Zhe Qu, Shangqing Zhao, Leah Ding, Yao Liu, Zhuo Lu

**Venue:** IEEE Transactions on Dependable and Secure Computing

**Volume / issue:** Vol. 22, No. 3, May/June 2025

**Pages:** 2959–2977

**DOI:** 10.1109/TDSC.2024.3522849

**Published article length:** 19 formatted pages including references and biographies.

## Conference predecessor

**Title:** Perception-Aware Attack: Creating Adversarial Music via Reverse-Engineering Human Perception

**Venue:** ACM CCS 2022

**Pages:** 905–919

**DOI:** 10.1145/3548606.3559350

**Published conference length:** 15 pages.

The TDSC article explicitly cites this conference version as reference [1] and repeatedly identifies which method components go beyond it.

---

# 2. Source verification

## TDSC source

Exact local source identities used for this analysis:

- PDF SHA-256:
  `4144b574f8549eaf602ecf286a16647da8a18eff7c18a3b47c0c7a77732d55b6`
- Mathpix Markdown SHA-256:
  `a07d09241574b7e527994af7c00f39accbbb45c451b0ca6a649a5e059fb14c09`
- page count: 19
- every page rendered to persistent PNG in the private Lambda exemplar corpus
- every TDSC page visually inspected at readable scale
- Mathpix beginning/end and section structure cross-checked against the PDF

## Conference predecessor

Authoritative public source used for the completion pass:

- author-hosted public PDF: `https://cs.ou.edu/~shangqing/res/22ccs/22dqz-ccs.pdf`
- arXiv identity: `2207.13192`
- DOI / CCS identity: `10.1145/3548606.3559350`
- published page range: 905–919
- PDF page count: 15
- all 15 public-PDF pages rendered through the web PDF surface and visually inspected at readable scale
- the public PDF visibly carries the arXiv `2207.13192v1` footer and matches the CCS title/authors/structure
- the previously transferred Lambda corpus independently reported the same predecessor as 15 expected / 15 rendered pages = PASS

The prior Lambda Mathpix Markdown remains a derived convenience only and is **not** a completion gate.

One provenance item remains open: the current web PDF surface exposes rendered pages and extracted text but not the raw PDF byte stream, so an exact SHA-256 of this public PDF cannot be computed truthfully from this execution surface. Do not substitute a text hash, screenshot hash, Git blob SHA, or inferred value for the PDF SHA-256.

---

# 3. Why this exemplar was selected

This is one of the most valuable papers in the entire TDSC exemplar corpus because it gives a directly observable conference-to-journal lineage in a signal-processing security problem.

It answers several questions that matter for DQNGuard:

- How much inherited conference machinery can remain?
- How does a TDSC article show that it is more than a reheated conference paper?
- What kinds of new technical objects justify the extension?
- How much evaluation must change when the new method changes the operating question?
- How should a paper compare the new mechanism against the conference mechanism?
- How much page territory does the new work visibly occupy?
- How are attack effectiveness and a competing quality/cost objective coupled?
- How can a conference limitation become both a new method and a new defense contribution?

The most important answer is that the archival article does **not** hide the predecessor.

It keeps the inherited human-perception study and attack foundation, then visibly builds new technical territory on top of it.

---

# 4. Core security problem

The paper studies adversarial music against a copyright detector.

The security problem has two simultaneous objectives:

1. fool a music classifier/copyright detector;
2. preserve perceptual quality for human listeners.

The paper argues that common mathematical perturbation measures such as Lp norms are weak proxies for human perception.

The attack problem therefore becomes multi-objective:
**attack effectiveness must be interpreted together with human-perceived quality.**

That coupling is structurally important for DQNGuard because it resembles:
**unknown-detection benefit must be interpreted together with known-rejection cost.**

A high attack-success rate obtained with obviously degraded music is not a good attack.
Likewise, high U-F1 obtained by rejecting excessive known samples is not a good open-set operating point.

---

# 5. Conference predecessor: what was already established

The CCS 2022 paper already contributes substantial science.

It includes:

- a human study of perceived deviations between original and perturbed music;
- pitch, rhythm, timbre, and loudness feature analysis;
- a regression model called qDev for estimating human-perceived deviation;
- a perception-aware attack formulation;
- search-space analysis;
- timbre-focused instrumental perturbation;
- dynamic clipping;
- a black-box surrogate for YouTube copyright detection;
- human evaluations and attack evaluations;
- comparisons against prior attack methods;
- discussion of potential defenses.

The predecessor therefore already established the core idea:

**human perception should be inside the adversarial-design objective rather than used only as an after-the-fact evaluation.**

The TDSC article does not claim this inherited idea as new.

---

# 6. Explicit limitation exposed by the conference method

The predecessor's qDev mechanism creates a computational problem.

The best qDev predictor is Random Forest:
- useful for modeling human perception;
- non-differentiable;
- separated from the classifier loss.

The conference attack therefore uses a heuristically narrowed, brute-force search.

It also largely narrows manipulation to **timbre**, attempting to alter fingerprint-relevant harmonics while preserving pitch/rhythm.

The conference discussion explicitly leaves several unresolved directions:
- differentiable approximation of qDev;
- better optimization;
- broader feature manipulation;
- stronger defenses.

This is the scientific opening used by the archival article.

---

# 7. The actual TDSC extension delta

The TDSC article adds three major technical objects.

## 7.1 Differentiable SNN human-perception model

The journal article converts the Random-Forest qDev knowledge into a Siamese Neural Network (SNN) model.

The SNN:
- takes two audio signals;
- produces encoded representations;
- computes a similarity/perception score;
- is differentiable;
- is computationally cheaper than repeated explicit feature extraction.

A key training move is to use the validated qDev model as a labeling mechanism for a much larger training set instead of requiring thousands of new human ratings.

This is a real method change, not a larger replication count.

## 7.2 CEMF-PA multi-feature attack

The TDSC article introduces a computationally efficient, multiple-feature perception-aware attack.

Instead of restricting the attack primarily to timbre-space search, it manipulates multiple musical features under a differentiable objective.

The article explicitly states in Section V that it is going beyond the conference version through:
- differentiable human-perception modeling;
- multiple musical features in the attack formulation.

This gives the extension a named and technically separable attack mechanism.

## 7.3 Implemented and evaluated defense

The CCS paper only discusses possible defenses.

The TDSC version adds a full defense contribution:

- CEMF-PA-based adversarial fingerprinting;
- generalized/ensemble adversarial fingerprinting;
- evaluation against multiple attack-generation families;
- comparison against existing defenses.

This is a major archival expansion because the paper moves from:
**attack + defense discussion**
to:
**attack + implemented defense + comparative defense evaluation.**

---

# 8. Extension pattern

The lineage follows a strong pattern:

**conference insight**
→ human perception should be part of adversarial-audio design

**conference mechanism**
→ qDev + timbre-focused heuristic search

**exposed limitation**
→ qDev is non-differentiable and expensive; attack search is narrow; defense is only conceptual

**archival technical response**
→ SNN perception model + CEMF-PA multi-feature optimization + adversarial-fingerprinting defense

**new evaluation regime**
→ multi-feature search behavior, computational efficiency, attack-quality tradeoff, defense generalization, baseline defense comparisons

This is an excellent example of an archival paper that can be recognized as new without a publication-history table.

---

# 9. Page count and pacing

## TDSC

19 pages total.

Approximate published pacing:

- pp. 1–2: Introduction + Related Work
- pp. 3–4: Background, fingerprinting, adversarial formulation, threat model
- pp. 4–7: Human-perception feature analysis, human study, regression/qDev
- pp. 7–9: new TDSC attack formulation and differentiable SNN mechanism
- pp. 9–10: realistic black-box attack / surrogate copyright detector
- pp. 10–12: new CEMF-PA evaluation and computational-efficiency analysis
- pp. 12–16: new defense design and defense evaluation
- p. 16: Discussion/Limits + Conclusion
- pp. 17–18: references
- p. 19: biographies

The extra page budget is concentrated in the new method and defense territory rather than evenly expanding every inherited section.

## Conference predecessor

15 pages.

Approximate structure:

- Introduction
- Background / Motivation
- Reverse-Engineering Human Perception
- Perception-Aware Attack Strategies
- Realistic Black-Box Attack
- Experiments and Results
- Discussions on Defense Strategies
- Related Work
- Conclusion

The predecessor already contains a substantial empirical core. The journal extension is therefore persuasive because its added pages correspond to additional technical machinery, not just prose expansion.

---

# 10. Section architecture — TDSC

## I — Introduction

Problem framing, perception gap, attack overview, new extension contributions, contribution list.

## II — Related Work

Placed early rather than near the end.

Covers:
- adversarial audio;
- human audio-quality evaluation;
- defenses.

This establishes the attack/defense landscape before method detail.

## III — Background and Design Motivation

### A. Representation of Music Signal
### B. Audio Fingerprinting
### C. Adversarial Audio Attacks
### D. Motivation and Design Intuition
### E. Threat Model

The threat model is explicit before the human study and attack design.

## IV — Reverse-Engineering Human Perception of Music Signals

### A. Audio Features for Human Perception
### B. Impacts of Audio Feature Deviations
### C. Human Study Procedures and Setups
### D. Result Analysis and Discussion

This is substantially inherited scientific foundation.

## V — Perception-Aware Attack Strategies

### A. Basic Formulation
### B. Differentiable Human Perception Model Design
### C. Computationally Efficient, Multiple Features Based Perception-Aware Attack Formulation
### D. Dynamic Clipping

This is the first major visible extension block.

## VI — Realistic Black-Box Attack Against Copyright Detector

### A. Perturbed Signal Generation
### B. Surrogate Detector

Provides the real system bridge.

## VII — Experiments and Results

### A. Deciding Search Ranges of Musical Features
### B. Results of CEMF-PA Against YouTube

Tests both attack effect and perception/cost.

## VIII — Defense Strategy Design

### A. CEMF-PA-Based Adversarial Fingerprinting
### B. Generalized Adversarial Fingerprinting
### C. Effectiveness of Adversarial Fingerprinting
### D. Comparing Ensemble-Learning-Based Adversarial Fingerprinting With Existing Defense Methods

This is the second major visible extension block.

## IX — Discussions and Limitations

Explicit scope, model limitations, population assumptions, vocal-track limitations, and computational cost.

## X — Conclusion

Returns to the human study, SNN, CEMF-PA, and defense.

---

# 11. Page-1 framing

The journal page 1 does not use a hero figure.

Its argument is prose-dense and follows:

1. adversarial audio is a real security problem;
2. common perturbation metrics do not adequately model human perception;
3. human perception is therefore part of the attack-design problem;
4. a human study can provide empirical supervision;
5. an efficient learned perception model enables a stronger attack;
6. the new attack can then motivate a defense.

The page is not visually flashy.

The novelty is made legible through problem escalation and technical sequencing.

Transfer candidate:
**a TDSC paper does not require a page-1 hero if the first-page problem funnel is strong.**

---

# 12. Threat-model placement

The threat model is placed in Section III-E, after enough system/audio background for the reader to understand the attack surface and before the new attack method.

It specifies:

- attacker goal: cause classifier error;
- preserve perceived similarity;
- black-box access to classification results;
- no knowledge of classifier internals/parameters;
- no access to training database;
- realistic YouTube copyright-abuse scenario.

The assumptions are compact and localized.

This reduces later ambiguity about what the attack evaluation proves.

---

# 13. Method exposition sequence

The journal method has a clear dependency chain:

1. explain music representation and fingerprinting;
2. define standard adversarial-audio formulation;
3. establish why Lp is not enough;
4. define threat model;
5. measure four perceptual features;
6. perform human study;
7. validate qDev;
8. expose the non-differentiability/computational limitation;
9. build SNN approximation;
10. create multi-feature CEMF-PA optimization;
11. build the black-box surrogate;
12. evaluate real attack;
13. build defense;
14. evaluate defense.

The reader encounters each formal object after its need is established.

---

# 14. Inherited content is allowed to remain

One of the strongest extension lessons is that the journal article retains substantial inherited material:

- music/audio background;
- human study;
- qDev motivation;
- feature definitions;
- practical attack setup;
- black-box copyright-detector framing.

The article remains self-contained.

It does not force a TDSC reader to retrieve the CCS paper to understand:
- what qDev is;
- how the human study works;
- how audio fingerprinting works;
- what attacker capabilities are assumed.

Transfer candidate for DQNGuard:
**re-explain inherited machinery when it is required for comprehension, but distinguish inherited mechanism from new technical contribution through structure and explicit comparison.**

---

# 15. Figure inventory and rhetorical jobs — TDSC

## Fig. 1 — music representation

Rhetorical job:
establish the signal object and its multi-track structure.

## Fig. 2 — audio fingerprint generation / peaks

Rhetorical job:
show how copyright-detection features arise from spectrogram structure.

## Fig. 3 — DTW deviation computation

Rhetorical job:
make feature-deviation measurement tangible.

## Fig. 4 — waveform / spectrum / pitch / rhythm perturbation effects

Rhetorical job:
visually prove that a small time-domain perturbation can create larger changes in perceptually meaningful features.

This is an important bridge from generic perturbation norm to human-feature argument.

## Fig. 5 — human-study procedure

Rhetorical job:
compress dataset generation → ratings → deviation computation → regression into one auditable flow.

## Fig. 6 — human rating distributions

Rhetorical job:
show heterogeneity and empirical grounding of the perception model.

## Fig. 7 — SNN architecture and training process

Rhetorical job:
make the new differentiable archival mechanism unmistakable.

This is one of the clearest “extension figures” in the article.

## Fig. 8 — dynamic clipping

Rhetorical job:
explain temporal segmentation used to improve attack quality.

## Fig. 9 — YouTube surrogate threshold procedure

Rhetorical job:
make the black-box transfer/calibration process reproducible.

## Fig. 10 — pitch/rhythm manipulation sweeps

Rhetorical job:
show the coupled attack-success / perceptual-quality behavior used to set manipulation ranges.

## Fig. 11 — CEMF-PA versus attack baselines

Rhetorical job:
pair attack success with SNN perception score rather than report attack success alone.

This is one of the strongest result-composition patterns in the paper.

## Fig. 12 — iteration-count comparison

Rhetorical job:
test the new method's computational-efficiency claim.

## Fig. 13 — CEMF-PA versus generalized adversarial fingerprinting

Rhetorical job:
show why the generalized defense is needed.

## Fig. 14 — clean-data defense performance

Rhetorical job:
verify that defense does not destroy clean classification.

## Fig. 15 — defense accuracy against multiple attacks

Rhetorical job:
establish robustness/generalization of the defense across attack families.

The visual sequence therefore follows:

**signal object → perception mechanism → new method → operating sweep → attack result → efficiency → defense → clean cost → adversarial defense robustness.**

---

# 16. Table inventory and rhetorical jobs — TDSC

Key tables include:

- Table I — MSE of regression models;
- Table II — Spearman correlation between human rating and deviation measures;
- Table III — sensitivity analysis of perceptual features;
- Table IV — regression/SNN MSE comparison.

The tables are mostly small and auditable.

They do not restate figure results.

Their dominant job is **model selection / validation / sensitivity**, not decorative result summarization.

This is useful for DQNGuard:
tables should expose choices, operating costs, or exact values that figures cannot communicate cleanly.

---

# 17. Results progression

The journal evidence ladder is coherent:

1. establish human-perception model validity;
2. identify sensitive features;
3. validate SNN approximation;
4. sweep pitch/rhythm manipulation ranges;
5. pair attack success with perception quality;
6. compare attacks;
7. quantify computational efficiency;
8. build defense;
9. verify clean-data performance;
10. test defense against several attack families.

The paper does not jump directly from method to one headline score.

Each result answers a design question created earlier.

---

# 18. Multi-objective evidence

This is one of the most transferable patterns.

The article repeatedly avoids treating attack success rate as sufficient.

A 100% attack success rate can be obtained by adding sufficiently large perturbation, but this can produce unusably noisy audio.

The paper therefore evaluates:
- attack success rate;
- human-perception/SNN score;
- computational cost.

The defense likewise evaluates:
- adversarial detection;
- clean TPR/TNR.

Transfer candidate:
**the primary security benefit must stay coupled to the deployment/operating cost that prevents a trivial solution.**

For DQNGuard:
- U-F1 alone is insufficient;
- KR prevents trivial over-rejection;
- OSR macro-F1 summarizes the combined open-set operating quality.

---

# 19. Treatment of the conference method as a baseline

The article explicitly compares the new CEMF-PA attack against the original PA attack from the conference version.

This is stronger than simply reporting “new results.”

It lets the reader ask:

- what did the old method do?
- what technical limitation changed?
- how much did the new mechanism improve?
- what did the extra complexity buy?

For DQNGuard, this supports retaining a clean historical MILCOM operating-point reference while being precise about why the new all-direction/replicated study is not directly numerically identical.

---

# 20. Discussion and limitations

The TDSC article has a real late-paper Discussion/Limits section.

It covers:

## Scope of SNN model
Natural human-hearing range and limits of extrapolation.

## Human-study population
Participants are mainly college students aged 20–35 without professional music expertise.

## Vocal tracks
Possible extension, but naturalness and computational cost create additional difficulties.

## Computational cost
The multi-feature archival method is more expensive than the conference attack.

The article explicitly acknowledges that expanding pitch/rhythm/timbre/loudness manipulation increases search complexity and can require nearly 5000 iterations per adversarial example.

This is an important writing pattern:
the paper does not hide the cost created by its own extension.

It argues that the cost remains comparable to other attacks and identifies efficiency work as future improvement.

---

# 21. Conclusion landing

The conclusion is short and contribution-centered.

It returns to:
- human perception study;
- computationally efficient SNN model;
- multi-feature CEMF-PA attack;
- better attack performance;
- adversarial-fingerprinting defense.

It does not end by reciting limitations.

The last substantive idea is that the generalized defense makes copyright detection more robust to adversarial music.

---

# 22. Conference page-level composition

The conference predecessor is visually dense and compact.

## Completed 15-page public-PDF visual audit

- **p. 1:** title, abstract, and Introduction. No hero figure. The opening is prose-led and frames the gap between mathematical perturbation distance and human perception.
- **p. 2:** Introduction contributions close; Background and Design Motivation begin. Fig. 1 introduces the multi-track music signal representation.
- **p. 3:** threat model and the start of Reverse-Engineering Human Perception. Fig. 2 explains DTW-based deviation measurement.
- **p. 4:** Fig. 3 occupies the top as a four-panel perturbation/feature demonstration; Fig. 4 gives the human-study workflow. This page is the visual bridge from signal perturbation to empirical perception modeling.
- **p. 5:** Fig. 5 spans the top with the distribution of human ratings across 60 music pairs; dataset generation, participant protocol, ethics, and regression setup dominate the rest.
- **p. 6:** Tables 1–3 compactly validate the regression model, correlation of qDev with human ratings, and feature sensitivity. Section 4, Perception-Aware Attack Strategies, begins in the lower-right column.
- **p. 7:** Fig. 6 visualizes audio fingerprint generation; Table 4 compares noise versus instrument-generated notes. The page narrows the feasible attack search space around timbre/fingerprint behavior.
- **p. 8:** Fig. 7 explains dynamic clipping. The attack formulation closes and the realistic black-box copyright-detector section begins.
- **p. 9:** Fig. 8 shows the YouTube-threshold/surrogate calibration process. Experimental setup begins on the same page.
- **p. 10:** Fig. 9 plus Tables 5–7 form a dense perception-quality validation page: human ratings versus qDev, held-out-group prediction, regression comparison, and dynamic-versus-static clipping.
- **p. 11:** Fig. 10 tests perception without a reference signal; Fig. 11 directly couples attack-success rate with qDev; Table 8 provides exact no-reference human ratings. This is the strongest conference page for the benefit-versus-quality tradeoff.
- **p. 12:** Tables 9–10 study instrument-count and feature-manipulation effects. Section 6.5 Discussions begins, exposing limitations and future directions rather than hiding them.
- **p. 13:** Discussion continues into generalizability and vulnerability disclosure; Section 7 discusses defense strategies; Related Work begins. Defense remains conceptual, not an implemented/evaluated mechanism.
- **p. 14:** Related Work closes; Section 9 Conclusion lands briefly on the human-perception model and perception-aware attack; references begin.
- **p. 15:** references only.

## Visual grammar

The CCS visual sequence is:

**signal representation → deviation measurement → perceptual-feature evidence → human-study pipeline → human-rating distribution → fingerprint mechanism → dynamic clipping → black-box surrogate calibration → perceptual-quality validation → no-reference human perception → attack-success/quality tradeoff → parameter/feature sensitivity**

The paper is already empirically rich. Its late Results block is not thin: pp. 10–12 contain multiple figures and tables that validate perception quality, transfer to new participants, attack effectiveness, dynamic clipping, instrument count, and alternative feature manipulations.

That matters for extension analysis. The TDSC article cannot be explained as simply “CCS plus more experiments,” because the conference version already devotes substantial visual and page territory to evaluation.

The previously rendered private-corpus copy independently reported 15/15 pages PASS.

---

# 23. Conference-to-journal visual delta

The archival extension is visible even before reading every sentence.

The fresh 15-page CCS audit strengthens this conclusion: the predecessor already has a mature visual/evaluation system. Therefore the archival delta is best explained by **new technical objects and a new defense block**, not by raw figure count or a generic increase in evaluation volume.

## Inherited visual territory

The TDSC article retains equivalents of:
- music representation;
- fingerprinting;
- perceptual-feature analysis;
- human-study procedure/results;
- black-box/surrogate detector framing;
- dynamic clipping.

## New / expanded archival visual territory

The journal adds or materially elevates:

- SNN architecture/training figure;
- multi-feature manipulation sweeps;
- attack-success versus perception-quality results for CEMF-PA;
- computational-efficiency comparison;
- multiple defense figures;
- clean-defense operating-cost figure;
- cross-attack defense figure.

The new article therefore has recognizable **new visual real estate**.

This is important:
the archival extension is not merely a longer version of the same figure sequence.

---

# 24. Writing style

Strengths:

- concrete system/security scenario;
- threat model is easy to locate;
- contribution list maps to later sections;
- inherited conference work is named directly;
- new method is introduced through an explicit limitation;
- metrics are interpreted in terms of physical/human meaning;
- results generally explain why a graph matters;
- discussion admits extension costs and population limits.

Weaknesses:

- some prose is repetitive;
- some sentences use generic novelty language;
- related-work prose can be dense;
- method sections occasionally repeat motivation already established;
- terminology around perception metrics requires careful reader attention.

Transfer:
copy the **argument architecture**, not the sentence style.

---

# 25. DO EMULATE

1. **Make the conference limitation explicit and technical.**
2. **Introduce new archival technical objects with stable names.**
3. **Let the new contribution occupy distinct method and result sections.**
4. **Retain enough inherited mechanism for self-contained reading.**
5. **Compare the new mechanism directly against the conference mechanism.**
6. **Change the evaluation question when the method changes.**
7. **Couple security benefit with the cost/quality metric that prevents a trivial solution.**
8. **Use compact validation tables for model/parameter choices.**
9. **Use figures for mechanism and trade-off intuition, not duplicate tables.**
10. **Turn previously discussed mitigation into an implemented/evaluated contribution when scientifically justified.**
11. **Give the extension's computational cost explicit discussion.**
12. **Use a real Discussion/Limits section to bound generalization.**
13. **End on the mechanism/defense significance rather than limitations.**
14. **Make the new work visible without relying on phrases such as “journal novelty.”**

---

# 26. DO NOT EMULATE

1. Do not reuse large blocks of inherited exposition merely because page budget exists.
2. Do not repeat novelty claims at the sentence level when section architecture already makes them obvious.
3. Do not treat a higher primary metric as sufficient without the paired operating cost.
4. Do not add a historical conference-versus-journal table as a substitute for technical differentiation.
5. Do not use generic “more extensive experiments” as the extension thesis.
6. Do not hide the added method's computational cost.
7. Do not let a broad feature set create poorly explained terminology.
8. Do not require the reader to know the conference paper before understanding the archival paper.
9. Do not end the article with a limitations laundry list.

---

# 27. Provisional transferable heuristic candidates

These remain provisional until cross-exemplar synthesis.

### H-PA-1 — Extension novelty should be a technical response to a predecessor limitation

The Random-Forest qDev limitation becomes a differentiable SNN mechanism.

### H-PA-2 — New technical objects should occupy visible article territory

The SNN/CEMF-PA method and the defense each receive dedicated method/evaluation space.

### H-PA-3 — An archival extension may retain substantial inherited foundation

The human study and qDev mechanism remain because they are required to understand the new method.

### H-PA-4 — Directly compare the archival mechanism against the conference mechanism

The original PA attack is a named baseline for the new CEMF-PA attack.

### H-PA-5 — The extension should change the evaluation questions

The journal article evaluates:
- multi-feature optimization;
- computational efficiency;
- attack/perception tradeoff;
- implemented defense;
- cross-attack defense robustness.

### H-PA-6 — Pair the headline security metric with the metric that prevents trivial success

Attack success is coupled with perceptual quality.
DQNGuard's analogous pair is U-F1 with KR, with OSR macro-F1 providing joint context.

### H-PA-7 — A conference future-work item can become a strong archival contribution when it becomes implemented and evaluated

Defense moves from discussion in CCS to a real mechanism/evaluation block in TDSC.

### H-PA-8 — Extension costs should be acknowledged explicitly

The journal article states that broader feature manipulation increases computational cost.

### H-PA-9 — Visual delta matters

New method figures and defense figures make the archival contribution visually obvious.

### H-PA-10 — A page-1 hero is optional

A strong problem funnel can carry page 1 if technical visuals are more useful later.

---

# 28. Specific transfer to DQNGuard

The most useful analogy is:

## Conference DQNGuard

- fixed-surrogate feasibility;
- open-world RF preliminary-action detection;
- one operating configuration;
- early evidence that surrogate-open calibration can work.

## Archival DQNGuard

Potential scientific escalation:

1. expose surrogate identity as a structured robustness/dependability failure;
2. quantify that failure across every ordered target–surrogate direction and multiple robustness replications;
3. introduce target-blind surrogate selection as the new technical problem;
4. introduce the geometry-adaptive selector as the new technical object;
5. formalize the information quarantine / cross-fitting boundary so true-unknown data is not used in selection;
6. evaluate selector success, residual regret/failure, U-F1, KR, and OSR macro-F1;
7. compare against the inherited fixed-surrogate reference and simpler selector mechanisms;
8. discuss remaining target/surrogate dependence and deployment limitations.

The strongest lesson is that the TDSC manuscript should not read as:

**MILCOM DQNGuard + more directions + more seeds.**

The stronger structure is:

**MILCOM establishes feasibility → archival study exposes a deployment robustness limitation → new target-blind selection mechanism addresses it → new evaluation establishes how much of that dependence is removed and what residual risk remains.**

That is closely aligned with the extension logic used in this exemplar.

---

# 29. Final exemplar card

**Role:** conference-to-TDSC extension exemplar; signal-security secondary exemplar.

**Strongest lesson:** a convincing archival extension has visible new technical objects and new evaluation questions while preserving enough inherited foundation for self-contained reading.

**Extension pattern:** inherited human-perception attack → explicit computational/method limitation → differentiable SNN perception model → multi-feature attack → implemented generalized defense.

**Composition pattern:** inherited foundation occupies early/middle article; new attack method receives a distinct central block; defense receives a distinct late block; Discussion bounds cost/generalization.

**Result pattern:** primary security success is always interpreted with a competing quality/cost metric.

**Best DQNGuard transfer:** frame target-blind surrogate selection as the technical response to an exposed fixed-surrogate dependability limitation, not as an experimental expansion.

**Primary warning:** do not mistake additional replications or broader matrices for archival novelty; they become persuasive only when they expose and evaluate a new technical robustness problem/mechanism.

---

# 30. Verification manifest

## Journal

- exact published TDSC PDF: verified
- DOI: verified
- page count: 19
- PDF SHA-256: verified
- Mathpix Markdown SHA-256: verified
- Mathpix beginning/end: verified
- section hierarchy: verified
- figures/tables: cross-checked
- every page rendered: verified
- every published page visually inspected at readable scale: verified
- page pacing: verified
- Discussion/Limits: verified
- Conclusion landing: verified

## Conference predecessor

- title/authors/venue: verified
- DOI: verified
- pages 905–919 / 15 pages: verified
- authoritative public author-hosted PDF: verified
- arXiv identity `2207.13192`: verified
- public PDF page count: 15
- every public-PDF page visually inspected at readable scale: verified, 15/15
- full-text structure: verified against the public PDF
- figure/table progression: verified page-by-page
- page-1 framing: verified
- method/results/discussion/conclusion visual pacing: verified
- private Lambda corpus predecessor render: independently reported 15/15 PASS
- private Mathpix SHA: **not a completion requirement**
- exact conference PDF SHA-256: `15cd62b2499388d9e634739c84b36d7cf6dabb83d4c2db3a4ffe64686ab04cad`
- exact conference Mathpix Markdown SHA-256: `64a080e13e11f8349337f422ad7c3f1cef84b82f04dfa03de85248da6534608b`
- exact transferred conference PDF rendered locally at 200 DPI: verified, 15 PNG pages
- every rendered PNG page visually inspected individually: verified, 15/15

**Exemplar 04 completion gate: PASS.**
