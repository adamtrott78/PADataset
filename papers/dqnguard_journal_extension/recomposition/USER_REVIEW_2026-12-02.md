# User Manual Review — 2026-12-02

## Status

This is the durable critique record for the reviewed 10-page DQNGuard archival draft.

Baseline:
- PADataset checkpoint: `ff8446b43bfa8a550845a9e3be24f9d2287a1a82`
- manuscript source: `cc9cb19a71b4958ee14371ea1f51c61061b52d08`
- reviewed PDF SHA-256: `df1e41fb3ec77aa81e987625ffdaeb9ec668b45f75c3a0ac536aace715d78ca4`
- exact successful build run: `46771599470`
- scientific experiments: **FROZEN**

The purpose of this file is not to preserve the user's wording verbatim. It preserves every substantive revision directive so a fresh chat can continue without relying on conversation memory.

---

# 1. Overall verdict

The draft is scientifically strong and already has a good high-level composition.

The main problem is **reader-interface contamination from the experiment infrastructure**.

The paper-production pipeline successfully created:
- a strong Introduction;
- strong Related Work;
- a mostly strong Methodology;
- an RQ-driven Results skeleton;
- explicit leakage and operating-cost boundaries.

However, much of the experimental/data/figure vocabulary was frozen **before** the paper-composition heuristics were fully developed. Internal labels, filenames, shorthand, plotting choices, and provenance concepts then leaked into reader-facing prose.

The repair must therefore be holistic:
1. rebuild publication terminology;
2. rebuild the figure/table plan from the paper's argument;
3. reconstruct old-vs-current experiment identity;
4. revise the middle sections using those new interfaces.

Do not rewrite strong material merely to create activity.

---

# 2. Sections to preserve

## Introduction and Related Work

User assessment: Sections I and II are the strongest part of the manuscript and should receive only targeted revision.

Preserve:
- operational open-world RF framing;
- clear motivation for preliminary-action detection;
- prior DQNGuard feasibility -> unresolved surrogate robustness question;
- RQ structure;
- compact literature progression.

Targeted fixes only:
- remove vague uses of `journal` / `conference` as adjectives;
- consistently name the prior work as the original DQNGuard study or the specific fixed-Scan evaluation;
- make inherited DQNGuard explanation sufficiently self-contained for a reader who has not read the prior paper;
- propagate final selector/comparator terminology after the dictionary is frozen.

## Methodology

User assessment: generally very good and can become excellent with focused revision.

Preserve:
- target/surrogate formalization;
- known-rejection calibration logic;
- outer leave-one-target-out threshold fitting;
- clear leakage boundary;
- gate mathematics where it actually aids auditability.

Repair:
- remove `journal-specific`, `journal novelty`, `journal method`, and similar phrases;
- remove implementation identifiers from prose;
- replace A/B/C project names if the confidence/feature geometry framing yields better names;
- explain surrogate-open calibration in plain language;
- explicitly state that the true held-out unknown is never used in surrogate selection;
- add enough inherited DQNGuard/data/CNN context for a new reader.

---

# 3. Central new method framing

This is the most important conceptual insight from the manual review.

The current draft treats Rules B and C as two arbitrary complementary experts.

A stronger scientific framing is that they use **two complementary geometric views of novelty**:

1. **confidence-space geometry**
   - examines how candidate surrogate-open samples perturb the classifier's output/confidence structure;
   - does not require the learned feature space to form clean, centroid-separated clusters;
   - can therefore capture novelty when feature clusters overlap or have complicated geometry.

2. **feature-space geometry**
   - examines separation in the learned embedding/feature representation;
   - is a standard and interpretable anomaly/novelty cue;
   - provides independent evidence when confidence-space behavior enters a regime where the confidence-based selection is unreliable.

The final selector is therefore better understood as **geometry-adaptive surrogate selection**:
- use confidence-space evidence under one regime;
- use feature-space evidence under the complementary regime identified by the confidence-margin gate.

The manuscript must make the direction of the gate intuitive:
- low versus high confidence-margin;
- which side selects the confidence-space surrogate;
- which side selects the feature-space surrogate;
- why that behavior is learned/evaluated without true-target data.

Do not call these “completely unrelated rules.”

Do not imply that one geometry source is globally superior.

The final terminology must be chosen after terminology heuristics and exact score semantics are frozen.

---

# 4. No-target-leakage requirement

This must become impossible to miss.

The paper must explicitly explain:
- what a surrogate-open behavior is;
- why a surrogate is needed;
- which four candidate surrogates exist for one held-out target;
- what known/calibration evidence each selector may observe;
- that the **true held-out unknown / target-open samples are not used to choose the surrogate**;
- that target U-F1/KR/OSR outcomes are revealed only after a selection is fixed, for evaluation.

This belongs:
- in the plain-language Methodology setup;
- in the cross-fitting explanation;
- in Experimental Design;
- locally beside any retrospective upper-bound comparison.

Do not hide this behind project jargon such as “target-open firewall.”

---

# 5. Terminology problems to eliminate

Reader-facing prose/figures should not use:
- `PA1`, `PA2`, `PA3`, `PA4`, `PA8`;
- mixed labels such as `Burst/PA2` or `Hop/PA4`;
- `p0t0`, `p1t0`, etc.;
- “six-rep”;
- “target×rep group”;
- “decision group” without a plain-language definition;
- `confidence_geometry_score`;
- `sur_centroid_margin_median`;
- `Frozen_BC_margin_gate_v1`;
- vague “journal evidence,” “conference evidence,” “journal performance,” “journal problem,” “journal method” language;
- casual “DQN-IDS-style” if a more professional source-linked comparator name is available;
- unnecessary “meta-oracle” naming for a simple retrospective best-of-two comparison.

Stable behavior names:
- Scan
- Burst
- Sustain
- Hop
- Replay

Preferred metric labels:
- Unknown F1
- Known rejection
- OSR macro-F1

Use abbreviations U-F1 / KR / OSR macro-F1 only after they are introduced and where space requires them.

Known operating constraint:
- use a consistent **known-rejection budget** formulation;
- avoid “known-budgeted.”

---

# 6. Rule A

Rule A currently reads as difficult to understand because “surrogate calibration-open recall” is not self-explanatory.

Before deciding whether it remains in Methodology:
- determine its exact scientific role;
- explain in plain language what samples are being recalled as open and at what threshold;
- decide whether it contributes to the final method or is only an experimental baseline.

If Rule A does not participate in the final geometry-adaptive method, strongly consider:
- removing A/B/C as the publication-facing paradigm;
- retaining the historical Rule-A selector only as a baseline in Results/Table;
- giving the final method confidence-space / feature-space terminology.

Do not preserve A/B/C solely because the experiment files use those letters.

---

# 7. Inherited DQNGuard/data/model exposition

Assume the reader has not read the original DQNGuard paper.

The recomposed paper should compactly explain:
- OTA windows;
- raw I/Q representation;
- FFT representation;
- DCT representation;
- polar magnitude/phase representation;
- eight total feature channels;
- adaptive average pooling used to reduce the sequence to the current surviving `L=16,384` experimental lineage;
- enough CNN architecture to understand where confidence/logit/embedding evidence comes from;
- the DQNGuard decision layer and the surrogate-open calibration role.

Verified current architecture notes:
- eight independent branches, one per feature channel;
- Conv1d branch progression 1->32->64->128;
- BatchNorm + LeakyReLU;
- branch AdaptiveAvgPool1d(1);
- eight 128-value branches -> 1024 concatenated values;
- MLP 1024->1024->512->256;
- classifier produces fold-known logits;
- shared OSR collection uses the 256-value MLP embedding.

The old accepted-paper 8,192 wording should not force a provenance-conflict paragraph into the new article. Current paper-facing truth is 16,384. Historical records may preserve the old wording as history.

An updated hero figure is strongly favored because it can explain:
1. raw OTA / transformations;
2. CNN evidence flow;
3. surrogate-open calibration;
4. true-target quarantine;
5. confidence-space selector;
6. feature-space selector;
7. adaptive gate;
8. final known-rejection-budgeted decision.

---

# 8. Experimental replication vocabulary

The current six settings are internally:
- `p0t0`
- `p1t0`
- `p2t0`
- `p3t0`
- `p4t0`
- `p0t1`

These labels are forbidden in reader-facing prose/figures.

Before replacing them, recover exact semantics from executable/config provenance.

The user recalls that the design intentionally varies dataset partitioning and includes a separate model-initialization variation. Verify this exactly before freezing terminology.

The paper should then explain:
- what is held constant;
- what changes across the five partition replications;
- what the initialization replication changes;
- why partition/init variation matters for OSR robustness;
- why six replications give stronger evidence than one favorable run.

Use “six replications,” not “six-rep.”

---

# 9. Original DQNGuard versus present study

This comparison must be reconstructed factually before prose explains performance differences.

Known historical anchors:
- original fixed-Scan DQNGuard headline Unknown F1 approximately 0.865;
- original OSR macro-F1 approximately 0.881;
- original mean known rejection approximately 0.050;
- original target-surrogate transfer study existed;
- current study evaluates all 20 ordered directions across six replications.

Questions to resolve from exact provenance:
- data partition identities;
- model initialization seed identities;
- training duration / early stopping / tuning regime;
- model configuration;
- input-length/cache identity;
- exact fixed-Scan results under current evaluation;
- exact old 20-direction mean;
- whether current improvements can legitimately be attributed to more thorough training;
- whether Scan-surrogate degradation can legitimately be attributed to partition/seed differences.

Do not write a causal explanation until this comparison artifact exists.

---

# 10. Figure/table critique

Current figure assets are provisional.

## Figure 1
Strong and central.
- directly answers RQ1;
- keep as a main visual unless a better redesign emerges;
- diagonal should be blank / not applicable, never “invalid”;
- current size may be reducible;
- consider an old-vs-current comparison only if it earns a unique role in explaining why the extension exists.

## Figure 2
Current three-method heatmap repeats the DQNGuard matrix already shown in Fig. 1.
- reconsider whether the DQNGuard panel should remain;
- preserve a common scale if a cross-method directional comparison remains useful.

## Figure 3 versus Table I
Both summarize aggregate method behavior.
- likely redundant;
- keep both only if one provides a distinct qualitative tradeoff insight unavailable from the exact-value table.

Preferred table labels:
- Unknown F1
- Known rejection
- OSR macro-F1
or the already-defined abbreviations if full labels do not fit.

## Figure 4 versus Table II
Same redundancy test.
- do not retain a figure merely because it already exists.

## Figure 5 — gate mechanism
Needs redesign or much stronger annotation.

Current interpretive burden is too high.

The reader should instantly understand:
- x-axis: confidence-selector margin;
- which side of the threshold selects confidence-space geometry;
- which side selects feature-space geometry;
- y-axis: which selector would have produced higher held-out U-F1;
- which quadrants represent correct switching;
- which quadrants represent mistakes.

Important cases discussed in prose should be labeled using behavior + human-readable replication description, not PA IDs or p#t#.

If a new axis transformation makes “good” and “bad” directionally consistent without distorting the scientific meaning, consider it. Otherwise explain desirable quadrants visually.

## Figure 6
Meaningful, but the current draft barely references it despite its size.
- if retained, introduce it before display and explicitly use it in RQ4;
- remove PA numeric aliases.

## Figure 7
Conceptually useful.
- current placement interrupts Discussion;
- replace “decision group” with reader-facing wording;
- make zero regret visually interpretable;
- ensure axes cannot be mistaken for impossible negative F1;
- emphasize the final selector's strong median/typical behavior if supported.

## Figure placement
The current page 7 has an unacceptable right-column whitespace void.
This is not only cosmetic: float layout currently weakens the argument sequence.

Final layout audit must treat white space, section splitting, figure proximity, and float order as composition variables.

---

# 11. Results-specific directives

Preserve the four-RQ architecture.

Strong composition:
- Fig. 1 directly answers RQ1;
- Results introduction is useful;
- RQ1 wording is strong.

RQ2:
- Unknown F1 and Known rejection are co-equal operating criteria;
- OSR macro-F1 provides the joint system-level summary;
- VarMax's higher U-F1 cannot be interpreted without its much higher KR.

RQ3:
- report confidence intervals consistently for gate U-F1, KR, and OSR macro-F1 if the frozen evidence supports all three;
- repair the paragraph break around “No single rule is sufficient, however...”;
- integrate the geometry-adaptive framing.

RQ4:
- label points that are discussed;
- use real PA names only;
- replace p#t# with human-readable replication descriptions;
- explain the gate plot quadrants before detailed interpretation;
- explicitly reference every retained large visual.

Figure/table references:
- never hand-mix “Figure 2,” “Fig. 3,” “Table 1,” etc.;
- define LaTeX reference macros/conventions once and use them everywhere.

---

# 12. Discussion directives

Preserve:
- known-rejection interpretation paragraph;
- Leakage and Deployment Boundary;
- relationship to VarMax surrogate-all.

Reframe:
- confidence geometry + feature geometry are two sides of the same novelty-selection problem;
- discuss why one representation can cover a failure regime of the other.

VarMax surrogate-all must be explained early enough that the later Discussion comparison is understandable.

Limitations:
- use real behavior names;
- remove malformed punctuation such as period-plus-colon subsection labels;
- remove experiment shorthand;
- describe multiple unknown classes plainly.

Current “Reproducibility and Provenance” subsection should be removed from the paper-facing Discussion.
Replace it later with a concise public availability statement:
- public GitHub repository;
- dataset release / Kaggle URL when available;
- enough reproduction instructions for figures/results.

Internal CSV/JSON names, SHA bookkeeping, and runtime provenance remain in the repository, not the article body.

---

# 13. Conclusion

The current conclusion is mostly strong but should be repaired.

Remove:
- mixed labels such as Hop/PA4;
- “The result is therefore X, not Y” contrast construction.

Do not end the article with a limitation dump.

The final lines should leave the reader with the scientific significance:
- surrogate choice can be made more robustly without observing the true unknown;
- complementary geometry makes open-world RF detection less dependent on a lucky surrogate;
- the work turns a hidden calibration dependency into an explicit, auditable selection problem.

Limitations still belong in Discussion and can be acknowledged compactly before the final significance sentence.

---

# 14. Venue/page-budget direction

Advisor guidance from Gokhan Kul:
- aim around 12 pages;
- the prior DQNGuard paper was a main conference publication, not a workshop;
- reviewers will expect substantial development;
- avoid the appearance of reheated conference work.

Candidate venues:
- IEEE Transactions on Signal Processing (TSP)
- IEEE Transactions on Dependable and Secure Computing (TDSC)

Current composition policy:
- do not optimize for the former IoT-J 8-free-page concern;
- allow the article to reach its complete natural length;
- strategically compress only after the recomposed story exists.

Official TSP facts verified 2026-12-02:
- initial regular paper: max 13 double-column pages;
- revised regular paper: max 16 double-column pages;
- mandatory overlength charges currently begin beyond 10 published pages at $220/page;
- conference-derived journal papers must cite the conference work and provide clearly identifiable added benefit such as additional analysis, algorithmic enhancements, completeness of exposition, extensive validation, or new analysis.

Official IEEE Computer Society guidance verified 2026-12-02:
- regular Transactions published-length baseline is 12 formatted pages; journal-specific submission limits may differ;
- prior work must be cited and the new submission must clearly identify substantively novel/different contributions;
- do **not** freeze an unverified “TDSC = 14-page submission limit” claim from an AI overview.

---

# 15. Work order

1. freeze this critique and reader-facing heuristics;
2. recover exact replication/seed semantics;
3. create publication terminology dictionary;
4. reconstruct original-vs-current experiment/training identity;
5. redesign article/hero figure/figure-table plan;
6. revise Section III;
7. rebuild Section IV;
8. rebuild Section V together with figures, RQ by RQ;
9. rebuild Discussion and Conclusion;
10. harmonize Sections I/II/Abstract;
11. evaluate TSP vs TDSC fit;
12. exact-head build, page-render audit, hostile/rushed-reader review;
13. create self-contained Overleaf ZIP;
14. obtain advisor feedback;
15. presentation follows the stabilized manuscript.

No manuscript prose edits before steps 1–4 are durable.
