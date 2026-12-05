# Exemplar Card — GRETEL: A Graph Attention Network for Low-SNR Spectrum Anomaly Detection in IoT Communications

## Identity

**Authors:** Abid Hussain, Tahir Hussain, Khawaja Iftekhar Rashid, Izis Kanjarawy, Syed Muhammad Israr, Naveed Ur Rehman Junejo, Arif Ullah, Xiaoqiang Zhu  
**Venue:** IEEE Internet of Things Journal  
**Year:** 2026  
**Volume / issue:** 13(17)  
**Pages:** 38628–38641  
**DOI:** 10.1109/JIOT.2026.3702837  
**Analyzed version:** published IEEE Xplore PDF  
**Rendered length:** 14 pages  
**PDF SHA-256:** `889714dc23dd390a5beb0f57f835443fceec1b721f0f038aa989f1f9d08c1de6`  
**Mathpix MD SHA-256:** `aaa236fa824ccda932ccc820549ccbac0be506d1064973f67da3b24b4c439557`

Three-view verification details: `manifest_verified.json`.

## Decision

**ANALYZED / CORE_MODEL**

Primary roles:

- RF_ROBUSTNESS_MODEL
- COMPUTATIONAL_ANALYSIS_MODEL
- MULTI_FIGURE_RESULTS_NARRATIVE_MODEL
- FIXED_OPERATING_POINT_MODEL
- ERROR_ANALYSIS_MODEL
- CALIBRATION_MODEL
- JOURNAL_VENUE_STYLE_MODEL
- REPRODUCIBILITY_NEGATIVE_MODEL

GRETEL is the strongest exemplar in the current library for decomposing RF robustness into separate reviewer-facing questions under a declared operating condition. It is particularly useful for DQNGuard's Results organization because it repeatedly pairs performance with an operational constraint rather than presenting accuracy alone.

It is also valuable as a negative exemplar: close reading exposes several internal consistency and claim-boundary problems that our hostile-reviewer pass should explicitly prevent.

## Why this paper is in the library

This paper fills five gaps.

1. **RF robustness:** performance is examined across progressively worse SNR/ISR conditions rather than only a nominal average.
2. **Fixed-operating-point interpretation:** several key analyses report recall at a fixed 1% false-alarm rate.
3. **Mechanism-oriented Results:** uncertainty, cross-attention ablation, calibration, and confusion matrices are used to answer different causal/mechanistic questions.
4. **Computational deployment:** complexity, FLOPs, memory, latency, and an edge-oriented variant are treated as a distinct empirical question.
5. **Reviewer-proof lessons:** inconsistencies between equations, algorithms, probability calibration, and threshold regimes show exactly how an otherwise strong paper can create avoidable reviewer openings.

For DQNGuard, the main transfer is **question-by-question robustness narration while preserving the operating cost beside the benefit**.

## Verified source / completeness

The uploaded PDF and Mathpix pair exactly match the frozen source fingerprints in `REMAINING_EXEMPLAR_SOURCE_MANIFEST.md`.

- PDF: 14 pages, US Letter, IEEE Xplore published version.
- PDF metadata DOI: `10.1109/JIOT.2026.3702837`.
- All 14 pages rendered at 200 DPI and visually inspected at readable scale.
- Contact sheet created and used for page-order / pacing orientation.
- Mathpix begins with the exact title, authors, abstract, DOI, and Introduction.
- Mathpix ends with reference [48] and the complete author-biography block.
- 11 figure captions present and visually matched to the PDF.
- Table I present and visually matched.
- two algorithm blocks present and matched to the PDF.
- numbered equations (1)–(12) present and matched.
- major section/subsection headings match the published layout, with one Mathpix structural quirk where “D. Teacher Network” is plain text rather than a tagged section heading.

## Verified page / section architecture

Approximate published-PDF flow:

- **p. 1–2:** Introduction; contributions conclude on p. 2; Related Work begins on p. 2.
- **p. 2–3:** Related Work, including a dedicated “Discussion and Motivation” subsection.
- **p. 4–7:** Graph-Based Representation for SAD.
  - p. 4: overall architecture, Table I, notation.
  - p. 5: spectral-segmentation/topology/SNR interdependency, graph construction, teacher equations.
  - p. 6: student memory/cross-attention, loss, anomaly scoring, second end-to-end architecture figure.
  - p. 7: training/inference algorithms and transition into experiments.
- **p. 7–12:** Experiments and Analysis.
  - p. 7: dataset/protocol.
  - p. 8: computational/edge analysis and qualitative behavior.
  - p. 9: uncertainty/bias analysis and start of cross-attention ablation.
  - p. 10: ablation, calibration, benchmark setup.
  - p. 11: aggregate benchmark + severe-interference robustness.
  - p. 12: confusion-matrix error analysis, Conclusion, start of references.
- **p. 13:** references + first biography.
- **p. 14:** biographies.

Approximate information-budget share:

- Introduction: ~1.6 pages.
- Related Work: ~1.4 pages.
- Method: ~3.4 pages.
- Experiments/Results: ~5.3 pages.
- Conclusion: ~0.4 page.
- References/biographies: ~1.9 pages.

### DQNGuard transfer

The paper demonstrates that a journal article can devote roughly half of its scientific body to results when each subsection answers a distinct reviewer question. DQNGuard should similarly spend its page budget on robustness evidence and failure interpretation, not on re-deriving inherited MILCOM machinery.

## Page-1 framing analysis

Page 1 follows a clean funnel:

1. RF environments are increasingly heterogeneous and vulnerable to unauthorized transmissions, interference, spoofing, and malfunction.
2. SAD is operationally necessary.
3. Existing unsupervised methods degrade under low SNR and fail to model structured spectral relationships.
4. GRETEL is introduced as a graph-based, SNR-aware, teacher-student solution.
5. The abstract immediately promises three evidence classes:
   - detection under severe noise;
   - computational/edge analysis;
   - interpretability.

The Introduction then expands the gap into four limitations: unstructured spectral modeling, missing SNR/frequency priors, weak interpretability, and domain-shift degradation.

### Strong transfer

The abstract and first two pages state **what fails under the hard condition** before describing architecture details.

### DQNGuard transfer

Our front matter should similarly state:

- fixed-surrogate feasibility was previously strong;
- surrogate identity creates material transfer risk;
- the journal question is whether target-blind evidence can control that risk without increasing known rejection;
- robustness, tail behavior, and operating cost are all first-class outcomes.

## Related Work / motivation pattern

Related Work is unusually explicit and contribution-driven:

- classical anomaly detection;
- deep-learning SAD;
- memory/adversarial models;
- teacher-student distillation;
- graph-based spectrum learning;
- deployment challenges;
- a final “Discussion and Motivation” subsection that compresses the remaining gaps into three numbered statements.

### Transfer

The final synthesis subsection is useful. Instead of ending Related Work with a literature list, it converts prior work into the exact design requirements the Method section will answer.

For DQNGuard, a short end-of-Related-Work synthesis could state:

1. fixed open-set decision methods do not answer surrogate-selection robustness;
2. target-blind model-selection evidence is required to avoid unknown-target leakage;
3. performance must be evaluated together with known-rejection cost and tail failures.

This would create a clean bridge into the robustness design.

## Method exposition analysis

The method uses several layers of orientation.

### 1. Whole-system figure first

Fig. 1 shows:

- PSD-to-graph conversion;
- teacher GAT;
- student GAT;
- memory;
- attention comparison;
- scalar anomaly score;
- normal/anomaly decision.

This lets the reader see the full information flow before equations.

### 2. Compact architectural table

Table I provides one layer-wise reference for:

- graph construction;
- teacher capacity;
- student capacity;
- memory/gating;
- anomaly scoring.

This reduces the need to hunt across prose.

### 3. Interdependency figure before component equations

Fig. 2 argues that spectral segmentation, graph topology, and SNR interact. The paper uses this to motivate why the components cannot be optimized independently.

### 4. Equations in component order

Equations (1)–(12) proceed through:

- decision threshold;
- node features / adjacency;
- teacher attention / pooling;
- student-memory matching / gating;
- training loss;
- anomaly score.

### 5. Explicit train/test algorithms

Algorithms 1 and 2 make the two-phase teacher/student training and inference sequence auditable.

### DQNGuard transfer

A compact gate/selector presentation should likewise use:

1. one full information-flow diagram;
2. a small notation/protocol table if needed;
3. plain-language selector roles;
4. equations only after the decision order is clear;
5. a concise cross-fit/deployment algorithm showing exactly which target information is unavailable.

## Important method/reproducibility inconsistencies

Close reading reveals several problems.

### Score-definition mismatch

Eq. (12) defines the anomaly score using:

- teacher-student embedding difference;
- attention difference.

Algorithm 2 instead defines the score using:

- PSD reconstruction error;
- embedding difference;
- attention difference.

The reconstruction term appears in Algorithm 2 but not Eq. (12).

### Training-description mismatch

The uncertainty section says the student is optimized “solely through feature-level distillation on normal data,” while Algorithm 1 uses a composite objective containing reconstruction, embedding, attention, and memory losses.

The normal-data-only boundary is clear; the “solely feature-level distillation” wording is not.

### Probability-calibration gap

Fig. 8 analyzes “predicted anomaly probabilities,” but the Method section defines an anomaly score and threshold. The paper does not clearly specify the mapping from score to calibrated probability.

### Threshold-regime mismatch

Most robustness results calibrate thresholds to a fixed 1% false-alarm rate. Fig. 11 instead uses a common fixed threshold of 0.5 without clearly reconciling that operating point with the earlier calibrated-threshold regime.

### Count mismatch

The calibration prose says “six baseline anomaly detectors” while naming five: UDMA, MemAE, AE, OCSVM, and IF.

### DQNGuard transfer — mandatory negative lesson

Our manuscript must keep the following definitions identical across prose, equations, algorithms, captions, and plots:

- Rule B score;
- Rule C score;
- B-margin;
- gate threshold;
- cross-fit fold;
- selected surrogate;
- U-F1;
- KR;
- OSR macro-F1;
- diagnostic versus deployable oracle;
- calibrated operating point.

Any operating-point change must be labeled explicitly.

## Figure / table / algorithm inventory and rhetorical job

### Figures

1. **Fig. 1 — full architecture:** establishes the teacher/student/memory/anomaly-score flow.
2. **Fig. 2 — design interdependency:** argues that spectral resolution, graph topology, and SNR are coupled.
3. **Fig. 3 — detailed end-to-end architecture:** expands raw IQ → PSD → graph → teacher/student → score.
4. **Fig. 4 — compute/edge deployment:** parameters, FLOPs, memory, latency, throughput, component overhead, IoT variant.
5. **Fig. 5 — qualitative end-to-end behavior:** waveform → PSD → score distributions across ISR.
6. **Fig. 6 — uncertainty/bias:** teacher/student uncertainty, discrepancy, weighting, AUROC by SNR.
7. **Fig. 7 — ablation under fixed false-alarm rate:** cross-attention, positional encoding, SNR scaling across signal classes/ISR.
8. **Fig. 8 — reliability diagram:** probability-calibration claim.
9. **Fig. 9 — aggregate benchmark:** precision, recall, F1, AUROC across baselines.
10. **Fig. 10 — severe-interference robustness:** recall vs ISR at fixed 1% false-alarm rate.
11. **Fig. 11 — error structure:** confusion matrices at threshold 0.5.

### Table

**Table I — layer-wise configuration:** a unified reproducibility/reference table for graph construction, teacher, student, and score.

### Algorithms

- **Algorithm 1 — training:** teacher pretraining, freeze, student/memory training.
- **Algorithm 2 — inference:** graph construction, teacher/student embeddings, attention, reconstruction, fused score, threshold.

### DQNGuard transfer

Every visual should answer one named question. Our F1–F8 / T1–T4 should not be sequenced by file number; they should be sequenced by argumentative job.

## Results progression analysis

The Results section is not a single benchmark. It is a sequence of reviewer questions.

### Stage 1 — protocol and operating condition

The paper states:

- only benign data are used for training;
- anomalous emissions are introduced only during testing;
- ISR spans −40 to +10 dB;
- thresholds are calibrated on validation data for a fixed 1% false-alarm rate.

This gives the reader an operating constraint before performance interpretation.

### Stage 2 — computational / edge feasibility

Before the main accuracy benchmark, Fig. 4 asks whether the architecture is practical.

The lightweight variant is reported to reduce FLOPs by approximately 29.5× and reduce memory/latency.

### Stage 3 — qualitative end-to-end behavior

Fig. 5 shows why time-domain inspection is inadequate, how PSD exposes structure, and how anomaly-score distributions separate.

### Stage 4 — uncertainty / teacher-bias question

Fig. 6 addresses a plausible failure mode of student-teacher distillation under low SNR rather than assuming the architecture is safe.

A moderate teacher/student uncertainty correlation is reported and uncertainty weighting is used to improve separation.

### Stage 5 — component necessity

Fig. 7 gives a useful negative result:

- removing cross-attention changes little for simpler local/stationary signals;
- cross-attention helps more for hopping/burst/nonstationary regimes.

This supports a nuanced claim: the component is a **robustness enhancer**, not the sole source of performance.

### Stage 6 — calibration/reliability

Fig. 8 asks whether scores can be interpreted reliably for threshold/risk decisions.

The communication lesson is good even though the probability mapping is insufficiently specified.

### Stage 7 — aggregate benchmark

Only after mechanism and reliability analyses does Fig. 9 present precision/recall/F1/AUROC across baselines.

### Stage 8 — severe-condition degradation

Fig. 10 returns to the primary robustness question: recall versus ISR under a fixed 1% false-alarm rate.

The paper emphasizes **slow degradation** rather than only peak score.

### Stage 9 — error characteristics

Fig. 11 decomposes performance into false positives and false negatives.

This closes the empirical sequence with operational error modes rather than another headline average.

## Negative results / failure-regime treatment

This paper handles one negative result particularly well.

The cross-attention ablation does **not** claim every component always helps. It explicitly states that for spectrally smooth/local signals, the no-cross-attention variant can be comparable or slightly better. The full model's advantage is then localized to harder, nonstationary regimes.

### High-value DQNGuard transfer

This is directly useful for our selector story.

Do not write:

> “Rule C is worse than Rule B.”

Write:

- where Rule C helps;
- where Rule C catastrophically fails;
- why B-margin separates those regimes;
- how the gate suppresses the failure mode;
- where the gate still misses.

A component/selector can be valuable because it helps **the right regime**, not because it dominates everywhere.

## Discussion / limitations analysis

There is no dedicated post-results Discussion section.

The paper goes directly from error analysis to Conclusion.

### What Results do discuss well

- performance degradation as ISR worsens;
- cross-attention's limited benefit in easy/local regimes;
- computational overhead of memory and deeper GATs;
- teacher/student uncertainty under low SNR;
- false-positive versus false-negative profiles.

### What remains underdeveloped

The paper does not collect these observations into explicit scope limits.

Missing or weakly stated limitations include:

- real COSINE signals are combined with synthetic benign augmentation and synthetically injected anomalies;
- “real-world” anomaly generalization is therefore narrower than the phrase may imply;
- edge feasibility is largely a modeled/comparative analysis rather than a full hardware deployment study;
- cross-band/cross-domain generalization is deferred to Future Work;
- score/probability calibration procedure is insufficiently specified;
- threshold regimes are not fully reconciled;
- architecture/algorithm inconsistencies affect reproducibility.

### DQNGuard boundary

Do not emulate the missing Discussion.

Our dedicated Discussion should explicitly state:

- what is evaluated;
- what is diagnostic only;
- what remains target-/taxonomy-/dataset-specific;
- residual PA4/Hop failure;
- why controlled KR matters;
- surrogate availability assumptions;
- generated-surrogate and multi-unknown Future Work.

## Reproducibility analysis

### Strong points

The paper provides:

- public COSINE dataset citation;
- RF bands;
- SNR range;
- trace length;
- PSD dimensions;
- synthetic benign classes;
- train/validation/test split;
- anomaly types;
- ISR range;
- number of anomaly realizations;
- fixed false-alarm target;
- layer-wise architecture table;
- 12 equations;
- explicit training and inference algorithms.

### Weak points

It does not clearly provide a complete executable training specification:

- exact learning rate is a symbol, not a reported value;
- loss weights are symbols, not clearly instantiated;
- epoch counts are symbolic;
- memory size is symbolic;
- optimizer/runtime software/hardware details are not fully enumerated;
- score definition conflicts across Eq. (12) and Algorithm 2.

### Transfer

DQNGuard has stronger tracked provenance than this exemplar. Preserve that advantage by making the paper-facing protocol concise but exact and tying implementation details to the reproducibility artifacts.

## Writing-style analysis

### Strengths

- long Related Work uses clear subheadings rather than one dense survey;
- the final Related Work subsection explicitly compresses the gap;
- method subsections follow reader order;
- Results subsections are named by scientific question;
- “fixed false-alarm rate” is repeated near the plots where it matters;
- negative ablation behavior is interpreted rather than hidden;
- figure captions carry substantial scope information.

### Weaknesses

- some architecture explanation is duplicated between Figs. 1 and 3;
- some prose repeats “robust,” “real-world,” “deployment,” and “interpretability” beyond what the evidence warrants;
- mechanism language sometimes becomes causal where ablations support only a narrower interpretation;
- the Conclusion is more confident than the limitations warrant;
- internal terminology/score inconsistencies create avoidable cognitive load.

### DQNGuard style transfer

Use the paper's **question-oriented section labels and operating-condition repetition**, but maintain stricter terminology and claim consistency.

## Explicit DO EMULATE

- state the hard RF regime before the architecture;
- end Related Work with a compact gap synthesis;
- show the full information flow before equations;
- use a compact architecture/protocol table when it replaces repeated prose;
- separate training and inference when information availability differs;
- state the operating constraint immediately before robustness plots;
- ask separate empirical questions for mechanism, calibration, severe-condition degradation, and error structure;
- report when an ablated component is unnecessary in easier regimes;
- emphasize degradation rate / tail behavior, not only peak score;
- pair deployment claims with explicit complexity/latency evidence;
- use confusion/error analysis to reveal what aggregate metrics hide;
- make figure captions state the evaluated condition.

## Explicit DO NOT EMULATE

- inconsistent formulas between a numbered equation and the inference algorithm;
- introducing “probabilities” without defining the score-to-probability calibration;
- changing threshold regimes between figures without explaining the relationship;
- count mismatches in baseline descriptions;
- duplicated architecture figures unless each adds a distinct decision-relevant view;
- claiming real-world generalization more broadly than the actual real/synthetic evidence partition;
- claiming edge deployability from normalized complexity analysis alone;
- causal mechanism claims stronger than the ablation supports;
- lack of a dedicated Discussion/limitations section;
- leaving key training hyperparameters symbolic if reproducibility depends on them.

## Transferable heuristics extracted

1. **Robustness should be decomposed into separate reviewer questions, not represented by one aggregate metric.**
2. **State the operating constraint before each result whose interpretation depends on it.**
3. **Keep the same operating-point semantics across plots, tables, algorithms, and prose unless a change is explicitly labeled.**
4. **A robustness component need not help everywhere; identifying the regime where it matters is more credible than universal-superiority language.**
5. **Slow degradation under worsening conditions is an archival result in its own right.**
6. **Error-mode analysis can be more informative than another mean score because it distinguishes false alarms from missed detections.**
7. **Calibration/reliability claims require an explicit mapping from model score to probability/confidence.**
8. **Deployment claims should have their own evidence: compute, memory, latency, and preferably measured hardware behavior.**
9. **Equations, pseudo-code, implementation text, and figure captions must define the same algorithm.**
10. **A short end-of-Related-Work synthesis can efficiently convert literature into method requirements.**
11. **Question-oriented Results subsection titles reduce reviewer effort in long journal articles.**
12. **Negative ablation results should be used to localize mechanism claims rather than hidden.**
13. **Keep raw scientific evidence partitions visible when “real” and “synthetic” data are combined.**
14. **A dedicated Discussion is still necessary even when Results contain substantial interpretation.**

## DQNGuard-specific synthesis from this exemplar

GRETEL strengthens four concrete design choices for the DQNGuard journal.

### 1. KR must remain visible as the operating cost

GRETEL repeatedly reports severe-condition behavior under a fixed false-alarm constraint. DQNGuard's analogous discipline is:

- U-F1 improvement is meaningful only beside controlled KR;
- selector/gate comparisons should not silently change the known-rejection operating point;
- figures/captions should state the operating condition where interpretation depends on it.

### 2. Tail suppression deserves its own Results question

The strongest archival story is not only that the B/C gate raises mean U-F1. It is that the gate suppresses catastrophic Rule-C regimes while retaining a low known-rejection cost.

That should be a named Results subsection, not a paragraph buried under aggregate performance.

### 3. Selector complementarity should be presented like a regime-specific ablation

GRETEL's cross-attention result is useful because it shows:

- easy/local regime: little benefit;
- hard/nonstationary regime: larger benefit.

Our analogous story is:

- Rule B and Rule C are not globally ordered;
- each captures useful target-blind evidence in different regimes;
- B-margin identifies when Rule C is unsafe/useful;
- the gate exploits complementarity rather than declaring one selector universally best.

### 4. Consistency is part of reviewer defense

The paper's own inconsistencies provide a checklist for us:

- one definition of each score;
- one definition of each threshold;
- one operating-point story;
- one count for each baseline/case set;
- diagnostic quantities labeled every time;
- equations and pseudo-code mechanically cross-checked before submission.

This is a direct implementation of the hostile-reviewer doctrine.
