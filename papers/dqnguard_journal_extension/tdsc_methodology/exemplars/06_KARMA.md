# Exemplar 06 — KARMA: Lightweight Anomaly Detection for Industrial Control Systems via Knowledge Distillation

## Status

**COMPLETE — TECHNICAL, WRITING, SOURCE, AND 12/12 PAGE VISUAL AUDIT COMPLETE**

Primary role:
**F — compact / page-efficient TDSC article**

Secondary roles:
- E — anomaly detection
- B — efficiency / robustness-to-deployment constraints
- D — deployable security mechanism

This card analyzes KARMA as the compact TDSC exemplar in the technical set. Its value is not merely that it is short. It shows how a 12-page TDSC article can still carry a complete method, broad baseline comparison, hardware deployment evidence, real-time streaming validation, detailed ablations, operational discussion, and explicit limitations by assigning each page and each visual object a narrow rhetorical job.

No observation below becomes a final DQNGuard/TDSC heuristic until the selected exemplar set is complete and cross-exemplar synthesis is performed.

---

# 1. Bibliographic identity

**Title:** KARMA: Lightweight Anomaly Detection for Industrial Control Systems via Knowledge Distillation

**Authors:** Bedeuro Kim, Sanghak Oh, Hyoungshick Kim

**Venue:** IEEE Transactions on Dependable and Secure Computing

**Volume / issue:** Vol. 23, No. 6, November/December 2026

**Published pages:** 12153–12164

**DOI:** 10.1109/TDSC.2026.3719368

**Published article length:** 12 formatted pages including references and biographies.

The exact PDF records:
- received 28 September 2025;
- revised 3 May 2026;
- accepted 28 July 2026;
- publication 31 July 2026;
- current version 10 November 2026.

---

# 2. Source verification

Exact source identities used for this analysis from the user's transferred exemplar corpus:

- PDF SHA-256:
  `17ca213c5d5f217baacf2e3c3098f59e0c520b9a0b1d0082d0a746dcc36f9386`
- Mathpix Markdown SHA-256:
  `00f66364a074160c3cf0648c2804c2a13190d03283f8c2c77028a39387af642b`
- PDF page count: 12
- exact corpus PDF rendered locally at 200 DPI: 12 PNG pages
- every rendered PNG page visually inspected individually at readable scale: 12/12
- PDF metadata identifies TDSC 2026, Vol. 23 No. 6, DOI `10.1109/TDSC.2026.3719368`
- visible published pagination: 12153–12164
- Mathpix structure, equations, algorithm, figures, tables, Experiments, Discussion, Conclusion, references, and biographies cross-checked against the rendered pages

The exact PDF footer shows it was downloaded through University of Massachusetts Dartmouth IEEE Xplore access on 3 December 2026. The visual audit was performed from the exact PDF in `exemplars.zip`.

---

# 3. Why this exemplar was selected

KARMA fills the remaining compact/page-efficient role in the initial technical exemplar set.

It answers a concrete composition question for DQNGuard:

**How much technical and evaluation depth can a TDSC paper fit into approximately twelve published pages without becoming visually chaotic or scientifically thin?**

KARMA is useful because it contains all of the following within 12 pages:

- full Introduction and Related Work;
- a three-stage method;
- one full framework figure;
- one algorithm;
- ten numbered equations;
- three benchmark datasets;
- thirteen state-of-the-art comparison models;
- exact model-complexity analysis;
- Raspberry Pi deployment;
- real-time streaming simulation;
- latency, memory, CPU, and thermal measurements;
- a five-factor ablation program;
- eleven tables;
- Discussion with four subsections;
- explicit generalization and adversarial-evaluation limitations;
- Conclusion;
- references and biographies.

Its compactness therefore comes from **information architecture**, not from omitting scientific obligations.

---

# 4. Core security/dependability problem

KARMA frames ICS anomaly detection around a deployment contradiction:

1. modern anomaly detectors can achieve high accuracy;
2. the most accurate models are often too computationally expensive for resource-constrained ICS edge environments;
3. air-gapped or isolated ICS settings make reliance on powerful remote servers undesirable or impossible;
4. the detector must therefore preserve high detection quality while reducing model size, inference latency, and memory consumption.

The paper adds a second modeling problem:

ICS anomalies may appear as **localized deviations around distinct normal operating regions**, which motivates an RBF-based representation rather than reliance only on global statistics.

The scientific objective is therefore explicitly dual:

**accuracy + deployability.**

The paper repeatedly prevents the accuracy claim from being interpreted independently of model complexity and hardware behavior.

---

# 5. Claimed mechanism

KARMA has three stages.

## 5.1 Multi-model ensemble generation

Ten architecturally diverse base learners are trained on normal ICS data.

Their anomaly scores are concatenated with the original sensor features to form an enhanced representation:

**raw process features + diverse learned anomaly indicators.**

The teacher therefore receives a richer representation than any individual base learner.

## 5.2 RBF teacher + knowledge distillation

An RBF network operates on the enhanced feature space.

The RBF centers are selected using a data-driven elbow/curvature procedure.

The teacher transfers two kinds of information to the lightweight student:

- prediction-distribution behavior;
- projected centroid / structural information.

The student remains in the RBF architectural family but uses:
- fewer centers;
- raw input features rather than the full enhanced representation;
- drastically fewer parameters.

The MSE objective matches student outputs to the teacher's prediction distribution.

## 5.3 Standalone anomaly detection

At deployment time:

- only the student runs;
- no base learner executes;
- no teacher executes;
- anomaly scores are thresholded using a threshold derived from normal training data:
  `tau = mu + 3 sigma`.

This separation is central to the paper:
the expensive ensemble is a **training-time knowledge source**, not a runtime dependency.

---

# 6. Page count and pacing

12 pages total.

Approximate published pacing:

- **p. 1:** title, abstract, Introduction
- **p. 2:** Introduction contributions close; Related Work
- **p. 3:** Related Work closes; Section III overview; large Fig. 1 framework
- **p. 4:** Algorithm 1 + Stage 1 / RBF formulation
- **p. 5:** RBF equations, knowledge distillation, thresholded anomaly-detection setup
- **p. 6:** method closes; Experiments begin; Tables I–II
- **p. 7:** Fig. 2 + Tables III–IV; detection accuracy and complexity
- **p. 8:** Table V + Fig. 3; Raspberry Pi deployment evaluation
- **p. 9:** Table VI + Tables VII–VIII; streaming simulation and ablation
- **p. 10:** Tables IX–XI; remaining ablations; Discussion begins
- **p. 11:** Discussion, limitations/future work, Conclusion, references begin
- **p. 12:** references and biographies

The paper uses roughly eleven pages for substantive scientific content before the last page becomes references/biographies.

The most important pacing observation is that the paper does **not** create a giant isolated Results section. Method, experiments, hardware evidence, ablation, and Discussion are tightly staged so that page transitions carry the argument forward with little empty space.

---

# 7. Section architecture

## I — Introduction

The Introduction establishes:

- critical-infrastructure stakes;
- deployment/resource constraint;
- inadequacy of accuracy-only optimization;
- local anomaly-pattern motivation;
- the knowledge-distillation/RBF solution;
- exact performance and efficiency headline numbers;
- three contribution bullets.

## II — Related Work

Three compact subsections:

### A. Anomaly Detection in ICS
### B. Ensemble Learning
### C. Knowledge Distillation

The section is short and mechanism-facing.

It prepares:
- why a single model is insufficient;
- why ensembles help;
- why runtime ensembles are expensive;
- why distillation is a plausible bridge.

## III — Overview of KARMA

This is the entire method block.

It contains:

- Fig. 1 full framework;
- Algorithm 1 full procedure;
- A. Multi-Model Ensemble Generation;
- B. Knowledge Distillation;
- C. Anomaly Detection.

There is no separate Background section.

## IV — Experiments

### A. Experiment Setups
### B. Experiment Results
### C. Performance Evaluation on Raspberry Pi
### D. Ablation Study

This compact hierarchy covers both accuracy and deployability.

## V — Discussion

### A. Effectiveness of the Distillation Strategy
### B. Model Deployment and Evaluation Rigor
### C. Alert Attribution and Operational Usability
### D. Applicability, Generalization, and Future Work

## VI — Conclusion

A short contribution-centered landing.

---

# 8. Page-1 framing

Page 1 contains **no figure**.

The entire page is devoted to:

- abstract;
- deployment problem;
- method motivation;
- RBF/locality rationale;
- headline accuracy;
- headline model-size reduction;
- headline Raspberry Pi latency/memory.

The page therefore makes the paper's governing tradeoff unmistakable before any diagram appears:

**high-performing anomaly detection is insufficient if it cannot run where the ICS requires it to run.**

The Introduction also gives the actual endpoint metrics very early:
- F1 on three datasets;
- parameter count;
- inference time;
- memory.

This is unusually concrete.

Transfer candidate:
**a compact TDSC paper can use page 1 entirely for the problem/claim contract when the major visual is more useful as the opening of the method.**

---

# 9. Threat/system model placement

KARMA does **not** contain a dedicated threat-model section.

This is an important negative observation.

The security/deployment boundary is instead distributed across:

- Introduction:
  air-gapped/resource-constrained ICS setting;
- experimental setup:
  normal-only training and benchmark attack data;
- deployment section:
  Raspberry Pi as an edge-device proxy;
- Discussion:
  alert fatigue, deployment rigor, applicability;
- limitations:
  future evaluation against stealthy attack-aware adversarial manipulation.

The article is therefore not organized as an attack-mechanism/security-protocol paper.

Its dependability claim is primarily:

**can accurate ICS anomaly detection remain operationally feasible under edge-device constraints and realistic evaluation semantics?**

Transfer warning:
DQNGuard should not infer that a formal threat/security boundary is unnecessary merely because KARMA lacks a dedicated threat-model section. DQNGuard's true-unknown quarantine and target-blind information boundary are central to its claim and require explicit treatment.

---

# 10. Method exposition sequence

The method follows a compact dependency chain.

1. Establish that high-performing models are too expensive for deployment.
2. Introduce the three-stage framework in Fig. 1.
3. Give the complete procedure in Algorithm 1.
4. Define base-learner anomaly scores.
5. Construct the enhanced feature representation.
6. Explain why local RBF responses are appropriate for ICS operating regions.
7. Select RBF centers through the elbow/curvature criterion.
8. Define distance and Gaussian basis activation.
9. Define the RBF output.
10. Define prediction-distribution distillation.
11. Project teacher centroid information into the student's input space.
12. Define the normal-only anomaly threshold.
13. State that deployment requires only the student.

The reader therefore sees the global structure before the equations.

This is crucial to the paper's density:
the formalism is compact because the high-level dependency graph has already been established visually.

---

# 11. Equation and algorithm staging

The paper includes one algorithm and ten numbered equations.

## Algorithm 1

Algorithm 1 is unusually large relative to the article length.

It gives the complete KARMA procedure:

- train base learners;
- generate enhanced training representation;
- train teacher;
- distill to student;
- optimize threshold;
- deploy student on test data.

Its rhetorical job is to make the training/runtime separation auditable in one object.

## Equations

The equations define:

- base-learner anomaly score;
- enhanced feature vector;
- elbow curvature;
- optimal cluster count;
- center distance;
- Gaussian RBF activation;
- RBF output;
- MSE distillation loss;
- centroid projection;
- final anomaly decision.

No equation is introduced in the Introduction.

The method overview precedes all formal detail.

Transfer candidate:
**when page budget is tight, one well-designed algorithm can replace repeated prose by making the full mechanism lifecycle auditable.**

---

# 12. Experimental design exposition

The setup is compact but concrete.

## Datasets

- SWaT
- WADI
- BATADAL

The paper explicitly explains why these are not merely three interchangeable water datasets:
they represent different physical processes/topological complexity.

## Metric semantics

The paper uses:

- point-wise F1;
- precision;
- recall.

Critically, it explicitly avoids standard point-adjustment because that evaluation can overestimate detection accuracy by crediting an entire anomalous window when only one point is detected.

This evaluation choice becomes part of the Discussion's deployment-rigor argument.

## Baselines

Thirteen state-of-the-art models are evaluated.

Ten serve as base learners spanning:
- forecasting;
- graph;
- reconstruction;
- sequence;
- transformer paradigms.

Three additional high-performing methods are used only as external comparison baselines:
- D3R;
- QuoVadisTAD;
- InterFusion.

The paper explains why those three are not included in the ensemble.

## Implementation

The paper records:
- Keras / TensorFlow;
- Python 3.8;
- Intel Xeon CPU;
- NVIDIA Tesla V100-PCIe;
- grid-search ranges;
- activation-function choices;
- optimizer choices.

---

# 13. Metric hierarchy

KARMA has a very clear two-axis hierarchy.

## Detection quality

Primary:
**point-wise F1**

Supporting:
- precision;
- recall.

Headline student F1:
- SWaT: 0.883
- WADI: 0.875
- BATADAL: 0.897

## Computational/deployment cost

- parameter count;
- FLOPs;
- inference time;
- inference-time variance;
- memory usage;
- CPU temperature;
- streaming latency;
- CPU utilization;
- memory growth.

The abstract and Introduction present both axes together.

The article never allows the reader to forget that its claim is:

**accuracy under a resource constraint.**

This is one of its strongest transferable composition patterns.

---

# 14. Figure inventory and rhetorical jobs

KARMA uses only **three figures**.

That is one of the defining features of its page efficiency.

## Fig. 1 — Overall KARMA framework

Location:
page 3, spanning most of the upper page.

Rhetorical job:
**explain the complete training-to-deployment lifecycle in one visual.**

It shows:

1. multi-model ensemble generation;
2. teacher RBF;
3. knowledge distillation;
4. student RBF;
5. standalone anomaly detection.

It also makes the most important runtime distinction visible:
the test path goes directly to the student rather than through the ensemble.

This is the paper's single true hero figure.

## Fig. 2 — Elbow curves

Location:
page 7.

Rhetorical job:
**justify the number of RBF centers as a data-driven model choice.**

The figure exists because the shape/trend matters more than exact tabular values.

## Fig. 3 — Raspberry Pi CPU temperature over time

Location:
page 8.

Rhetorical job:
**show sustained thermal behavior during deployment testing.**

A time-series plot is appropriate because thermal stability over time cannot be conveyed adequately by one scalar.

### Visual-system lesson

The paper does not create figures for:
- main detection accuracy;
- model complexity;
- latency/memory;
- streaming results;
- base-learner count;
- feature ablation;
- loss function;
- RBF-center ablation;
- distillation-strategy comparison.

Those become tables because exact values are the main evidence.

The visual grammar is therefore:

**mechanism → parameter-selection trend → sustained hardware behavior.**

Everything else is exact-value evidence.

---

# 15. Table inventory and rhetorical jobs

KARMA contains **eleven tables**.

The article is unusually table-heavy, but the tables have distinct jobs.

## Table I — Dataset statistics

Job:
make dimensions, training/test size, and anomaly prevalence auditable.

## Table II — Base-learner paradigms

Job:
show architectural diversity in the ensemble and explain why it is not ten versions of the same model.

## Table III — Detection accuracy comparison

Job:
give exact F1 / precision / recall across thirteen baselines and KARMA teacher/student.

This is the main accuracy result.

## Table IV — Model complexity analysis

Job:
pair accuracy claims with parameter-count/FLOP evidence.

## Table V — Raspberry Pi testing time and memory

Job:
give exact latency mean/std and memory usage on deployable models.

## Table VI — Real-time streaming simulation

Job:
give exact sustained-operation metrics:
- mean latency;
- std latency;
- 99th percentile;
- sampling headroom;
- mean/peak CPU;
- memory growth.

## Table VII — Number of base learners

Job:
show marginal benefit and convergence as ensemble size increases.

## Table VIII — Feature representation and meta-learner configuration

Job:
separate the benefit of:
- raw features;
- anomaly-score features;
- enhanced features;
- RBF versus MLP meta-learner.

## Table IX — Loss-function ablation

Job:
justify MSE for distillation.

## Table X — Number of RBF centers

Job:
verify empirically that the selected cluster count is performance-relevant.

## Table XI — Distillation-strategy comparison

Job:
compare the proposed strategy with average and weighted ensemble-distillation alternatives.

### Table-system lesson

The tables are not ornamental summaries.

They collectively answer:

- what data?
- what model diversity?
- how accurate?
- how expensive?
- does it run on hardware?
- does it sustain streaming?
- which components matter?
- which hyperparameters matter?
- which distillation strategy matters?

This is a compact-paper design pattern:
**use tables as audit surfaces.**

---

# 16. Results progression

The Results/evaluation sequence is compact but logically ordered.

1. **Choose RBF centers**
   - Fig. 2.

2. **Establish detection accuracy**
   - Table III.

3. **Establish model complexity**
   - Table IV.

4. **Establish edge-device runtime feasibility**
   - Table V + Fig. 3.

5. **Establish continuous streaming feasibility**
   - Table VI.

6. **Attribute performance to the number of base learners**
   - Table VII.

7. **Separate feature-representation benefit from meta-learner benefit**
   - Table VIII.

8. **Test distillation-loss choice**
   - Table IX.

9. **Test RBF-center count**
   - Table X.

10. **Compare distillation strategies**
    - Table XI.

11. **Interpret the tradeoff and deployment boundary**
    - Discussion.

The paper therefore moves from:

**does it work?**
→ **is it small?**
→ **does it actually run?**
→ **does it remain stable in streaming operation?**
→ **why does it work?**
→ **which choices matter?**
→ **where does the claim stop?**

---

# 17. Compactness strategy

KARMA's strongest role in this corpus is explaining how to fit substantial evidence into twelve pages.

The compactness comes from several visible choices.

## 17.1 One main architecture figure

The entire method lifecycle is compressed into Fig. 1.

There is no separate figure for:
- teacher architecture;
- student architecture;
- distillation flow;
- thresholding flow.

## 17.2 One algorithm for the lifecycle

Algorithm 1 replaces repeated training/deployment prose.

## 17.3 Tables carry exact evidence

Most result objects are tables rather than separate plots.

## 17.4 Method and experiment transitions share pages

Examples:

- page 6 closes method and begins Experiments;
- page 10 closes ablation and begins Discussion;
- page 11 closes Discussion, gives Conclusion, and begins references.

## 17.5 No redundant visual restatement

Detection accuracy appears once as a primary table.
Complexity appears once as a primary table.
Deployment metrics appear in dedicated tables.

## 17.6 Discussion is substantive but compressed

Four clearly named Discussion subsections occupy roughly one page rather than becoming a multi-page restatement of Results.

The paper is dense, but its density is mostly **semantic**, not decorative.

---

# 18. Raspberry Pi deployment evidence

This is a major part of the article rather than a one-paragraph efficiency claim.

The deployment evaluation uses a Raspberry Pi 4 with 4 GB RAM.

The paper explicitly states that it is a proxy for resource-constrained ICS edge computing, not a bare-metal PLC or centralized SCADA server.

Only models that fit the device are evaluated in the hardware comparison.

The paper reports that some larger baselines exceed available memory, which itself becomes deployment evidence.

For KARMA student:

- inference is approximately 1 ms/sample in the batch-style device evaluation;
- memory is below 0.33 MB across the three benchmark datasets;
- latency standard deviation remains below about 0.55 ms;
- CPU temperature remains below 55 °C across the evaluated datasets.

This evidence supports the paper's governing claim:
the student is not merely theoretically smaller; it is practically deployable on constrained hardware.

---

# 19. Real-time streaming simulation

KARMA goes beyond batch inference timing.

It replays SWaT and WADI one sample at a time at their native one-second rate on the Raspberry Pi.

Reported metrics include:

- SWaT mean latency: 0.147 ms/sample;
- WADI mean latency: 0.188 ms/sample;
- 99th-percentile latency below 0.35 ms;
- sampling headroom above 99.8%;
- mean CPU utilization below 25%;
- peak CPU below 35%;
- memory growth below 5.4 MB.

The paper explains why these streaming numbers are lower than its batch-style numbers:
the model is loaded once and only forward-pass time is measured.

This is good dependability writing because it explains a potentially confusing metric difference rather than leaving the reader to infer it.

The paper also states the limitation:
the streaming evaluation uses replayed benchmark data, not live physical-testbed streams.

---

# 20. Ablation structure

The ablation program is unusually large relative to a 12-page paper.

It tests five major factors:

1. number of base learners;
2. feature representation;
3. RBF versus MLP meta-learner;
4. loss function;
5. number of RBF centers;
6. proposed distillation strategy versus average/weighted alternatives.

The structure is particularly useful because it distinguishes:

**what gives the model accuracy**
from
**what gives the model compactness.**

The paper reports that enhanced feature construction is the primary driver of accuracy improvement, while the RBF meta-learner provides complementary refinement and compact parameterization.

That is stronger than treating every component as equally responsible.

Transfer candidate:
**an ablation section should identify dominant versus secondary mechanisms, not merely show that removing each component lowers a number.**

---

# 21. Evaluation-rigor argument

KARMA explicitly turns metric definition into part of its dependability claim.

The paper rejects point-adjusted anomaly scoring because it can credit an entire anomaly segment when only one point was correctly detected.

Instead it uses a point-wise F1 calculation without that adjustment.

This decision is repeated in the Discussion as evidence that the reported deployment performance is not artificially optimistic.

Transfer candidate for DQNGuard:
**metric semantics should be defended when a common evaluation convention could make the claimed operating performance look better than the real deployment behavior.**

For DQNGuard, the analogue is not necessarily a new metric.
It is making the semantics of Unknown F1, Known rejection, OSR macro-F1, target quarantine, and cross-fitted selection unambiguous enough that a reviewer cannot mistake leakage or over-rejection for genuine open-world performance.

---

# 22. Operational usability

The Discussion connects precision to operator burden.

It identifies false-positive-driven **alert fatigue** as a practical barrier.

It argues that high precision reduces unnecessary operator load.

The paper also interprets RBF centers as a possible attribution signal:
an anomalous sample's deviation from learned normal operating regions may help identify which operational region/sensor groups are implicated.

Importantly, it does **not** claim to have built the HCI/dashboard.

It explicitly says that interface design is outside scope.

This is disciplined boundary-setting:
the paper explains why the representation may support an operational task without claiming an unevaluated end-to-end user system.

---

# 23. Limitations and future work

The paper's limitations are concrete.

It acknowledges that:

- evaluation uses three water-centric ICS benchmarks;
- wider continuous-process domains such as power grids and oil refineries remain to be tested;
- resilience against stealthy, attack-aware adversarial manipulation is not yet established;
- physically plausible adversarial perturbations would require a dedicated evaluation;
- the current Raspberry Pi streaming experiment uses replayed benchmark data rather than a live physical ICS stream.

The adversarial limitation is especially useful.

The article does **not** claim robustness to attacks it did not evaluate.

It explains why the RBF architecture may have a different attack surface from reconstruction-based detectors, then explicitly leaves systematic adversarial evaluation to future work.

Transfer:
**a strong compact paper can state a meaningful untested security boundary without reopening the entire study.**

---

# 24. Reproducibility

The paper exposes several reproducibility surfaces:

- public source-code repository in the contribution list;
- exact datasets;
- exact base learners;
- base-learner paradigm table;
- implementation stack;
- hyperparameter search ranges;
- metric semantics;
- statistical threshold rule;
- RBF-center selection procedure;
- model-complexity evidence;
- hardware platform;
- real-time streaming protocol.

The article does not dump implementation internals into prose.

It prioritizes the details required to reproduce the mechanism and evaluate the deployment claim.

---

# 25. Writing style

## Strengths

- claim is concrete from the abstract onward;
- deployment constraint is treated as a scientific objective, not a footnote;
- headline numbers are given early;
- one framework figure makes the method lifecycle legible;
- exact evidence is pushed into compact tables;
- experimental metric semantics are explicitly defended;
- hardware evidence is explained rather than merely listed;
- ablations identify dominant versus secondary contributors;
- Discussion is organized around scientific/deployment questions, not a Results recap;
- limitations are specific;
- Conclusion lands on the accuracy/efficiency synthesis.

## Weaknesses

- some Introduction claims are repetitive;
- the method is equation-dense across pages 4–5;
- table density is high and could fatigue readers if the tables were less clearly differentiated;
- some “state-of-the-art” language is repeated;
- page 10 is visually dense with three tables plus the start of Discussion;
- the article has no dedicated threat-model section, which would be inappropriate to copy blindly for a paper whose contribution depends on an explicit information/security boundary.

Transfer:
**emulate the information economy, not the maximum density.**

---

# 26. Conclusion landing

The Conclusion is short.

It returns to:

- knowledge distillation;
- state-of-the-art F1;
- 16.5 K parameters;
- sub-1.12-ms inference;
- sub-0.33-MB memory;
- resource-constrained ICS deployment.

The final sentence states the larger implication:
accurate and efficient anomaly detection is feasible under high-dimensional, attack-rich, latency-constrained ICS conditions.

The article does not end on its future-work paragraph.

---

# 27. Completed 12-page visual audit

## p. 1

Title, abstract, and Introduction only.

No figure.

The page establishes the accuracy-versus-deployability contract and begins the RBF/locality rationale.

## p. 2

Introduction completes:
- headline accuracy/efficiency;
- contribution bullets.

Related Work begins and occupies roughly half the page.

Still no figure.

The paper has spent two full pages defining the problem and literature position before showing the architecture.

## p. 3

Fig. 1 dominates the upper half of the page.

Related Work closes below the figure on the left.
Section III Overview begins below/right.

The figure is the paper's true hero and shows the whole training-to-deployment lifecycle.

## p. 4

Algorithm 1 fills most of the left column.

The right column begins Multi-Model Ensemble Generation and the RBF mathematical formulation.

This is the most procedure-heavy page.

## p. 5

Equation-dense method continuation.

RBF distance/activation/output are completed.
Knowledge Distillation occupies the middle.
Anomaly Detection begins at lower right.

No decorative figures interrupt the derivation.

## p. 6

Table I and Table II sit across the top.

The anomaly-decision equation closes the method in the left column.

Section IV Experiments begins immediately below.

The page transitions from mechanism to data/baselines without a separator page or wasted white space.

## p. 7

Fig. 2 occupies the upper-left.

Table III occupies the upper-right.
Table IV sits beneath it.

The rest of the page interprets cluster choice, detection accuracy, and model complexity.

This is a strong compact-result page:
trend/choice in a figure; exact performance/cost in tables.

## p. 8

Table V spans the upper-left.
Fig. 3 sits below it.

The text moves into Raspberry Pi deployment.

The right column is almost entirely interpretation of latency, memory, thermal behavior, and streaming methodology.

The page converts the “lightweight” claim into physical-hardware evidence.

## p. 9

Table VI sits upper-left.

Tables VII and VIII occupy the upper-right.

The left text closes streaming simulation and begins Ablation Study.

The right text analyzes base-learner count and feature/meta-learner effects.

Again, exact-value tables replace multiple result plots.

## p. 10

Tables IX and X occupy the upper-left.

Table XI occupies the upper-right.

The page completes:
- loss-function ablation;
- RBF-center ablation;
- distillation-strategy comparison.

Section V Discussion begins in the lower-right.

This is the densest table page in the paper.

## p. 11

Discussion occupies most of the page.

Subsections cover:
- distillation effectiveness;
- deployment/evaluation rigor;
- alert attribution;
- applicability/generalization/future work.

Section VI Conclusion appears mid-right.
References begin below.

The paper gives substantive limitations before the conclusion, then lets the conclusion restore the primary significance.

## p. 12

References continue in the left/top-right.
Author biographies and portraits fill the remainder.

No new scientific argument.

---

# 28. Visual grammar

KARMA's visual grammar is unusually sparse:

**full mechanism lifecycle**
→ **RBF-center selection trend**
→ **hardware thermal stability**

Everything else is table-driven.

That is an important contrast with RearView, CARD, and the Perception-Aware paper.

KARMA demonstrates that TDSC does **not** require a large number of figures when the evidence is inherently exact-value/comparison heavy.

The criterion is rhetorical job, not figure count.

---

# 29. DO EMULATE

1. **Treat deployment cost as a co-equal scientific objective when it is part of the claim.**
2. **Use one comprehensive mechanism figure instead of several partially redundant architecture figures.**
3. **Let the framework figure establish the lifecycle before equations.**
4. **Use one algorithm when it can make the full procedure auditable.**
5. **Use tables aggressively for exact-value comparisons.**
6. **Reserve figures for mechanism or trends whose shape matters.**
7. **State metric semantics explicitly when common evaluation practice can inflate results.**
8. **Separate accuracy evidence from efficiency evidence, then reconnect them in the claim.**
9. **Use real hardware when the paper's contribution includes deployability.**
10. **Explain discrepancies between different timing protocols.**
11. **Use ablations to identify dominant versus secondary sources of improvement.**
12. **Let Discussion handle operational usability and deployment boundaries rather than repeat Results.**
13. **State important untested security conditions as limitations rather than implying robustness.**
14. **End on the supported significance rather than future work.**
15. **Use page transitions efficiently; do not spend a page merely introducing a new section.**

---

# 30. DO NOT TRANSFER

1. Do not imitate KARMA's table count mechanically.
2. Do not compress DQNGuard until reviewer-critical explanation becomes opaque.
3. Do not eliminate the explicit information-quarantine/security boundary merely because KARMA has no formal threat-model section.
4. Do not add hardware or latency experiments to DQNGuard without a genuine separately authorized evidence gap.
5. Do not force every exact result into a table if a heatmap/geometry plot answers the reviewer question better.
6. Do not pack multiple tables on a page unless their rhetorical jobs remain immediately distinguishable.
7. Do not use “state-of-the-art” repetition as a substitute for mechanism significance.
8. Do not claim deployment robustness against attacks that were not evaluated.
9. Do not assume a 12-page target requires twelve pages at all costs; information density should follow the argument.
10. Do not hide a cost metric behind the headline accuracy metric.

---

# 31. Provisional transferable heuristic candidates

These remain provisional until cross-exemplar synthesis.

### H-KARMA-1 — Compactness should come from information architecture, not missing scientific obligations

KARMA still contains method, implementation, accuracy, complexity, hardware deployment, streaming, ablation, Discussion, and limitations inside 12 pages.

### H-KARMA-2 — One comprehensive framework figure can replace multiple partial mechanism figures

The training-time ensemble, teacher, distillation, student, and runtime path all live in Fig. 1.

### H-KARMA-3 — Exact-value evidence belongs naturally in tables

Eleven tables carry most of the evaluation without producing an eleven-figure result catalog.

### H-KARMA-4 — Reserve figures for mechanism and trends

Only the lifecycle, elbow shape, and thermal time series become figures.

### H-KARMA-5 — Metric-definition rigor can be part of the dependability argument

The rejection of point-adjusted scoring is treated as a reason to trust the reported deployment performance.

### H-KARMA-6 — Accuracy and practical cost should be paired from the abstract onward when both define success

KARMA repeatedly couples F1 with parameters, latency, and memory.

### H-KARMA-7 — A hardware claim deserves hardware evidence

The lightweight claim is validated on a Raspberry Pi, including streaming and thermal behavior.

### H-KARMA-8 — Explain protocol-dependent metric differences

The paper explicitly explains why streaming forward-pass latency is lower than batch-style per-invocation latency.

### H-KARMA-9 — Ablations should identify the main causal contributor

Enhanced feature representation is identified as the primary accuracy driver; the RBF meta-learner provides complementary refinement and compactness.

### H-KARMA-10 — A Discussion can be short and still do real work

Deployment rigor, alert burden, attribution, generalization, and adversarial limits are handled in clearly separated subsections.

### H-KARMA-11 — Important untested attack conditions should remain explicit boundaries

The paper does not convert architectural intuition into an unevaluated adversarial-robustness claim.

### H-KARMA-12 — Twelve pages can support a complete TDSC argument when every visual/table has one job

Page efficiency is a rhetorical-design problem before it is a formatting problem.

---

# 32. Specific transfer to DQNGuard

KARMA is useful primarily for **compression discipline**, not for changing DQNGuard's science.

## 32.1 Mechanism figure

DQNGuard's final selector figure should aim for KARMA Fig. 1's economy:

- inherited DQNGuard path;
- candidate surrogate information;
- confidence-space geometry;
- feature-space geometry;
- selector decision;
- true-unknown quarantine.

If all of those can be made legible in one framework figure, separate partial architecture figures may be unnecessary.

## 32.2 Table-versus-figure decisions

KARMA strongly supports the principle:

- heatmaps/regime maps when spatial/trend structure is the claim;
- tables when exact comparison values are the claim.

For DQNGuard:
- target–surrogate dependence is inherently spatial and should remain visual;
- exact selector/comparator summaries may belong in compact tables;
- replicated operating metrics should not automatically become one plot each.

## 32.3 Metric semantics

KARMA's point-adjustment discussion is analogous to DQNGuard's need to define:

- Unknown F1;
- Known rejection;
- OSR macro-F1;
- cross-fitting;
- target-blind selection;
- true-unknown quarantine.

The reader should understand exactly what information and outcomes are allowed into each stage.

## 32.4 Compact Results architecture

DQNGuard may not need the number of visuals currently present in the recomposed draft.

A compact TDSC Results sequence could preserve only objects with distinct reviewer jobs:

1. prove fixed-surrogate dependence;
2. show final selector operating performance;
3. expose the confidence/feature switching mechanism;
4. quantify residual failure/regret;
5. provide exact metric summaries in tables;
6. discuss robustness and deployment boundaries in prose.

The final selection should be decided only after cross-exemplar synthesis.

## 32.5 Discussion

KARMA reinforces that the Discussion should not restate every result.

For DQNGuard, Discussion should instead answer:

- what target-blind surrogate selection changes operationally;
- what Known rejection costs;
- why true-unknown quarantine matters;
- what residual target/surrogate dependence remains;
- what conditions were not evaluated;
- what deployment claims are and are not supported.

No new experiment is implied.

---

# 33. Final exemplar card

**Role:** compact/page-efficient TDSC exemplar with anomaly-detection and deployment relevance.

**Strongest lesson:** a 12-page TDSC article can still be scientifically complete if the paper uses one comprehensive mechanism figure, compact exact-value tables, disciplined transitions, and a reviewer-question-driven evidence sequence.

**Composition pattern:** deployment contradiction → compact Related Work → one framework figure → one lifecycle algorithm → equations → concise setup → accuracy → complexity → hardware deployment → streaming → ablations → short operational Discussion → Conclusion.

**Visual pattern:** only three figures, eleven tables. Figures carry mechanism/trend/time-series behavior; tables carry exact comparisons and ablations.

**Best DQNGuard transfer:** use visual space only where spatial/mechanistic structure matters, use tables for exact metric comparisons, and treat the 12-page target as an information-budget problem rather than a reason to preserve every existing figure.

**Primary warning:** KARMA's density is successful because its objects are nonredundant. Copying the density without the same rhetorical discipline would make DQNGuard harder to review.

---

# 34. Verification manifest

- exact TDSC PDF: verified
- DOI: verified from PDF metadata and first page
- volume/issue/page range: verified
- PDF page count: 12
- PDF SHA-256: `17ca213c5d5f217baacf2e3c3098f59e0c520b9a0b1d0082d0a746dcc36f9386`
- Mathpix Markdown SHA-256: `00f66364a074160c3cf0648c2804c2a13190d03283f8c2c77028a39387af642b`
- Mathpix beginning/end: verified
- section hierarchy: verified
- equations: verified
- Algorithm 1: verified
- figures: 3, cross-checked
- tables: 11, cross-checked
- exact PDF rendered locally at 200 DPI: verified
- every rendered PNG visually inspected individually: 12/12
- page-1 framing: verified
- method staging: verified
- experimental setup: verified
- baseline organization: verified
- metric semantics: verified
- detection/complexity results: verified
- Raspberry Pi evaluation: verified
- streaming simulation: verified
- ablation structure: verified
- deployment/evaluation-rigor Discussion: verified
- generalization/adversarial limitations: verified
- Conclusion landing: verified

**Exemplar 06 completion gate: PASS.**
