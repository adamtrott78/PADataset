# Exemplar 02 — CARD

## Status

**COMPLETE — TECHNICAL, WRITING, AND PAGE-BY-PAGE VISUAL AUDIT COMPLETE**

Primary role:
**B — robustness / transfer / distribution shift**

Secondary roles:
- E — intrusion detection
- D — security mechanism / deployment

This card records evidence from the complete published TDSC article. It is exemplar-specific analysis only. No observation below becomes a final TDSC heuristic until the full exemplar set is analyzed.

---

# 1. Bibliographic identity

**Title:** CARD: Robustness-Preserving Transfer Learning for Network Intrusion Detection via Contrastive Adversarial Representation Distillation

**Authors:** Mengdie Huang, Yingjun Lin, Ninghui Li, Xiaofeng Chen, Elisa Bertino

**Venue:** IEEE Transactions on Dependable and Secure Computing

**Volume / issue:** Vol. 22, No. 5, September/October 2025

**Pages:** 5134–5151

**DOI:** 10.1109/TDSC.2025.3562600

**Published article length:** 18 formatted pages including references and author biographies.

Author-hosted published PDF:
https://mengdiehuang.github.io/publication/2025-TDSC-CARD.pdf

Author publication page:
https://mengdiehuang.github.io/section/publications.html

Code:
https://github.com/RobTransfer/CARD

Visual inspection:
- exact 18-page published PDF inspected page-by-page;
- exact Mathpix Markdown cross-checked against the published layout;
- persistent 200-DPI per-page PNG render set available on the Lambda corpus;
- all 17 figures, all 4 tables, section boundaries, whitespace, repeated visual grammar, and result-page density verified from the rendered pages.

---

# 2. Why this exemplar was selected

CARD is directly relevant to DQNGuard's central archival question because robustness is not a secondary validation property; it is the problem the article is designed to solve.

It teaches how a recent TDSC article:
- distinguishes clean performance from robustness;
- motivates robustness as a deployment requirement;
- separates adversarial and natural robustness;
- states an explicit threat model;
- decomposes the problem across multiple transfer conditions;
- evaluates data scarcity and data expansion separately;
- checks stronger adaptive attacks;
- reports computational overhead;
- closes with practical deployment discussion.

It is therefore a strong model for TDSC treatment of **robustness as a system-security property**.

---

# 3. What TDSC problem the article claims to solve

CARD begins from a practical NID problem:

- robust NID models are expensive to train;
- new/evolving target environments often have scarce labeled data;
- target devices may require lighter model architectures;
- standard transfer learning transfers clean performance but does not reliably preserve adversarial or natural robustness.

The paper first asks whether robustness in a robust source model transfers automatically to a target model.

Its empirical answer is no.

The proposed mechanism then targets three coupled conditions:
1. target-domain data scarcity;
2. changes in data domain and/or model architecture;
3. robustness against static/adaptive evasion attacks and natural corruptions while preserving clean performance.

The paper therefore frames robustness transfer itself as the security/deployment problem, not as an after-the-fact benchmark.

---

# 4. Page count and pacing

Published pagination:
- 5134 through 5151 = 18 pages total.

Approximate pacing:

- pp. 5134–5135: Abstract + Introduction.
- pp. 5135–5136: Related Work.
- pp. 5136–5137: Preliminaries.
- pp. 5137–5139: Problem Statement, Threat Model, Research Goal, Solution Directions and Challenges.
- pp. 5139–5143: Design of CARD, architecture, contrastive views, dimension alignment, losses, Algorithm 1.
- pp. 5143–5144: Evaluation Setup.
- pp. 5144–5146: Data-Scarce Evaluation.
- pp. 5146–5148: Data-Expanding Evaluation.
- pp. 5148–5149: Ablation.
- pp. 5149–5150: Adaptive Attacks and Computational Cost.
- p. 5150: Discussion of Practical Deployment + Conclusion + start of references.
- remaining pages: references / biographies.

The article uses substantial page budget for:
- problem decomposition before method;
- method formalization;
- large robustness evaluation;
- deployment implications.

---

# 5. Section architecture

## I — Introduction

Contains unusually explicit internal labels:
- Motivation
- Overview
- Our Method
- Experiments
- Contributions

Also states three research questions in prose.

## II — Related Work

### A. Standard Transfer Learning
### B. Robustness-Preserving Transfer Learning
### C. Novelty of Our Method

The novelty subsection explicitly contrasts:
- goal;
- threat model;
- technique/evaluation.

## III — Preliminaries

Formalizes:
- fine-tuning;
- distillation;
- adversarial distillation;
- adversarial examples;
- adversarial training.

## IV — Problem Statement

### A. Threat Model
- evasion attacks;
- natural corruption.

### B. Research Goal
Defines three transfer scenarios:
1. across data domains;
2. across model architectures;
3. across both data domains and model architectures.

### C. Solution Directions and Challenges
Maps each research scenario to explicit technical challenges.

## V — Design of CARD

### A. Architecture of CARD
### B. Dual Adaptive Dimension Alignment
### C. Contrastive Adversarial Representation Distillation

Includes a full architecture figure, equations, and Algorithm 1.

## VI — Evaluation Setup

### A. Testbed
### B. Baseline Methods
### C. Datasets
### D. Classification Models
### E. Testing Pipeline
### F. Hyperparameter Selection
### G. Evaluation Metrics

## VII — Evaluation in Data-Scarce Scenarios

### A. Transfer Learning Across Data Domains
### B. Transfer Learning Across Model Architectures
### C. Transfer Learning Across Both Domains and Models

## VIII — Evaluation in Data-Expanding Scenarios

Uses the same transfer-condition structure but expands target data from 5% through 50%.

## IX — Ablation Study on the Loss Function

Separates the contributions of the three loss components across datasets/tasks.

## X — Adaptive Attack and Computational Cost

### A. Adaptive Attack Against Robustness-Preserving TL
### B. Time Cost Comparison on Various TL Tasks

## XI — Discussion of Practical Deployment

Explicit deployment interpretation.

## XII — Conclusion

Short technical/significance landing.

---

# 6. Page-1 framing

CARD's page-1 argument is:

1. NID benefits from deep learning.
2. Robust training requires more data/model capacity than clean training.
3. Evolving network environments often lack labeled data and may require lightweight models.
4. Transfer learning addresses scarcity and model constraints.
5. Existing NID transfer-learning methods do not address evasion robustness.
6. Existing robustness-preserving transfer methods mainly target images and limited transfer settings.
7. A new NID-specific robustness-preserving transfer mechanism is needed.

The paper does not present robustness as an optional enhancement. It makes the inability of standard transfer learning to preserve robustness the central deployment failure.

---

# 7. Threat / system-model placement

Threat modeling is a dedicated subsection in Section IV, immediately before the Research Goal.

Two threat classes are defined:

## Evasion attacks

The attacker crafts target-domain adversarial examples and is evaluated under a strong white-box assumption with access to target-model architecture and parameters.

The paper also explains why robustness transfer produces a partially implicit/hybrid defense whose complete construction may remain unavailable even to a target-model attacker.

## Natural corruption

Natural distribution variation is modeled separately from intentional evasion.

This establishes two distinct robustness objectives:
- adversarial robustness;
- natural robustness.

The threat model is then carried into both method construction and evaluation.

---

# 8. Treatment of prior / conference work

CARD is not being used as a conference-extension exemplar.

However, it provides a useful **novelty-comparison pattern**:

Related Work ends with a dedicated subsection, “Novelty of Our Method,” organized by:
- Goal;
- Threat Model;
- Technique and Evaluation.

This is a much more technical differentiation device than a historical “old paper versus new paper” table.

For DQNGuard, this suggests that extension differentiation may be stronger when it compares **scientific scope/mechanism/evaluation boundary** rather than publication chronology.

This remains exemplar-specific until the extension exemplar is analyzed.

---

# 9. Method exposition sequence

The paper does not jump from motivation directly to architecture.

Sequence:

1. define transfer-learning and robustness machinery;
2. define threat model;
3. define the three target transfer scenarios;
4. define solution directions;
5. name four technical challenges;
6. introduce CARD's architecture;
7. define robustness-aware views;
8. define adaptive feature/representation alignment;
9. define contrastive/distillation/classification losses;
10. give Algorithm 1.

The method is therefore preceded by an explicit **problem-to-challenge decomposition**.

---

# 10. Equation / algorithm staging

Formalism is dense but staged.

Preliminaries first define baseline transfer and adversarial-learning objectives.

Problem Statement then defines natural corruption.

Design introduces new equations only after the article has established:
- source/target notation;
- threat types;
- transfer scenarios;
- technical challenges.

Algorithm 1 appears near the end of the method section and acts as a consolidation of already-explained components.

This is a second exemplar supporting the idea that an algorithm should summarize a mechanism the reader already understands.

---

# 11. Experimental-design exposition

Section VI is a highly explicit evaluation contract.

It freezes:
- software/hardware;
- three random seeds {41, 42, 43};
- baseline families;
- datasets;
- source/target domain pairs;
- source/target architectures;
- test pipeline;
- hyperparameters;
- attack configurations;
- metrics.

The design spans multiple axes:
- transfer across domains;
- transfer across model architectures;
- transfer across both;
- same/different input feature spaces;
- similar/different model building blocks;
- binary and multiclass detection;
- 5% data-scarce setting;
- 5–50% expanding-data setting.

The evaluation design is itself a major scientific contribution because it operationalizes robustness under multiple deployment changes.

---

# 12. Baseline organization

CARD deliberately mixes baseline types because each answers a different question:

- training from scratch;
- standard fine-tuning;
- standard distillation;
- adversarial fine-tuning;
- adversarial distillation;
- SOTA image-domain robustness-preserving TL.

Table I gives a **functional baseline comparison**, marking capabilities such as:
- NID-specific;
- robust TL;
- binary/multiclass;
- allowed data domains;
- source-target model architectures;
- differences across domains/models.

This is not merely a list of methods. It explains **why each baseline belongs in the study and what capability gap remains**.

That is a highly relevant table model for DQNGuard.

---

# 13. Metric hierarchy

CARD separates performance into three top-level families:

## Clean performance
- clean accuracy / F1 / recall / precision / FPR / FNR.

## Adversarial robustness
- adversarial accuracy and fine-grained adversarial metrics.

## Natural robustness
- corrupted-sample accuracy and related metrics.

It also adds:
- adaptive-attack robustness;
- computational/training time.

This prevents “robustness” from collapsing into a single metric.

The paper repeatedly compares robustness gains against clean-performance retention.

---

# 14. Figure inventory and rhetorical jobs

CARD uses a large visual system, but the figures are organized around evaluation axes.

## Fig. 1 — CARD transfer-learning scenarios

Shows the three application scenarios:
- data-domain change;
- model-architecture change;
- both.

Rhetorical job:
**orient the reader to the problem space before the method.**

## Fig. 2 — differences in data domains and model architectures

A more detailed taxonomy of target/source differences:
- same/different feature space;
- similar/different building blocks;
- label/data differences.

Rhetorical job:
**turn the broad scenario taxonomy into concrete technical cases.**

## Fig. 3 — architecture of CARD

Three major regions:
1. contrastive view construction;
2. dual adaptive dimension alignment;
3. target-model training losses.

Rhetorical job:
**show how the mechanism maps directly onto the challenges introduced in Section IV.**

## Figs. 4–5 — cross-domain data-scarce evaluation

Fig. 4 reports clean/adversarial/natural performance across fine-tuning baselines.
Fig. 5 adds fine-grained adversarial robustness metrics.

Rhetorical job:
**separate headline robustness/performance from detailed attack-error structure.**

## Figs. 6–7 — cross-model data-scarce evaluation

Same conceptual pair for model-architecture transfer.

Rhetorical job:
**hold the visual grammar constant while changing the deployment condition.**

## Figs. 8–9 — cross-domain-and-model data-scarce evaluation

Training-from-scratch comparison plus finer robustness view.

Rhetorical job:
**cover the most difficult combined transfer condition.**

## Figs. 10–12 — data-expansion behavior

Show performance as target-domain data increases for:
- cross-domain;
- cross-model;
- combined transfer.

Rhetorical job:
**test whether the method's advantage is an artifact of extreme data scarcity or persists as data availability changes.**

## Fig. 13 — loss-function ablation

Tests combinations/components of:
- contrastive loss;
- distillation loss;
- adversarial classification loss.

Rhetorical job:
**connect architectural components to observed robustness/clean-performance behavior.**

## Fig. 14 — adaptive attack strategies

Mechanism diagram for stronger adversaries.

Rhetorical job:
**make the stronger threat model operational before showing attack results.**

## Figs. 15–17 — adaptive-attack robustness

Separate results for:
- cross-domain;
- cross-model;
- combined domain+model transfer.

Rhetorical job:
**stress-test robustness under threat adaptation in every deployment scenario.**

### Figure-system observation

The visual hierarchy follows:

**problem-space taxonomy → method architecture → primary robustness evidence under three scenarios → data-volume stress test → ablation → stronger threat model → adaptive-attack stress test**

This is a very different visual narrative from IS-WARS, but both figures are tied to distinct reviewer questions.

---

# 15. Table inventory and rhetorical jobs

CARD uses four main tables.

## Table I — Functional Comparison of Robustness-Preserving TL Baselines

Rhetorical job:
**explain baseline capability coverage and expose CARD's targeted gap.**

This is a technical comparison table, not a result table.

## Table II — Source Domain and Target Domain Datasets Information

Contains:
- feature-space relation;
- source/target role;
- training dataset;
- class count;
- usage;
- amount of data;
- benign/malicious sample counts.

Rhetorical job:
**make data scarcity and domain differences auditable.**

## Table III — Model Architecture and Capacity Information

Lists:
- model role;
- architecture;
- building block;
- total parameters;
- forward/parameter/total size.

Rhetorical job:
**make cross-model/resource constraints concrete.**

## Table IV — Correlation Between Target and Source Tasks in Evaluation

Maps evaluation sections to:
- transfer scenario;
- label-space relation;
- feature-space relation;
- building-block relation.

Rhetorical job:
**provide a compact index for a complex multi-axis experiment design.**

### Table-system observation

Every table compresses technical structure that would otherwise be difficult to audit in prose.

None is a historical publication-comparison table.

---

# 16. Results progression

CARD's results progress through increasing stress and explanatory depth.

## Stage 1 — data scarcity

Tests the main intended deployment condition with only 5% target-domain training data.

Results are divided across:
- domains;
- architectures;
- both.

## Stage 2 — data expansion

Increases training data from 5% to 50%.

Purpose:
**test whether the robustness advantage persists as the scarcity assumption weakens.**

## Stage 3 — ablation

Tests which loss components create clean/robust behavior.

## Stage 4 — stronger adaptive adversary

Introduces two adaptive attack strategies and evaluates all three transfer scenarios.

## Stage 5 — computational cost

Makes the robustness benefit pay an explicit resource-cost accounting.

## Stage 6 — practical deployment discussion

Maps the technical evidence onto:
- dynamic environments;
- data scarcity;
- resource-constrained IoT/mobile deployment;
- simultaneous domain/model changes.

This is another **argument ladder**, but the ladder is robustness-centric rather than physical-mechanism-centric.

---

# 17. Negative / failure-regime treatment

CARD does not report universal dominance without qualifications.

Examples:
- performance advantages change across binary versus multiclass tasks;
- benefits differ between same/different input feature spaces;
- clean-performance advantages can narrow as more data becomes available;
- different loss components matter differently by task complexity;
- CARD has higher time cost than standard TL and some baselines;
- lighter target architectures reduce overhead but affect performance.

The paper uses those conditions to describe **where and why robustness transfer is harder**.

---

# 18. Security / dependability argument

The security argument is built around preserving detector robustness when the deployment environment changes.

The article repeatedly links:
- evasion attacks → adversarial robustness;
- environmental/network variation → natural robustness;
- data scarcity → retraining feasibility;
- architecture compression → deployability;
- adaptive attacks → stronger attacker;
- training time → resource cost;
- target-domain expansion → stability/generalization.

Security is therefore tied to **maintaining reliable detector behavior under change**, which is a close dependability analogue for DQNGuard.

---

# 19. Limitations and deployment boundary

CARD does not use a large standalone Limitations section.

The deployment boundary is instead communicated through:
- threat model;
- target/source task definitions;
- data-scarcity assumptions;
- dataset/model choices;
- attack configurations;
- adaptive attack section;
- computational-cost section;
- practical deployment discussion.

The dedicated “Discussion of Practical Deployment” section is especially notable. It converts technical results into explicit deployment cases.

A later exemplar should tell us whether TDSC commonly prefers this deployment-discussion pattern over explicit limitations sections.

---

# 20. Reproducibility

CARD provides:
- public code repository;
- exact software versions;
- GPU;
- seeds;
- dataset identities;
- model architectures;
- hyperparameters;
- attack settings;
- evaluation metrics.

This is substantially more modern reproducibility support than IS-WARS.

It strengthens the case that DQNGuard should expose a clean public reproduction surface.

---

# 21. Writing style

CARD is unusually explicit in its navigational prose.

Introduction uses labels:
- Motivation;
- Overview;
- Our Method;
- Experiments;
- Contributions.

Related Work ends with:
**Novelty of Our Method**.

Problem Statement uses:
- Threat Model;
- Research Goal;
- Solution Directions and Challenges.

Results repeatedly label paragraphs as **Results:** and explicitly connect findings back to the paper's research questions.

Strength:
the reader rarely has to infer why a section exists.

Weakness:
the prose can become repetitive and dense, and the many enumerated subclaims can feel mechanical.

Do not imitate the mechanical numbering itself unless it improves DQNGuard readability.

---

# 22. Conclusion landing

The conclusion is short and returns to:
- the robustness-preserving transfer problem;
- static/adaptive evasion and natural corruptions;
- source→target transfer under scarce data;
- cross-domain/cross-model generality.

It ends with a broader future direction (image/speech) rather than a limitations inventory.

The preceding Practical Deployment section carries most of the real-world interpretation.

---

# 23. Do-emulate

Candidate practices for later synthesis:

1. Empirically establish the central robustness failure before presenting the new mechanism.
2. Use a dedicated Threat Model / Research Goal / Challenges structure when the mechanism depends on information or attacker assumptions.
3. Decompose robustness across explicit deployment axes.
4. Use technical tables to make complex evaluation structure auditable.
5. Make baseline inclusion functional rather than prestige-based.
6. Separate data-scarce and data-expanding regimes to test whether gains depend on one favorable condition.
7. Evaluate a stronger adaptive adversary after primary results.
8. Include computational cost in a security/dependability evaluation.
9. Add a practical-deployment discussion that interprets results in real system terms.
10. Keep clean performance visible beside robustness.
11. Reuse a consistent visual grammar across different deployment conditions.
12. Use ablation to connect method components to the claimed mechanism.
13. Publish code and exact experiment configuration.

These are exemplar-specific candidates only.

---

# 24. Do-not-transfer

1. Do not assume DQNGuard needs 17 figures.
2. Do not inherit CARD's exact three-scenario decomposition.
3. Do not use repetitive enumerated prose merely because CARD does.
4. Do not equate adversarial robustness with DQNGuard's open-world robustness.
5. Do not infer that TDSC requires a separate Practical Deployment section from one paper.
6. Do not reproduce every baseline metric in a separate chart if DQNGuard's evidence can be communicated more compactly.
7. Do not infer that Related Work must appear early; IS-WARS contradicts this.
8. Do not infer a universal 18-page target from this article.
9. Do not hide limitations just because CARD distributes them across threat/evaluation/deployment sections.

---

# 25. Transferable heuristic candidates from this exemplar

These are **not final TDSC rules**.

### H-CARD-1 — Demonstrate the central robustness failure before the proposed fix

CARD first shows that standard fine-tuning/distillation can preserve accuracy without preserving robustness.

For DQNGuard, the analogous phenomenon may be surrogate-dependent open-set failure.

### H-CARD-2 — Define robustness across the deployment changes that matter

CARD operationalizes robustness across domain changes, architecture changes, data scarcity, data expansion, adaptive attacks, and natural corruption.

For DQNGuard, candidate axes include target identity, surrogate identity, partition, model initialization, and known-rejection cost.

### H-CARD-3 — Threat Model → Research Goal → Challenges can bridge motivation and method

This structure reduces the conceptual jump from “problem exists” to “here is our algorithm.”

### H-CARD-4 — Technical comparison tables should expose capability differences

CARD Table I makes baseline gaps explicit.

For DQNGuard, this may be more valuable than the current historical study-evolution table.

### H-CARD-5 — Complex evaluation design deserves a compact audit table

CARD Table IV indexes the multi-axis evaluation.

DQNGuard may benefit from a compact target/surrogate/replication/information-boundary design table if prose alone is difficult to audit.

### H-CARD-6 — Test whether gains survive relaxation of the motivating constraint

CARD expands data availability after the data-scarce study.

DQNGuard should ask what analogous stress test rules out a trivial explanation for selector gains using already-frozen evidence.

### H-CARD-7 — Stronger/adaptive threats should follow primary evaluation

Primary evidence establishes the method first; stronger adaptive attacks then probe residual robustness.

### H-CARD-8 — Security/dependability claims should include resource/operating cost

CARD reports time cost; IS-WARS reports throughput/stealth.

This is the second exemplar supporting the broader principle that security benefit should be paired with its operational cost.

### H-CARD-9 — Practical deployment deserves explicit interpretation

CARD does not leave the reader to infer how domain/model changes correspond to real NID deployment.

### H-CARD-10 — Reproducibility details can be part of the main evaluation contract

Seeds, hardware, software, hyperparameters, attacks, and public code are explicit.

---

# Cross-exemplar observations after two cards

These are observations only, **not synthesized heuristics**.

Agreement so far:
- both papers place an explicit security/problem boundary before the core mechanism;
- both justify mechanism feasibility before presenting the full algorithm;
- both use multiple metrics corresponding to distinct system/security properties;
- both report harder conditions rather than one aggregate number;
- both pair security benefit with an operational/resource cost;
- both use technical tables to compress mechanism/evaluation structure;
- both end on significance/deployment rather than a limitations list.

Difference so far:
- IS-WARS puts Related Work late; CARD puts it early.
- IS-WARS evaluation follows a physical causal chain; CARD follows robustness/deployment axes.
- IS-WARS has 8 figures / 3 tables; CARD has 17 figures / 4 tables.
- IS-WARS has no dedicated deployment discussion; CARD does.
- CARD uses explicit research questions/navigational labels; IS-WARS does not.

Therefore none of those differing choices should be frozen as TDSC convention yet.

---

# DQNGuard relevance questions

Without changing the manuscript yet, CARD raises these questions:

- Should surrogate dependence be demonstrated as a **central robustness failure** before geometry-adaptive selection, analogous to CARD's standard-TL failure study?
- Should DQNGuard use a dedicated **Problem Statement** section with an information/threat model, research goal, and explicit challenges?
- Should target/surrogate/replication structure be summarized in a compact technical audit table rather than the current historical Table I?
- What frozen evidence can serve as DQNGuard's analogue of CARD's data-expansion stress test—i.e., a test that selector gains are not tied to one favorable constraint?
- Should DQNGuard explicitly separate method effectiveness, residual risk, and deployment/operating cost?
- Is known rejection the principal operational cost, or should model/runtime cost also be reported if already available?
- Would an explicit Practical Deployment subsection strengthen the TDSC security/dependability framing?
- Which current figures answer unique reviewer questions, and which merely repeat the same result across different visual forms?

These are questions, not decisions.

---

# Completed page-by-page visual audit — 2026-12-03

## Exact source identity

PDF SHA-256:
`280dcc63e9607fd38a2a8f570f50e78e06354ac1974095b81e6934633fa92d47`

Mathpix Markdown SHA-256:
`f5d360a8ccd67eec50d89f2f3700c0380a866b84debc2463fb191837b7f4a21a`

Verified published page count:
**18 pages**.

## Page-level visual pacing

- **p. 1:** title, abstract, and Introduction only. No hero figure.
- **p. 2:** Fig. 1 provides the first visual orientation to the transfer-learning problem space while the Introduction closes and Related Work begins.
- **pp. 3–5:** Related Work, empirical robustness-motivation evidence, preliminaries, and Problem Statement; visuals are subordinate to conceptual setup.
- **p. 6:** Solution Directions and Challenges lead directly into Design of CARD.
- **p. 7:** Fig. 3, the large CARD architecture diagram, spans most of the page width at the start of detailed method exposition. This is the article's true architecture anchor, deliberately placed in Method rather than on page 1.
- **pp. 8–9:** dense method equations and Algorithm 1.
- **p. 10:** Tables I–IV occupy most of the upper half of the page, creating a compact audit surface for baselines, datasets, model capacity, and source/target task structure before the main results.
- **pp. 11–13:** primary data-scarce results use repeated small-multiple bar-chart families with the same visual grammar across transfer scenarios.
- **p. 14:** an extremely dense comparative page: Fig. 9 on the left and Figs. 10–11 on the right carry cross-domain/model robustness plus data-expansion behavior.
- **p. 15:** Fig. 12 continues data-expansion stress testing and Fig. 13 performs loss-component ablation.
- **p. 16:** Fig. 14 defines adaptive attack strategies; Figs. 15–17 then apply the same comparison grammar to adaptive-attack robustness.
- **p. 17:** computation-cost results transition into Discussion of Practical Deployment and a short Conclusion; the visual density drops sharply so the paper can interpret rather than continue plotting.
- **p. 18:** references and author biographies.

## Visual grammar

CARD uses a deliberately repetitive visual language:

**problem taxonomy → architecture → scenario-indexed primary results → data-expansion stress test → ablation → stronger-threat diagram → adaptive-threat results → deployment interpretation**

The repeated chart grammar is a feature, not a defect:
- the reader learns the encoding once;
- the transfer scenario changes while the visual language remains stable;
- cross-scenario comparisons are therefore easier to audit.

This is almost the opposite of IS-WARS, where different causal questions require different visualization types.

## Figure / table placement

Two placements are especially instructive:

1. **Fig. 3 on p. 7** — the largest architecture diagram appears only when the reader has already absorbed the problem statement and challenges.
2. **Tables I–IV on p. 10** — the evaluation contract is compressed into a dense audit page immediately before the result sequence.

This supports a useful composition principle:
**large technical objects should appear at the point of maximum explanatory leverage, not automatically on page 1.**

## Result-page density

CARD is materially denser than IS-WARS.

Pages 11–16 devote large fractions of page area to result graphics. TDSC clearly tolerates this density because:
- the plots are systematic;
- each page advances a defined robustness axis;
- captions and prose remain legible;
- the visual grammar is reused rather than reinvented.

The lesson is not “use many plots.”
The lesson is:
**high visual density is acceptable when every panel belongs to a coherent evidence matrix.**

## Page-one lesson

CARD is a second exemplar with **no page-one hero figure**.

The first major overview figure appears on p. 2; the full method architecture waits until p. 7.

Together with IS-WARS and SMILE, this weakens any assumption that TDSC expects a graphical hero on the opening page.

## Cross-exemplar visual observation after IS-WARS + CARD + SMILE

The three completed visual audits show three legitimate TDSC visual strategies:

- **IS-WARS:** heterogeneous visuals following a physical causal chain.
- **CARD:** repeated small-multiple grammar following robustness/deployment axes.
- **SMILE:** mechanism diagrams followed by a distinct archival-extension block of implementation, timing, scaling, and application evidence.

What appears stable is not a particular figure style.

What appears stable is:
**every important visual has a specific argumentative job and is placed where that job becomes necessary.**

For DQNGuard, the final visual system should therefore be selected from the structure of its argument rather than copied from one exemplar.

