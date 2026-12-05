# Exemplar 05 — RearView: Secure Two-Stage Malicious Traffic Identification With Dynamic Relationship Awareness

## Status

**COMPLETE — TECHNICAL, WRITING, SOURCE, AND 16/16 PAGE VISUAL AUDIT COMPLETE**

Primary role:
**E — intrusion / anomaly detection**

Secondary roles:
- B — robustness / adversarial stress testing
- D — security mechanism / system design
- F — page-efficient TDSC composition

This card analyzes RearView as a TDSC exemplar for how a modern ML-based detector is framed as a dependable security system rather than as a benchmark-only classifier. It is exemplar-specific analysis only. No observation below becomes a final DQNGuard/TDSC heuristic until the selected exemplar set is complete and cross-exemplar synthesis is performed.

---

# 1. Bibliographic identity

**Title:** RearView: Secure Two-Stage Malicious Traffic Identification With Dynamic Relationship Awareness

**Authors:** Peng Fang, Ziming Zhao, Ziqi Yang, Yixin Jiang, Wenqian Xu, Zhihong Liang, Fan Zhang

**Venue:** IEEE Transactions on Dependable and Secure Computing

**Volume / issue:** Vol. 23, No. 6, November/December 2026

**Pages:** 12165–12180

**DOI:** 10.1109/TDSC.2026.3720570

**Published article length:** 16 formatted pages including references and biographies.

The IEEE Computer Society issue table of contents independently confirms the article identity and page range in TDSC Vol. 23, No. 6.

---

# 2. Source verification

Exact source identities used for this analysis from the user's transferred exemplar corpus:

- PDF SHA-256:
  `e1391f934ef0287fd3ebec5d404c9414d19b869f74b07606002f5d006e054f12`
- Mathpix Markdown SHA-256:
  `36783948b54e8d0baf2ba174ff95731ff34c227542acda1cb15386432577255b`
- PDF page count: 16
- exact corpus PDF rendered locally at 200 DPI: 16 PNG pages
- every rendered PNG page visually inspected individually at readable scale: 16/16
- PDF metadata identifies TDSC 2026, Vol. 23 No. 6, DOI `10.1109/TDSC.2026.3720570`
- visible first-page publication information gives received 14 March 2026, revised 9 June 2026, accepted 27 July 2026, publication 4 August 2026, current version 10 November 2026
- Mathpix section hierarchy, equations, algorithms, figures, tables, Results, Discussion, and Conclusion cross-checked against the rendered pages

The source PDF is the published IEEE article downloaded through the user's University of Massachusetts Dartmouth access. The visual audit was performed from the exact PDF in `exemplars.zip`, not from a search-engine preview.

---

# 3. Why this exemplar was selected

RearView fills the exemplar-set role that remains most directly relevant to DQNGuard's operating problem:

**how TDSC turns a machine-learning detector into a dependability/security argument involving false positives, false negatives, adversarial stress, latency, memory, deployment boundaries, and operational burden.**

It is particularly valuable because its headline metric is not allowed to stand alone. The paper deliberately connects detection quality to:

- false-positive rate;
- false-negative rate;
- adversarial mimicry;
- data pollution;
- IP randomization;
- coordinated multi-flow evasion;
- threshold behavior;
- latency;
- module-level runtime;
- memory;
- deployment/update strategy;
- remaining false-positive burden.

This is structurally close to DQNGuard's need to pair unknown-detection performance with known-rejection cost and to show that the selector remains dependable across target/surrogate conditions rather than only reporting a favorable aggregate score.

---

# 4. Core security/dependability problem

RearView frames malicious-traffic detection as a conflict between two inadequate extremes.

## Lightweight intra-flow detection

Advantages:
- fast;
- scalable;
- inexpensive.

Failure:
- service heterogeneity creates feature ambiguity;
- attackers can mimic benign intra-flow behavior;
- one global benign model obscures service-specific normality.

## Graph-based inter-flow detection

Advantages:
- captures relationships between sessions;
- exposes coordinated attack behavior.

Failure:
- static graph construction is expensive;
- global reconstruction creates latency and memory overhead;
- supervised graph models depend on scarce attack labels;
- static snapshots adapt poorly to changing traffic.

The Introduction compresses the problem into an operational “iron triangle”:

- high detection fidelity;
- low latency;
- adaptation to high-throughput dynamic traffic.

The proposed solution is therefore not “a more accurate classifier.” It is a **two-stage asymmetric filtering system** that assigns different computational work to different traffic.

---

# 5. Claimed mechanism

RearView has two major stages.

## Stage 1 — Conditional Single-Flow Screening

The first stage uses:

- service-specific grouping;
- Attention-augmented Variational Autoencoders;
- benign-only learning;
- reconstruction and latent-space signals;
- KDE-based probabilistic anomaly scoring.

Its purpose is to rapidly suppress clearly benign traffic while preserving suspicious traffic for deeper analysis.

The service identity is based on a triplet:

`(ip, port, protocol)`.

An autonomous graph-pruning algorithm discovers persistent service-side triplets when they are not preconfigured.

## Stage 2 — Relationship-Aware Graph Refinement

The second stage uses:

- a bounded FIFO streaming cache;
- incremental dynamic session graphs;
- Stage-1 anomaly probabilities as priors;
- anomaly-weighted GraphSAGE aggregation;
- DGI-style self-supervised global/local alignment;
- edge embeddings;
- CBLOF-based outlier detection.

The conceptual shift is:

**individual-flow statistical evidence**
→ **relational evidence across suspicious sessions**.

The cache and trigger conditions are not implementation footnotes. They are central to the dependability claim because they bound resource consumption and keep Stage 2 dormant during routine benign traffic.

---

# 6. Page count and pacing

16 pages total.

Approximate published pacing:

- **p. 1:** title, abstract, Introduction, first empirical problem figure
- **p. 2:** full-width architecture figure, second gap, contributions, start Related Work
- **p. 3:** Related Work, Threat Model and Design Goals
- **pp. 4–7:** core method — two-stage architecture, service grouping, VAE, scoring, dynamic graph, anomaly-weighted GraphSAGE-DGI
- **p. 8:** end method, hyperparameters, experimental setup, start performance evaluation
- **p. 9:** main performance table, FPR/FNR figure, start robustness evaluation
- **pp. 10–12:** adversarial robustness, custom CrossAttack scenario, ablations, threshold sensitivity
- **p. 13:** remaining sensitivity, latency/module overhead, memory, start Discussion
- **p. 14:** deployment/update discussion, limitations/future work, Conclusion, start references
- **p. 15:** references
- **p. 16:** remaining references and author biographies

The substantive paper is therefore roughly fourteen pages, with the final two pages dominated by references and biographies.

A striking feature is that the paper does not reserve a tiny terminal block for evaluation. More than one-third of the substantive article is devoted to performance, robustness, ablation, sensitivity, efficiency, and deployment interpretation.

---

# 7. Section architecture

## I — Introduction

Establishes:
- enterprise threat context;
- real-time dependability requirement;
- two concrete deficiencies in existing detectors;
- empirical feature-overlap evidence;
- the two-stage RearView solution;
- four contribution bullets.

## II — Related Work

Three categories:
- intra-flow feature-based attack detection;
- graph-based attack detection;
- self-supervised learning and graph representation.

The section is organized around limitations that map directly to later mechanism choices.

## III — Threat Model and Design Goals

Defines adversary behaviors including:
- traffic morphing/mimicry;
- strategic feature perturbation;
- stealthy anomalies;
- training-data poisoning;
- adversarial inference manipulation.

Design goals then require:
1. applicability to encrypted and unencrypted traffic;
2. real-time high-speed processing;
3. unsupervised detection of previously unseen attacks.

## IV — Design Details of RearView

### A. Overview
### B. Stage 1: Conditional Single-Flow Screening
### C. Stage 2: Relationship-Aware Graph Refinement

The method section is large but structurally simple because every formal component belongs to one of two stages.

## V — Evaluation

### A. Experiment Setup
### B. Performance Evaluation
### C. Robustness Evaluation
### D. Ablation Study
### E. Computational Efficiency Evaluation

This is a particularly useful TDSC Results organization for DQNGuard.

## VI — Discussion and Limitations

Covers:
- base-rate false-positive burden;
- deployment/update behavior;
- scaling strategies;
- residual limitations;
- future technical directions.

## VII — Conclusion

Returns to the throughput-versus-relational-depth tension and the architectural solution.

---

# 8. Page-1 framing

Page 1 is unusually instructive.

It does **not** place the full system architecture on the first page.

Instead it uses Fig. 1 as empirical evidence for the problem:
a 3-D distribution of malicious-versus-benign intra-flow similarity across datasets.

The page therefore works in this order:

1. operational threat context;
2. requirement for dependable, real-time detection;
3. “iron triangle” framing;
4. first failure mode — feature ambiguity / mimicry;
5. empirical evidence that the ambiguity actually occurs;
6. transition toward the second failure mode.

The architecture figure appears at the top of page 2 after the problem has been established.

Transfer candidate:
**the earliest figure can prove the problem before the architecture figure explains the solution.**

For DQNGuard, the target–surrogate dependency matrix may be more valuable as an early “problem-evidence” object than as a late Results artifact if the final TDSC architecture supports that placement.

---

# 9. Architecture figure placement

Fig. 2 spans nearly the full text width at the top of page 2.

It is the paper's true mechanism hero.

It compresses the entire system into six reader-visible steps:

1. service-centric personalized grouping;
2. Attention-VAE modeling;
3. KDE anomaly scoring;
4. dynamic session graph construction;
5. anomaly-weighted GraphSAGE-DGI;
6. anomaly detection.

The figure is introduced only after the Introduction has already established why both a lightweight filter and a deeper relational stage are needed.

This creates a strong dependency:

**failure mode → architectural response → contribution bullets.**

The hero is therefore not decorative. It is the visual answer to the two-gap Introduction.

---

# 10. Threat model and design-goal placement

Threat model placement is compact and early:

- Related Work closes on page 3;
- Section III immediately states adversary capabilities;
- design goals follow in the same section;
- Section IV then begins the mechanism.

This is efficient because the reader knows before the method:

- what the attacker can manipulate;
- what kinds of traffic are in scope;
- that labels for unknown attacks are unavailable;
- that real-time performance is a design requirement.

The method can therefore justify each design decision against a previously stated security/dependability requirement.

---

# 11. Treatment of prior work

RearView is not a conference-extension exemplar and does not need a predecessor-retreading strategy.

Its Related Work instead functions as a **deficiency map**.

Three literature families correspond to three design pressures:

- intra-flow methods → feature ambiguity / mimicry;
- static graph methods → latency / rigidity / topology limitations;
- graph self-supervised learning → computational cost / static snapshots / signal dilution.

The paper rarely discusses prior work merely to show coverage. It repeatedly converts prior limitations into local method motivations.

Transfer candidate:
**Related Work can prepare the method architecture by organizing literature around unresolved failure modes rather than around taxonomic completeness alone.**

---

# 12. Method exposition sequence

The method follows a strong dependency chain.

1. State the two-stage architectural split.
2. Define service-centric grouping.
3. Formalize the service triplet.
4. Show the triplet graph.
5. Provide Algorithm 1 for autonomous service discovery.
6. Introduce Attention-VAE representation learning.
7. Define the probabilistic anomaly score.
8. Explain the Stage-2 trigger.
9. Define the bounded FIFO cache.
10. Show dynamic graph construction.
11. Define anomaly-weighted GraphSAGE aggregation.
12. Build edge embeddings.
13. Introduce anomaly-aware DGI.
14. Define positive/negative edge embeddings and global summary.
15. Define the self-supervised objective.
16. Apply CBLOF to final edge embeddings for outlier detection.
17. Transition directly into implementation/evaluation.

Each mathematical object is introduced after a prose explanation of the operational problem it solves.

---

# 13. Equation and algorithm staging

The paper contains a substantial formal method but keeps the equations local to the mechanism.

Important staging choices:

- the Introduction contains no heavy derivation;
- Equation (1) first defines the service triplet;
- Algorithm 1 appears immediately after the triplet-graph explanation;
- VAE/KDE equations follow the representation/scoring rationale;
- graph aggregation equations appear only after the cache/dynamic-graph intuition;
- DGI equations follow the positive/negative embedding illustration;
- the final outlier score closes the method before evaluation.

The algorithm is used only where pseudocode clarifies a discrete procedure:
autonomous service-triplet discovery.

The paper does not convert every neural component into pseudocode.

Transfer:
**use equations for the mechanism's scientific invariants and pseudocode only for a procedure that is genuinely clearer as steps.**

---

# 14. Experimental design exposition

The Evaluation begins with a conventional but concrete setup.

It records:

- Ubuntu / CPU / RAM / GPU environment;
- Python, PyTorch, CUDA versions;
- key hyperparameters in Table I;
- four public benchmark datasets;
- one purpose-built CrossAttack dataset;
- six baseline methods;
- the unsupervised benign-only training condition;
- a broad metric set.

Datasets:
- CICIDS2017;
- ACI-IoT2023;
- UNSW-NB15;
- CICAPT2024;
- CrossAttack.

Baselines:
- DeepLog;
- FlowLens;
- Whisper;
- HyperVision;
- Trident;
- FOSS.

Metrics include:
- accuracy;
- precision;
- recall;
- F1;
- weighted precision;
- weighted recall;
- weighted F1;
- FPR;
- FNR.

The experimental setup is not a separate methodological story. It is compact enough that the Results begin on the same page.

---

# 15. Baseline organization

Table II provides the main exact-value baseline comparison across all five datasets.

The baseline set deliberately spans multiple detector families:

- logs;
- intra-flow statistical features;
- spectral/frequency features;
- graph clustering/interaction;
- graph neural networks;
- isolation-forest style detection.

This makes the comparison architectural rather than narrowly model-to-model.

The subsequent robustness figures reuse recognizable baselines instead of constantly changing the comparison set.

Transfer:
for DQNGuard, comparator organization should communicate **scientific roles** rather than an undifferentiated list of model names.

---

# 16. Metric hierarchy

RearView establishes a clear hierarchy.

## Primary headline metric

**Weighted F1**

Reported average:
**97.79%** across five datasets.

## Paired operating-error metrics

**FPR and FNR**

The paper explicitly argues that the two-stage mechanism should reduce both.

Reported across five datasets:
- average FPR approximately **0.0296**
- average FNR approximately **0.0003**

The paper also reports relative reductions against comparison methods.

## Robustness metrics

Weighted F1 under:
- increasing intra-flow similarity;
- label/data pollution;
- IP randomization;
- coordinated cross-session evasion.

## Deployment metrics

- detection latency;
- module runtime contribution;
- memory consumption;
- Stage-2 trigger rate / threshold tradeoff.

The strongest transferable pattern is that the headline detector score is always surrounded by metrics that answer:
**what does this cost operationally, and under what attack conditions does it fail?**

DQNGuard's direct analogue remains:
- Unknown F1;
- Known rejection;
- OSR macro-F1;
with direction/replication robustness and selector-failure evidence preventing the aggregate score from hiding brittle behavior.

---

# 17. Figure inventory and rhetorical jobs

RearView contains sixteen figures.

## Fig. 1 — malicious/benign intra-flow similarity distribution

Rhetorical job:
**prove the first problem exists.**

It appears on page 1 and makes the mimicry/feature-overlap gap empirical before the method is introduced.

## Fig. 2 — RearView architecture

Rhetorical job:
**give the complete answer to the two Introduction gaps.**

This is the mechanism hero.

## Fig. 3 — traffic session graph based on triplets

Rhetorical job:
**make the service/session graph object concrete.**

It turns the triplet abstraction into a visible network structure.

## Fig. 4 — VAE architecture

Rhetorical job:
**show the internal Stage-1 representation path.**

It prevents the Attention-VAE component from remaining a textual black box.

## Fig. 5 — graph construction / streaming cache process

Rhetorical job:
**make incremental graph evolution and bounded session retirement visible.**

This figure carries the real-time/resource-management claim.

## Fig. 6 — GraphSAGE-DGI contrastive process

Rhetorical job:
**show how local edge evidence is connected to global relational structure.**

It is the visual anchor for Stage 2.

## Fig. 7 — FPR and FNR comparison

Rhetorical job:
**show the operating errors that the headline F1 cannot expose.**

This is a particularly strong result-composition choice.

## Fig. 8 — performance under increasing intra-flow similarity

Rhetorical job:
**stress the exact failure mode used to motivate the paper.**

The robustness experiment closes the loop back to Fig. 1.

## Fig. 9 — performance under imprecise / polluted traffic labels

Rhetorical job:
**show degradation trajectories rather than a single attacked operating point.**

## Fig. 10 — IP-randomization attack robustness

Rhetorical job:
**test whether graph topology can be disrupted by source-identity perturbation.**

## Fig. 11 — three CrossAttack scenarios

Rhetorical job:
**make coordinated cross-session attack behavior understandable before reporting its results.**

The figure depicts exploit, SSH/backdoor, and backdoor-style scenarios.

## Fig. 12 — CrossAttack evaluation

Rhetorical job:
**connect the custom stress scenario to similarity distribution and error behavior.**

## Fig. 13 — module ablation and sensitivity

Rhetorical job:
**show which mechanism components matter and how resource/history parameters affect performance.**

## Fig. 14 — VAE and graph-trigger threshold sensitivity

Rhetorical job:
**expose the accuracy/trigger-depth operating tradeoff.**

## Fig. 15 — VAE weighting-coefficient sensitivity

Rhetorical job:
**test whether the final system is brittle to an internal scoring weight.**

## Fig. 16 — latency and module runtime overhead

Rhetorical job:
**substantiate the real-time claim and identify the actual computational bottlenecks.**

The full visual progression is:

**problem evidence → architecture → Stage-1 object → Stage-2 object → main errors → failure-mode robustness → coordinated attack scenario → ablation/sensitivity → operational efficiency.**

This is an unusually coherent visual argument.

---

# 18. Table inventory and rhetorical jobs

RearView contains three main tables.

## Table I — Hyperparameter Settings

Rhetorical job:
**make implementation choices auditable.**

It links each parameter to its method subsection and functional meaning.

## Table II — Main unsupervised evaluation

Rhetorical job:
**provide exact cross-dataset performance values for every baseline.**

The paper leaves the full precision/recall/F1 comparison in a table rather than forcing exact values into multiple bar charts.

## Table III — Standalone Stage-1 VAE threshold sensitivity

Rhetorical job:
**show the FPR/FNR/precision/recall/F1 operating tradeoff numerically.**

This is not redundant with Fig. 14 because Table III exposes exact threshold values and error rates while Fig. 14 communicates the shape of the system-level sensitivity.

Transfer:
**tables earn space when exact operating values, settings, or auditability matter; figures carry mechanism, trend, and tradeoff intuition.**

---

# 19. Results progression

The Results section follows a strong evidence ladder.

1. **Main cross-dataset performance**
   - Table II establishes headline W-F1.

2. **Operational error decomposition**
   - Fig. 7 separates FPR and FNR.

3. **Robustness to the motivating mimicry condition**
   - Fig. 8 increases intra-flow similarity.

4. **Robustness to contaminated/imprecise traffic labels**
   - Fig. 9.

5. **Robustness to source-IP randomization**
   - Fig. 10.

6. **Purpose-built coordinated attack scenario**
   - Fig. 11 defines CrossAttack.
   - Fig. 12 evaluates it.

7. **Module ablation**
   - Fig. 13(a).

8. **State/history sensitivity**
   - Fig. 13(b,c).

9. **Detection-trigger sensitivity**
   - Table III + Fig. 14.

10. **Internal score-weight sensitivity**
    - Fig. 15.

11. **Latency and module overhead**
    - Fig. 16.

12. **Memory consumption**
    - prose analysis.

13. **Operational false-positive burden / deployment**
    - Discussion translates rates into alert counts and deployment choices.

This sequence matters more than the raw number of plots.

It repeatedly answers the next skeptical reviewer question instead of clustering every experiment under a generic “Results” heading.

---

# 20. Negative and failure-regime treatment

RearView does not present robustness as a single adversarial-number appendix.

It creates distinct failure regimes corresponding to different assumptions:

- benign/malicious feature mimicry;
- data contamination;
- source-IP randomization;
- benign-decoy injection;
- causal/cross-session evasion.

It then performs component ablations and parameter sensitivity.

The paper also states residual weaknesses in the Discussion:
- extremely long temporal dependencies remain difficult;
- ultra-constrained edge deployment is not fully solved;
- residual false positives remain in imbalanced real traffic;
- additional post-processing may still be required.

Transfer:
**dependability evidence should expose where the mechanism bends, not merely where it wins.**

For DQNGuard, the ordered target–surrogate matrix, replication evidence, selector regret/failure cases, and known-rejection behavior are scientifically more valuable than adding generic benchmark breadth.

---

# 21. Security/dependability argument

RearView's TDSC fit is strongest where it connects detection machinery to operational invariants.

Examples:

- Stage 2 is selectively triggered rather than always active.
- The FIFO cache bounds memory.
- session retirement prevents stale topology from dominating.
- anomaly weighting attempts to prevent benign interactions from diluting weak attack signals.
- self-supervised graph learning reduces dependence on attack labels.
- latency is measured end to end.
- module-level runtime identifies where computation is spent.
- Discussion converts false-positive rates into expected alert burden.

The paper therefore answers:

**Can this detector remain useful under the resource, adaptation, and adversarial conditions implied by its deployment story?**

That is a much stronger TDSC question than:
**Does this model have higher F1?**

---

# 22. Deployment and operational interpretation

The Discussion includes one of the strongest passages for DQNGuard methodology.

RearView explicitly invokes the base-rate fallacy in benign-dominated enterprise traffic.

It gives an operational example:

- assume 1,000,000 benign flows;
- roughly 5.10% proceed to the second stage under the default first-stage threshold;
- with the reported end-to-end FPR, this yields roughly 1,510 raw alerts per million flows.

The exact assumptions matter less than the rhetorical move:

**turn an error rate into a workload a deployment operator can understand.**

The section then discusses:
- model updates for new services;
- self-supervised graph fine-tuning;
- parallel deployment;
- service clustering/model sharing;
- scaling to hundreds of services.

This is publication-facing operational reasoning, not internal implementation bookkeeping.

Potential DQNGuard transfer:
known-rejection should be explained as an operational cost, not merely as a second metric. Any conversion into a concrete workload must use already-supported DQNGuard evidence and must not invent deployment rates that were never measured.

---

# 23. Limitations

The limitations are specific and mechanism-bound.

The paper acknowledges:

1. current sliding windows may not capture extremely long-duration dependencies;
2. ultra-constrained edge environments remain a deployment challenge;
3. residual false positives remain under imbalanced real traffic;
4. additional native post-processing may be needed;
5. broader multimodal features are future work.

The limitations do not undermine the core claim because they are placed after the paper has established the supported operating envelope.

The Conclusion then returns to the contribution rather than ending on the limitation list.

---

# 24. Reproducibility

Reproducibility signals include:

- explicit software/hardware environment;
- a compact hyperparameter table;
- exact datasets;
- clear benign-only training condition;
- baseline identities;
- detailed threshold values;
- a public CrossAttack dataset link in the paper;
- explicit module and parameter ablations.

The paper is not exemplary because it dumps implementation details. It is useful because the details needed to understand and reproduce the claimed operating regime are easy to locate.

---

# 25. Writing style

## Strengths

- immediately concrete security/dependability problem;
- two failure modes instead of a diffuse motivation;
- empirical problem evidence on page 1;
- architecture figure follows the problem, not vice versa;
- contribution bullets correspond to later sections;
- threat model and design goals are localized;
- method prose usually states the engineering/security reason before the equation;
- Results repeatedly interpret why a stress test matters;
- Discussion translates metrics into deployment burden;
- Conclusion lands on the mechanism and system consequence.

## Weaknesses

- some language is more promotional than necessary (“staggering,” “new state-of-the-art,” etc.);
- several method paragraphs repeat motivation already established;
- the graph-learning section is mathematically dense;
- some claims are packed into long sentences;
- the number of sensitivity plots could become visually exhausting in a less disciplined story.

Transfer:
**emulate the argument structure and reviewer-question sequencing, not the promotional diction or density.**

---

# 26. Conclusion landing

The Conclusion is short and contribution-centered.

It returns to the central tension:

**high-throughput efficiency versus deep relational mining.**

It then restates the architectural answer:

- service-personalized Attention-VAEs for rapid screening;
- selectively activated anomaly-weighted GraphSAGE-DGI;
- bounded memory;
- high W-F1;
- reduced false negatives;
- sub-2-ms processing;
- robustness to evasion.

The article does not close with “future work.”

Its last substantive claim is practical viability for real-world enterprise networks.

---

# 27. Completed 16-page visual audit

## p. 1

Title, abstract, first half of Introduction, and Fig. 1.

Fig. 1 occupies the upper-right portion and functions as empirical problem evidence rather than a system hero.

No architecture diagram appears yet.

## p. 2

Full-width Fig. 2 dominates the top quarter of the page.

The Introduction completes the second failure mode and four contribution bullets beneath it; Related Work begins at lower right.

This is the visual transition from problem to solution.

## p. 3

Text-dense Related Work closes.

Threat Model and Design Goals occupy the lower-right portion.

No figure is used; the page establishes the security boundary before method detail.

## p. 4

Section IV begins.

Fig. 3 shows two triplet-based traffic graphs.
Fig. 4 shows the VAE architecture.

The left column defines the two-stage overview and begins service-centric Stage 1.

This page visually introduces the first concrete mechanism objects after the threat model.

## p. 5

Algorithm 1 fills most of the upper-left column.

VAE/KDE equations occupy the remainder.

Stage 2 begins at the bottom-right.

The page is formal rather than visual and serves as the bridge between Stage 1 scoring and Stage 2 relational refinement.

## p. 6

Fig. 5 occupies the upper-left and shows FIFO session-cache evolution / graph construction.

The remainder defines anomaly-weighted GraphSAGE message passing.

The figure directly carries the bounded-memory / dynamic-graph claim.

## p. 7

Fig. 6 anchors the upper-left.

The page is otherwise equation-heavy and defines edge embedding, positive/negative examples, global summary, discriminator, and self-supervised loss.

This is the densest Stage-2 derivation page.

## p. 8

The method closes with outlier detection.

Table I appears at the upper-right with hyperparameters.

Section V Evaluation begins mid-page with implementation details, datasets, baselines, metrics, then Performance Evaluation.

The method/evaluation transition is compact.

## p. 9

Table II spans the top with exact cross-dataset results.

Fig. 7 occupies the upper-left beneath it with FPR/FNR.

The prose interprets headline accuracy and immediately reframes it through operating errors.

Robustness Evaluation starts in the lower-right.

## p. 10

Fig. 8 occupies the upper-left with four robustness curves under increasing feature similarity.

The page then covers data pollution, IP randomization, and coordinated cross-session attack setup.

Ablation Study begins at the bottom-right.

## p. 11

Fig. 9 spans the top with four heatmaps/robustness matrices.

Fig. 10 appears below on the left.

The remainder explains module ablations and parameter sensitivity.

The page is visually dense but all graphics serve robustness or mechanism attribution.

## p. 12

Fig. 11 spans the top with three concrete cross-session attack scenarios.

Fig. 12 appears below-left.
Table III appears upper-right/mid-right.
Fig. 13 occupies lower-left.
Fig. 14 occupies lower-right.

This is the densest evidence page in the article.

Its rhetorical purpose is not general performance; it is to expose custom attack behavior, component contribution, and threshold operating tradeoffs.

## p. 13

Fig. 15 and Fig. 16 occupy the upper-left.

The left column closes threshold/weight sensitivity and begins Computational Efficiency Evaluation.

The right column reports latency and memory behavior.

Discussion and Limitations begins at the bottom-right.

## p. 14

Discussion dominates the upper and middle page.

It operationalizes false positives, deployment/update strategy, scaling, and limitations.

Conclusion occupies the lower-left.
References begin in the right column.

The paper therefore gives Discussion/Limitations substantial territory without allowing it to consume the ending.

## p. 15

References dominate the full page.

No substantive new argument.

## p. 16

Final references and author biographies with portraits.

No substantive new scientific argument.

---

# 28. DO EMULATE

1. **Frame the detector as a dependability system, not a classifier.**
2. **Reduce the Introduction to a small number of concrete failure modes.**
3. **Use an early figure to prove the failure mode when the evidence is visually compelling.**
4. **Place the architecture hero after the reader understands why it is needed.**
5. **Localize threat model and design goals before the method.**
6. **Give each method component an operational/security reason before equations.**
7. **Pair the headline detection metric with operating errors that prevent trivial interpretation.**
8. **Stress the exact failure mode used to motivate the paper.**
9. **Use multiple adversarial/failure regimes when they test distinct assumptions.**
10. **Include module ablation and operating-point sensitivity when existing evidence supports them.**
11. **Use tables for exact values/settings and figures for mechanism/trends/tradeoffs.**
12. **Measure practical costs that are part of the paper's deployment claim.**
13. **Translate at least one abstract rate into an operational consequence when the evidence supports it.**
14. **Give Discussion a real deployment-boundary job rather than a recap job.**
15. **End on the supported system significance, not the limitations list.**

---

# 29. DO NOT TRANSFER

1. Do not copy the two-stage architecture merely because RearView uses one.
2. Do not add latency/memory experiments to DQNGuard unless a genuine evidence gap is separately authorized.
3. Do not create stress tests solely to imitate RearView; the DQNGuard scientific state remains frozen.
4. Do not treat “more robustness plots” as a substitute for a coherent failure model.
5. Do not use promotional superlatives where evidence can state the claim directly.
6. Do not pack every sensitivity result into the manuscript if it does not answer a reviewer question.
7. Do not let equations replace the reader-facing mechanism story.
8. Do not create an operational workload conversion from assumed traffic rates that DQNGuard did not measure.
9. Do not hide the cost metric behind an aggregate score.
10. Do not let a hero figure become an inventory of every implementation detail.

---

# 30. Provisional transferable heuristic candidates

These remain provisional until cross-exemplar synthesis.

### H-RV-1 — Prove the motivating failure mode before presenting the mechanism

RearView uses page-one feature-overlap evidence before the full architecture.

Potential DQNGuard analogue:
show fixed-surrogate dependence / target–surrogate variability before asking the reader to accept the adaptive selector.

### H-RV-2 — A TDSC detection paper should expose operating errors around the headline score

Weighted F1 is paired with FPR and FNR.

DQNGuard:
Unknown F1 should remain paired with Known rejection, with OSR macro-F1 as joint context.

### H-RV-3 — Robustness experiments should mirror the claimed failure model

Mimicry, pollution, IP randomization, and coordinated cross-session attacks are not generic perturbations; each attacks a stated assumption.

DQNGuard:
ordered target–surrogate conditions and robustness replications should be framed as tests of surrogate-dependence and selector reliability, not as “more runs.”

### H-RV-4 — Results should form a skeptical-reviewer sequence

Main performance
→ operating errors
→ failure-mode stress
→ mechanism attribution
→ sensitivity
→ operational feasibility
→ deployment boundary.

### H-RV-5 — Mechanism visuals and result visuals have different jobs

Fig. 2 explains what the system does.
Figs. 7–16 establish whether it remains dependable.

Do not ask one figure to do both.

### H-RV-6 — Exact-value tables and trend figures should not duplicate one another

Table II gives exact cross-dataset values.
Fig. 7 gives error intuition.
Table III gives threshold values.
Fig. 14 gives threshold trend/system effect.

### H-RV-7 — Translate a statistical operating cost into deployment meaning

RearView converts FPR into approximate alerts per million flows under explicit assumptions.

DQNGuard should interpret Known rejection as an operational burden using only evidence the study actually supports.

### H-RV-8 — The Discussion should extend the security argument into deployment

Model update, scaling, alert burden, and residual false positives belong in Discussion because they define where the dependability claim applies.

### H-RV-9 — The hero should be delayed until the problem has earned it

Page 1 proves the gap; page 2 shows the architecture.

This is a strong alternative to forcing a page-one hero.

### H-RV-10 — A compact TDSC article can devote large territory to evaluation without becoming a figure catalog

The key is that every evidence object answers a distinct reviewer question.

---

# 31. Specific transfer to DQNGuard

RearView suggests a stronger way to organize DQNGuard's existing frozen evidence.

## Problem evidence

The fixed-surrogate target–surrogate matrix can function like RearView Fig. 1:

**not merely a Results heatmap, but empirical proof that surrogate identity creates a dependability problem.**

This placement should be decided only during final architecture synthesis.

## Mechanism hero

The geometry-adaptive selector hero should follow the problem proof and make clear:

- inherited DQNGuard flow;
- surrogate-open calibration;
- confidence-space view;
- feature-space view;
- selector decision;
- true-target quarantine.

It should answer the failure exposed by the matrix rather than merely inventorying pipeline components.

## Metric hierarchy

DQNGuard should preserve:

- Unknown F1 — unknown-detection benefit;
- Known rejection — cost imposed on known behavior;
- OSR macro-F1 — joint summary.

The paper should make it impossible to interpret high Unknown F1 obtained through indiscriminate rejection as success.

## Robustness sequence

Existing evidence can support a sequence analogous to RearView:

1. fixed-surrogate dependence;
2. adaptive-selector aggregate performance;
3. ordered target–surrogate behavior;
4. replication robustness;
5. selector regret/failure cases;
6. selector component/decision-boundary analysis where already supported;
7. residual deployment risk.

No new experiment is implied.

## Discussion

The strongest RearView lesson is to explain what the cost metric means operationally.

For DQNGuard, Known rejection is not only a statistic:
it represents legitimate known preliminary actions that the open-world detector refuses or misroutes.

That burden should be described concretely without inventing unmeasured traffic volumes or deployment rates.

---

# 32. Final exemplar card

**Role:** modern TDSC intrusion/anomaly-detection and dependability exemplar.

**Strongest lesson:** a strong TDSC ML-security article does not stop at the headline detection metric; it builds an evidence ladder from operating errors to failure-mode robustness, mechanism attribution, sensitivity, efficiency, and deployment boundaries.

**Composition pattern:** two concrete Introduction failures → empirical problem evidence → architecture hero → threat/design boundary → staged method → main performance → operating errors → adversarial stress → ablation/sensitivity → efficiency → operational Discussion.

**Visual pattern:** every major figure has a distinct reviewer-facing job; the architecture figure is not asked to prove performance, and performance figures are not asked to explain the mechanism.

**Best DQNGuard transfer:** use fixed-surrogate dependence as the dependability problem, then make the target-blind geometry-adaptive selector and no-leakage boundary the technical response, with Unknown F1 and Known rejection remaining co-equal operating criteria.

**Primary warning:** do not imitate RearView by adding experiments. The transferable value is its evidence sequencing and its conversion of detector metrics into a security/dependability argument.

---

# 33. Verification manifest

- exact TDSC PDF: verified
- DOI: verified
- volume/issue/page range: verified
- PDF page count: 16
- PDF SHA-256: `e1391f934ef0287fd3ebec5d404c9414d19b869f74b07606002f5d006e054f12`
- Mathpix Markdown SHA-256: `36783948b54e8d0baf2ba174ff95731ff34c227542acda1cb15386432577255b`
- Mathpix beginning/end: verified
- section hierarchy: verified
- figures: 16, cross-checked
- tables: 3, cross-checked
- every PDF page rendered locally at 200 DPI: verified
- every rendered PNG visually inspected individually: 16/16
- page-1 framing: verified
- architecture placement: verified
- threat/design-goal placement: verified
- method/equation/algorithm staging: verified
- experimental setup/baselines/metrics: verified
- Results progression: verified
- adversarial/failure-regime treatment: verified
- ablation/sensitivity treatment: verified
- efficiency/deployment treatment: verified
- Discussion/Limits: verified
- Conclusion landing: verified

**Exemplar 05 completion gate: PASS.**
