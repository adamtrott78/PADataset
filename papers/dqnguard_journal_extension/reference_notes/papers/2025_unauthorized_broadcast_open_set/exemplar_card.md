# Exemplar Card — An Open-Set Supervised Anomaly Detection Method for Unauthorized Broadcasting Identification

## Identity

**Authors:** Bowen Zhang, Fuhui Zhou, Rui Ding, Ming Xu, Yuan Yang, Qihui Wu  
**Venue:** IEEE Internet of Things Journal  
**Year:** 2025  
**Volume / issue:** 12(24)  
**Pages:** 54150–54162  
**DOI:** 10.1109/JIOT.2025.3621324  
**Analyzed version:** published IEEE Xplore PDF  
**Rendered length:** 13 pages  
**PDF SHA-256:** `ba8488a38f575b6b458644244a3fcc19c64dc922e4bfa29343e2eccb5c785570`  
**Mathpix MD SHA-256:** `27209c096826b6ac357946089b20ac7ac7f32120eddf5c54594d8b4f355900db`

Three-view verification details: `manifest_verified.json`.

## Decision

**ANALYZED / CORE_MODEL**

Primary roles:

- RF_OPEN_SET_MODEL
- JOURNAL_VENUE_STYLE_MODEL
- RESULTS_NARRATIVE_MODEL
- CLAIM_BOUNDARY_MODEL
- HARD_CONDITION_ROBUSTNESS_MODEL
- UPDATE_EFFICIENCY_MODEL

This paper is one of the closest communication exemplars to the DQNGuard journal extension because it combines RF sensing, open-set anomaly detection, difficult signal conditions, known-vs-unknown anomaly reasoning, generalization tests, and resource-aware online updating in a 13-page IoT-J format.

It is not a model for our overall scientific claim structure because it has no dedicated Discussion section and sometimes extrapolates beyond the evidence more aggressively than DQNGuard should.

## Why this paper is in the library

It fills four communication gaps.

1. **RF open-set framing:** it explains why unknown RF behaviors must be separated from authorized/known behavior in an operational radio-monitoring setting.
2. **Long-form Results sequencing:** it does not stop at one aggregate benchmark; it moves through hard conditions, temporal shift, component behavior, cross-dataset generalization, and update efficiency.
3. **Claim-boundary pressure:** it repeatedly exposes performance degradation, sensitivity, and cost, which gives useful raw material for learning how to narrate robustness.
4. **Journal page economy:** it carries a large method and 16 figures / 8 tables in 13 pages without allocating a separate Discussion.

For DQNGuard, the most valuable transfer is the **ordering of evidence**, not the architecture itself.

## Verified source / completeness

The uploaded PDF and Mathpix pair exactly match the frozen source fingerprints in `REMAINING_EXEMPLAR_SOURCE_MANIFEST.md`.

- PDF: 13 pages, US Letter, IEEE Xplore published version.
- PDF metadata DOI: `10.1109/JIOT.2025.3621324`.
- All 13 pages rendered at 200 DPI and visually inspected at readable scale.
- Contact sheet created and used for page-order / pacing orientation.
- Mathpix begins with the exact title, authors, abstract, index terms, DOI, and Fig. 1.
- Mathpix ends with the complete References section through reference [40].
- 16 figure captions present and matched to the PDF.
- 8 table captions present and visually matched to the PDF.
- All numbered equations are present: (1)–(21), with (14a) and (14b) as the split pair.
- Major section/subsection headings match the published layout.

## Verified page / section architecture

Approximate published-PDF pacing:

- **p. 1–2:** Introduction; contributions conclude on p. 2; Related Work begins on p. 2.
- **p. 2–3:** Related Work.
- **p. 3–6:** Proposed Scheme.
  - p. 3: preprocessing / time-frequency input construction.
  - p. 4–5: TCAE + BGSVDD architecture and losses.
  - p. 6: adaptive-boundary geometry and GLSV update method.
- **p. 6–8:** Experimental Settings.
  - self-collected five-day FM dataset;
  - injected unauthorized signals;
  - ISR definition;
  - platform and training details.
- **p. 7/8–12:** Experimental Results.
  - hard ISR comparison;
  - cross-day validation;
  - component / boundary analyses;
  - WiSig generalization;
  - efficient update validation.
- **p. 13:** Conclusion + References.

Approximate information-budget share:

- Introduction: ~1.4 pages.
- Related Work: ~0.8 page.
- Method: ~3.2 pages.
- Experimental setup: ~1.3 pages.
- Results: ~5.2 pages.
- Conclusion: ~0.3 page.
- Remaining p. 13 space: references.

### DQNGuard transfer

A 10–12-page working draft can afford a similarly results-heavy center of gravity, but our inherited DQNGuard machinery should consume less Method space than this exemplar. The saved space should go to:

- robustness design;
- selector/gate information boundaries;
- per-target / per-rep failure evidence;
- KR operating-cost interpretation;
- dedicated Discussion / limitations.

## Page-1 framing analysis

Page 1 does four jobs quickly.

1. **Names an operational RF harm:** unauthorized broadcasting disrupts legitimate signals and adjacent spectrum.
2. **States the precise method gap:** existing approaches underuse known unauthorized data in dynamic open-set settings.
3. **Names the proposed mechanism in the abstract:** TCAE + BGSVDD + AMP + GLSV.
4. **Shows the system consequence visually:** Fig. 1 depicts unauthorized interference affecting IoT / aviation / broadcasting services.

The Introduction then grounds the problem with concrete frequency bands and critical-service examples before surveying methods.

### Strong transfer

The first page makes the reader understand the **radio-system failure before the ML machinery**.

### DQNGuard transfer

Open with the operational PA-classification failure:

- fixed-surrogate feasibility was strong;
- surrogate identity is not operationally stable;
- the wrong surrogate can turn a strong unknown detector into a catastrophic miss;
- the journal question is therefore robustness and target-blind selection, not merely a larger benchmark.

The reader should know that problem before seeing Rule B, Rule C, or the gate.

## Related Work pattern

Related Work uses three explicit buckets:

1. data-driven anomaly detection;
2. OSAD methods;
3. experience replay / updating methods.

The taxonomy is contribution-driven: each bucket maps to a part of the proposed system.

### Transfer

DQNGuard Related Work can use the same principle:

- RF preliminary-action / RF sensing context;
- open-set / unknown rejection;
- confidence/calibration and VarMax;
- DQN-style open-set decision methods;
- robustness / model-selection / surrogate-selection context.

Do not create categories that are not used later in the paper.

## Method exposition analysis

The method is exposed in reader order:

1. build a four-channel time/frequency input;
2. show the complete three-stage framework;
3. zoom into ATCN;
4. define reconstruction and SVDD losses;
5. define the adaptive anomaly margin from density + position;
6. visualize the geometry;
7. define GLSV update sampling;
8. move into experimental settings.

This is a strong **top-down -> component -> equation -> geometric interpretation** sequence.

### What works especially well

- Fig. 3 gives the complete operational flow before equations.
- Fig. 4 explains the internal temporal block only after the outer flow is visible.
- Fig. 5 turns AMP into a geometric story rather than leaving it as equations (13)–(16).
- Fig. 6 makes the online-update selection mechanism visually concrete.
- Equations are introduced only after prose has named the job being solved.

### DQNGuard transfer

For the B/C gate:

1. state the target-blind selection problem;
2. show the candidate-surrogate evidence flow;
3. define Rule B and Rule C in plain language;
4. show why they are complementary;
5. define B-margin;
6. define the gate decision;
7. define outer leave-one-target-out threshold fitting;
8. state forbidden target information;
9. only then present equations / pseudo-code.

## Figure / table inventory and rhetorical job

### Figures

1. **Fig. 1 — operational threat picture:** why unauthorized RF emissions matter.
2. **Fig. 2 — input construction:** time + frequency IQ concatenation.
3. **Fig. 3 — whole-framework architecture:** pretraining, boundary generation, boundary-guided optimization.
4. **Fig. 4 — ATCN detail:** internal temporal feature machinery.
5. **Fig. 5 — adaptive-boundary geometry:** density/position interpretation of AMP.
6. **Fig. 6 — GLSV selection geometry:** support-vector / distribution-preserving update intuition.
7. **Fig. 7 — real FM sample:** anchors the experiment in real signal data.
8. **Fig. 8 — injected unauthorized spectra:** shows anomaly construction across modulation settings.
9. **Fig. 9 — hardware platform:** makes collection/injection setup auditable.
10. **Fig. 10 — ROC under ISR:** aggregate operating tradeoff under hard interference.
11. **Fig. 11 — detection rate at fixed FPR:** compresses the robustness trend into one operating-point view.
12. **Fig. 12 — cross-day AUC:** exposes temporal distribution shift.
13. **Fig. 13 — latent t-SNE:** mechanism-oriented separation visualization.
14. **Fig. 14 — known-anomaly-ratio sensitivity:** tests whether using more known anomalies helps or harms unseen-anomaly generalization.
15. **Fig. 15 — sample-selection efficiency:** update quality vs retained sample count.
16. **Fig. 16 — latent distribution before/after retraining:** visual consequence of the update strategy.

### Tables

1. **Table I — network layer dimensions:** architecture reproducibility / burden reduction.
2. **Table II — ISR dataset parameters:** experiment setup freeze.
3. **Table III — TCAE ablation:** component contribution.
4. **Table IV — α/μ sensitivity:** boundary-design sensitivity.
5. **Table V — γ sensitivity:** loss-weight behavior.
6. **Table VI — equalized WiSig:** cross-dataset transfer under cleaner channel conditions.
7. **Table VII — nonequalized WiSig:** cross-dataset transfer under harder channel conditions.
8. **Table VIII — GLSV vs full-sample time:** computational cost / adaptation tradeoff.

### Transfer

The visuals are not decorative. Each answers a distinct reviewer question.

DQNGuard should apply the same discipline to F1–F8 / T1–T4:

- heatmaps = where transfer fails;
- method comparison = whether the effect is DQNGuard-specific;
- selector progression = whether target-blind evidence helps;
- gate explanation = why arbitration works;
- per-target view = whether a single target drives the result;
- regret/tail figures = whether catastrophic cases are suppressed;
- KR tables = whether unknown gains were purchased by rejecting known data.

## Results progression analysis

The Results section has a particularly transferable five-stage ladder.

### Stage 1 — hard-condition primary comparison

The paper begins with ISR degradation and compares multiple baselines using:

- ROC curves;
- detection rate at fixed FPR.

This establishes the main claim under the operational stressor first.

### Stage 2 — temporal / distribution shift

Cross-day testing asks whether the same model remains stable as the capture day moves away from training day.

The paper explicitly acknowledges that all methods degrade over time, while arguing that the proposed method degrades more slowly.

### Stage 3 — component and mechanism evidence

The paper then decomposes why the method behaves differently:

- ATCN ablation;
- latent-space visualization;
- known-anomaly-ratio behavior;
- hyperparameter sensitivity.

This is the mechanism / design-justification layer.

### Stage 4 — broader-domain validation

WiSig equalized and nonequalized experiments ask whether the boundary method transfers outside the self-collected FM task.

Importantly, the nonequalized condition is harder and produces lower metrics / larger variability.

### Stage 5 — adaptation / efficiency

The last Results subsection evaluates the update strategy by:

- retained sample count;
- TNR;
- latent-space effect;
- preprocessing/training time;
- epochs.

The paper ends Results on a practical cost/performance question rather than another accuracy curve.

### DQNGuard transfer — high priority

A strong DQNGuard Results order can mirror the logic without copying the content:

1. **surrogate-transfer heterogeneity under the frozen operating point**;
2. **method-level comparison + KR visibility**;
3. **Rule A/B/C behavior and complementary failure regimes**;
4. **cross-fitted B/C gate + target/rep stability + catastrophic-tail suppression**;
5. **diagnostic oracle-gap accounting + residual failures / practical selection limits**.

The reader should move from **phenomenon -> mechanism -> robust policy -> remaining cost**, not through a flat list of figures.

## Discussion / limitations analysis

There is **no standalone Discussion section**.

Discussion-like interpretation is embedded in Results and the paper goes directly from efficient-update validation to Conclusion.

### Useful honesty already present

The Results do acknowledge several unfavorable behaviors:

- cross-day performance gradually declines as test day diverges from training day;
- TCAE-BGSVDD shows a slight AUC decline when known-anomaly ratio becomes high;
- nonequalized WiSig results are lower and more variable than equalized results;
- after GLSV retraining, compactness of the original normal distribution slightly decreases;
- full-sample training may be more accurate but costs substantially more resources.

These are good local examples of not hiding negative effects.

### What is missing

The paper does not collect these into a coherent limitations argument.

It does not clearly delimit:

- how far the five-day / one-city FM evidence generalizes;
- whether the injected anomalies represent the full unauthorized-broadcast distribution;
- limits of t-SNE as mechanism evidence;
- sensitivity to deployment frequency bands / hardware;
- the distinction between demonstrated real-time behavior and suggested future applicability to broader 6G scenarios.

### DQNGuard boundary

Do not emulate the missing Discussion.

Our paper needs a dedicated Discussion/Limitations section that states:

- five-PA taxonomy scope;
- one dataset/capture lineage;
- surrogate-availability assumption;
- residual Hop/PA4 miss;
- diagnostic-oracle non-deployability;
- target-blind/no-leakage boundary;
- generated surrogates and multi-unknown scenarios as Future Work.

## Writing-style analysis

### Strengths

- section-opening orientation sentences tell the reader what the next experiment asks;
- major subsections are question-like and operational;
- figures are introduced close to the prose that interprets them;
- method equations are usually preceded by a plain-language purpose;
- repeated “to evaluate…” framing lowers reviewer effort;
- the paper uses one dominant stress variable (ISR) early, then adds temporal and dataset shifts later.

### Weaknesses

- some prose is dense and repetitive;
- several interpretations jump from correlation/ablation to strong causal language;
- phrases such as “set a new benchmark,” “highly suitable,” “scalability and reliability,” and broad 6G claims are stronger than necessary;
- t-SNE separation is sometimes treated as stronger evidence than a visualization warrants;
- the Conclusion is contribution-summary only and does not close limitations.

### DQNGuard style transfer

Use the paper's **orientation discipline** but a more conservative evidentiary voice.

Prefer:

- “supports the interpretation…”
- “is consistent with…”
- “under the evaluated five-PA setting…”
- “the cross-fitted gate suppresses…”
- “the remaining PA4/Hop miss shows…”

over generic superiority language.

## Explicit DO EMULATE

- operational RF failure framing on page 1;
- contribution list tied directly to the method/evaluation modules;
- top-down method figure before equation detail;
- geometric visualization when it genuinely clarifies a decision boundary;
- experimental setup frozen before major claims;
- hard-condition evaluation first;
- fixed-operating-point metric beside global ROC-style evidence;
- explicit cross-day / distribution-shift test;
- component analysis after the main result, not before;
- paired clean/hard generalization conditions;
- practical update/cost analysis late in Results;
- local acknowledgment of performance degradation;
- section-opening sentences that state the question being answered.

## Explicit DO NOT EMULATE

- omission of a dedicated Discussion/limitations section;
- architecture-level detail for inherited machinery that is not journal novelty;
- promotional “new benchmark” / broad deployment language unsupported by the evaluated scope;
- treating t-SNE plots as proof of mechanism;
- implying causal explanations when ablation only supports association;
- broad 6G generalization from a narrow benchmark;
- using many visuals unless each carries a unique argumentative job;
- ending Results without synthesizing residual failures into explicit limitations.

## Transferable heuristics extracted

1. **Put the operational RF harm before the ML abstraction.**
2. **Use the first large method figure to show the complete decision flow before equations.**
3. **When a loss or selector has geometric meaning, visualize that geometry once rather than explaining it repeatedly.**
4. **Freeze dataset / stressor / operating point before asking the reader to interpret results.**
5. **Begin Results with the primary stress condition, not an easy nominal case.**
6. **After the main benchmark, test an orthogonal shift axis (time, target, seed, dataset) to turn accuracy into robustness evidence.**
7. **Use component analyses to explain the main result, not as an isolated checklist.**
8. **A good long-form Results section progresses from phenomenon -> robustness shift -> mechanism -> broader validation -> cost.**
9. **Pair performance gains with an operating-cost metric at a fixed condition.**
10. **Acknowledge monotonic degradation or residual failure directly; “degrades more slowly” can be more credible than “is robust.”**
11. **End the empirical story on an efficiency / deployability tradeoff when deployment is part of the claim.**
12. **Do not confuse local result interpretation with a full Discussion; archival robustness papers still need explicit scope limits.**
13. **Use strong cross-dataset evidence cautiously; different datasets can validate a mechanism without proving universal deployment readiness.**
14. **Orientation sentences have high clarity improvement per added line and are worth the page budget.**

## DQNGuard-specific synthesis from this exemplar

The most useful direct manuscript heuristic is:

> **Results should be staged as an argument about robustness, not a catalog of figures.**

For DQNGuard that means:

- first show that surrogate identity creates large transfer dispersion;
- then show DQNGuard / DQN-IDS-style / VarMax under the same evidence partition;
- then explain why Rules B and C fail differently;
- then show that the cross-fitted gate selects between those regimes without target leakage;
- then prove that U-F1 improvement remains coupled to controlled KR;
- then show tail suppression, residual misses, and oracle gap;
- finally move those residuals into a real Discussion rather than burying them.

This paper strengthens the case that the journal should be **results-heavy and mechanism-oriented**, while our dedicated Discussion should be stronger than this exemplar's.
