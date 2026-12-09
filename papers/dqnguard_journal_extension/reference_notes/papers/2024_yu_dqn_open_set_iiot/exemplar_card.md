# Exemplar Card — Deep Q-Network-Based Open-Set Intrusion Detection Solution for Industrial Internet of Things

## Identity

**Authors:** Shoujian Yu, Rong Zhai, Yizhou Shen, Guowen Wu, Hong Zhang, Shui Yu, Shigen Shen  
**Venue:** IEEE Internet of Things Journal  
**Year:** 2024  
**Volume / issue:** 11(7)  
**Pages:** 12536–12550  
**DOI:** 10.1109/JIOT.2023.3333903  
**Analyzed version:** published IEEE Xplore PDF  
**Rendered length:** 15 pages  
**PDF SHA-256:** `d38961bd2c5df2e2581140d602af87e3bd8d6de61578f28caae1aa3b4979fdbc`  
**Mathpix MD SHA-256:** `538ad9628a98e10f33a8d80f2e86db9f980b44742fefe64e71de5698037165ff`

Three-view verification details: `manifest_verified.json`.

## Decision

**TECHNICAL-LINEAGE / SECTION_MODEL**

Primary roles:

- DQN_OPEN_SET_MODEL
- OPEN_SET_DECOMPOSITION_MODEL
- LONG_FORM_METHOD_EXPOSITION_MODEL
- BASELINE_COMPARISON_MODEL
- OPERATING_TRADEOFF_MODEL
- NOTATION / ALGORITHM PRESENTATION_MODEL

This paper is technically important to the DQNGuard journal because it provides a concrete DQN-based open-set IDS formulation. It is **not** the preferred overall prose or robustness-study model.

## Why this paper is in the library

This paper fills three gaps that the first two exemplars do not.

1. It shows how an IoT-J paper explains a DQN-based open-set method over many pages.
2. It explicitly decomposes open-set operation into:
   - known-class fine-grained classification;
   - unknown-class recognition.
3. It evaluates unknown recognition together with the cost imposed on known traffic.

That third point is especially relevant to DQNGuard because our paper must make it impossible for a reviewer to mistake improved unknown detection for indiscriminate known rejection.

## Verified page / section architecture

Approximate published-PDF flow:

- **p. 1–2:** Introduction.
- **p. 2–4:** Related Work.
- **p. 4–10:** DQN-Based Intrusion Detection Model.
- **p. 10–11:** Experimental setup / data / openness / metrics.
- **p. 11–12:** base DC-IDS performance and known-vs-unknown separation.
- **p. 12–13:** architecture ablation.
- **p. 13–14:** state-of-the-art comparison and known/unknown tradeoff.
- **p. 14:** Conclusion + References.
- **p. 15:** references / biographies.

The method occupies roughly six pages; the results occupy roughly four pages.

## Visual / table density

Verified package:

- **13 figures**
- **8 tables**
- **2 explicit algorithm blocks**

Important jobs:

- Tables I–II reduce acronym/notation burden.
- Tables III–V summarize related-work capability categories.
- Figs. 1–5 progressively explain CVAE, MDP, training, and testing.
- Table VI specifies network layers.
- Algorithms 1–2 expose train/test procedures.
- Tables VII–VIII freeze dataset split and compute environment.
- Figs. 7–10 show known classification, reconstruction-error separation, and final unknown recognition.
- Fig. 11 performs architecture ablation.
- Fig. 12 evaluates stability across openness.
- Fig. 13 directly shows the unknown-TPR / known-FPR tradeoff.

### Transfer

Dense visual infrastructure is useful when it removes ambiguity from a complicated method. For DQNGuard, however, the inherited backbone does not justify six pages of architecture exposition. New journal space should primarily explain the robustness study, target-blind selectors, B/C gate, cross-fitting, and failure regimes.

## Introduction pattern

The Introduction follows:

1. IIoT security motivation;
2. machine-learning IDS progress;
3. identify the closed-set assumption as operationally wrong;
4. explain the burden caused by unknown attacks being mapped to known/benign classes;
5. identify sparse prior open-set IDS work;
6. propose DQN + CVAE open-set solution;
7. list three contributions.

### Strong transfer

The paper states the **operational consequence of closed-set failure**, not only the ML terminology.

### DQNGuard transfer

Our Introduction should similarly explain what goes wrong when an unseen PA is forced into a known PA class: the downstream system receives false certainty about behavior that was not represented during training.

That is more concrete than saying only “closed-set classifiers do not generalize.”

## Related Work structure

Related Work is divided into:

- IIoT intrusion detection;
- deep-reinforcement-learning IDS;
- open-set intrusion detection.

It also uses capability-comparison tables rather than relying only on prose.

### Transfer

This supports a **capability-axis Related Work structure** where useful.

For DQNGuard, possible axes include:

- RF preliminary-action / RFML sensing;
- open-set / unknown rejection;
- uncertainty/calibration / VarMax;
- DQN-style open-set decision methods;
- surrogate selection / robustness.

The table idea should only be used if it clarifies a real taxonomy and saves prose.

## Method exposition: explicit subproblem decomposition

This is one of the paper's strongest features.

The model is introduced as two operational modules:

1. known traffic fine-grained classification;
2. unknown attack recognition.

The paper repeatedly reorients the reader to which module is being trained or tested.

### DQNGuard transfer

Our journal paper should similarly separate:

- candidate surrogate-specific DQNGuard models / known-budget calibration;
- target-blind surrogate evidence;
- selector nomination;
- B/C expert arbitration;
- final selected model/operating point.

Do not let “surrogate selection” become a single opaque block.

## Method exposition: top-down before equations

The paper provides a general framework before deep mathematical detail, then explains:

- CVAE model;
- MDP;
- state/action/reward;
- Q-network;
- target network;
- double Q-learning;
- replay;
- unknown-reconstruction model;
- EVT;
- testing procedure.

### Transfer

For our selector/gate section:

1. state the decision problem in plain language;
2. define what information is available;
3. define what target information is forbidden;
4. show Rule B and Rule C nominations;
5. define B-margin;
6. define the gate decision;
7. define leave-one-target-out threshold fitting;
8. state selected operating point retention;
9. then give equations/algorithm.

This sequence directly supports the hostile/low-effort-reader doctrine.

## Notation burden reduction

The paper uses:

- a dedicated abbreviation table;
- a large mathematical-notation table.

This is justified because the method contains many symbols and networks.

### Transfer boundary

Do not automatically add a notation table.

Use one only if the journal draft accumulates enough selector/gate symbols that the reader cannot reasonably retain them. A small notation block/table may become worthwhile if B/C score definitions, margins, cross-fit folds, target/surrogate notation, and metrics make the Methodology symbol-heavy.

## Train/test algorithm visibility

Training and testing are presented as separate algorithms.

This is particularly useful because the information available during training differs from what is available during operational testing.

### DQNGuard transfer

A concise pseudo-algorithm for **target-blind gate fitting and deployment** may be highly valuable:

- meta-training targets used to fit threshold;
- held-out target excluded;
- B/C scores computed without held-out unknown outcomes;
- gate chooses selector;
- chosen surrogate model retains its calibrated operating point.

This may be clearer than a long paragraph plus equations.

## Experimental setup orientation

Before results, the paper freezes:

- dataset;
- known vs unknown attack split;
- preprocessing;
- openness definition;
- metrics;
- software/hardware environment;
- benchmark models.

### Transfer

Our Experimental Design should analogously freeze, before results:

- five PAs;
- 20 ordered directions;
- six replication settings;
- 120 cases;
- three methods;
- target/surrogate roles;
- known-budget constraint;
- selectors and diagnostic oracles;
- leave-one-target-out gate protocol;
- U-F1 / KR / OSR macro-F1;
- provenance.

This information should be recoverable without searching across several sections.

## Results progression

The paper's results progression is:

1. confirm DQN convergence;
2. show known-class classification;
3. visualize known-vs-unknown reconstruction-error separation;
4. show final unknown-recognition confusion matrix;
5. ablate DQN components;
6. compare F1 across increasing openness;
7. compare **unknown TPR against known FPR**.

The last step is the strongest for our purposes.

## Known-performance / unknown-detection tradeoff

Fig. 13 explicitly evaluates the relationship between:

- true positive rate for unknown attacks;
- false positive rate for known traffic.

The prose states the desired operating behavior plainly: unknown TPR should be large while known FPR should be small.

### DQNGuard transfer — high priority

Our paper must use the same conceptual discipline even though our metrics differ.

For every major unknown-detection claim, preserve visibility of known rejection.

The reader should repeatedly see that:

- gate U-F1 improves substantially;
- KR remains near the intended operating budget;
- the improvement is not produced by trivially rejecting known traffic.

This principle should shape:

- T1;
- F3;
- F4;
- F6;
- Results prose;
- Abstract numerical claims.

## Stability across increasing difficulty

Fig. 12 compares F1 as openness increases. The authors emphasize not merely peak score but **degradation rate / stability** as the problem becomes harder.

### Transfer

Our corresponding difficulty axis is not openness; it is surrogate/target/replication variability.

A strong journal claim is therefore:

**DQNGuard's average performance alone is not the complete story; the archival question is how performance changes across transfer conditions and whether a target-blind policy reduces catastrophic degradation.**

## Baseline comparison pattern

Before comparing curves, the paper briefly explains why each baseline is relevant and what mechanism it uses.

### Transfer

For DQNGuard, clearly distinguish:

- DQNGuard;
- RF-adapted DQN-IDS-style comparator;
- VarMax;
- random surrogate expectation;
- Rules A/B/C;
- B/C gate;
- diagnostic B/C meta-oracle;
- full oracle.

The paper must not make a reviewer infer why these are different categories of comparison.

## Technical-lineage lesson for the DQN-IDS comparator

This paper is not the same task as RF preliminary-action OSR.

Its DQN formulation uses IIoT traffic, CVAE reconstruction, and EVT-based unknown recognition.

### Mandatory DQNGuard writing boundary

When discussing our **RF-adapted DQN-IDS-style** comparator:

- call it an adaptation/style baseline when appropriate;
- identify what idea is inherited;
- identify what RF-specific adaptation changes;
- do not imply a literal reproduction of the original IIoT system if the implementations differ.

This is important for reviewer fairness.

## Ablation lesson

The paper adds target network, replay, and Double Q-learning incrementally.

That is a good example of using ablation to justify components that materially define the proposed algorithm.

### DQNGuard boundary

Do not add arbitrary network ablations to imitate this paper.

Our journal's analogous design-justification analysis is selector/gate oriented:

- A vs B vs C;
- B/C complementarity;
- threshold regime;
- cross-fitted gate;
- random vs gate vs meta-oracle/full oracle.

## Replication / uncertainty limitation

The paper does not foreground repeated-seed uncertainty the way our robustness study does. Several results are presented as curves/confusion matrices under one protocol, with openness variation as the main stability dimension.

### Transfer boundary

Do **not** inherit this reporting weakness.

Our six-rep design is a journal strength. Preserve:

- means and SDs;
- within-direction variability;
- per-target variability;
- regret distributions;
- cross-fit uncertainty;
- tail cases.

## Discussion limitation

There is no standalone Discussion section. The paper moves from state-of-the-art comparison to Conclusion.

### Transfer boundary

Do not emulate this.

Our paper's archival value depends heavily on discussing:

- surrogate dependence;
- why B/C complement;
- what the gate does/does not solve;
- residual PA4/Hop failures;
- target count;
- PA taxonomy;
- surrogate availability;
- diagnostic oracle;
- generated-surrogate future work.

## Prose / reviewer-effort observations

Strengths:

- explicit section roadmaps;
- repeated module orientation;
- separate train/test descriptions;
- tables reduce acronym/notation ambiguity;
- figures make complex method flow auditable.

Weaknesses for our purposes:

- some exposition is lengthy and repetitive;
- the Introduction uses broad IIoT motivation before reaching the precise open-set gap;
- method density can obscure the core decision if read quickly;
- no dedicated Discussion converts results into broader limitations/implications.

### Combined lesson

Use this paper's **auditability**, not its full verbosity.

## Do emulate

- explicit known-vs-unknown subproblem decomposition;
- train/test information separation;
- algorithmic presentation when information flow is complex;
- experimental setup before claims;
- baseline-mechanism explanation;
- difficulty/stability analysis;
- explicit known-cost vs unknown-benefit tradeoff;
- capability-oriented comparison tables when they reduce ambiguity.

## Do not emulate

- six-page re-derivation of inherited machinery;
- large notation table unless genuinely needed;
- results without replication uncertainty when our data support it;
- omission of Discussion;
- broad motivation that delays the paper's exact archival question;
- language that could make an adapted comparator sound like an exact reproduction.

## Transferable heuristics extracted

1. **Separate the known-class task from the unknown-rejection task explicitly whenever their evidence or costs differ.**
2. **For every unknown-detection gain, expose the corresponding known-data cost.**
3. **A long method should move from operational flow to modules to equations to train/test algorithms.**
4. **Train-time and deployment-time information boundaries deserve separate descriptions when leakage is a reviewer concern.**
5. **Use pseudo-algorithms when they make information availability and decision order easier to audit than prose.**
6. **Explain each baseline's mechanism before comparing its numbers.**
7. **Stability under increasing difficulty can be a stronger archival result than a single best-case score.**
8. **Use notation/abbreviation tables only when they materially reduce cognitive load.**
9. **An adapted baseline must be labeled and bounded fairly; do not imply literal reproduction across domains.**
10. **Our six-rep uncertainty evidence should be treated as a strength beyond what this exemplar reports.**
11. **A real Discussion is necessary for DQNGuard even though this exemplar omits one.**
12. **The DQNGuard journal should repeatedly couple U-F1 improvements to KR behavior so a skeptical reviewer cannot attribute gains to over-rejection.**
