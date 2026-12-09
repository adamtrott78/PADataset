# 12 — User Manual Critique Architecture Crosswalk

Status: **PRIMARY USER-CRITIQUE CROSSWALK — 2026-12-03**

Source authority:
`papers/dqnguard_journal_extension/recomposition/USER_REVIEW_2026-12-02.md`

Exact reviewed baseline:
- PADataset checkpoint: `ff8446b43bfa8a550845a9e3be24f9d2287a1a82`
- manuscript source: `cc9cb19a71b4958ee14371ea1f51c61061b52d08`
- reviewed PDF SHA-256: `df1e41fb3ec77aa81e987625ffdaeb9ec668b45f75c3a0ac536aace715d78ca4`
- build run: `46771599470`

Purpose:
preserve the user's high-effort manual critique as a first-class architecture authority before freezing the TDSC article.

This document does **not** merely restate generic heuristics. It records how every substantive directive from the Dec. 2 critique survives, changes, or is superseded after the TDSC technical and writing exemplar syntheses.


# 0. Priority / force map

## Central article contribution clarification

The user has clarified that the **vocabulary repair and the B/C paradigm shift are not secondary editorial cleanup**. They are tightly coupled to the article's main scientific contribution over the original DQNGuard study.

The publication must recast the former Rule B / Rule C machinery as two complementary scientific views of novelty:

- **confidence-space geometry** — novelty evidence expressed in the classifier-output/confidence structure;
- **feature-space geometry** — novelty evidence expressed in the learned embedding/feature structure.

The article's main new methodological contribution is then the **geometry-adaptive surrogate-selection paradigm** that decides which geometric view to trust without observing the true unknown target.

This framing should be prominent in:
- the article problem statement;
- contribution bullets;
- method overview;
- public selector terminology;
- primary mechanism visual(s);
- Results interpretation;
- Discussion/significance;
- Conclusion.

Therefore, old A/B/C project naming is not merely stylistically undesirable; it actively obscures the scientific novelty and should not organize the paper.

The original DQNGuard contribution remains the inherited open-world RF detection foundation. The present article's central extension is the shift from a fixed-surrogate assumption to **target-blind, geometry-adaptive surrogate selection using complementary confidence-space and feature-space evidence**.


The Dec. 2 critique is **not a flat checklist**. Directives carry different force.

Priority is inferred from:
- explicit user emphasis in the critique;
- language such as **“main problem,” “most important conceptual insight,” “must become impossible to miss,” “should not use,”** and **“do not”**;
- whether the directive protects scientific validity / reader interpretation versus merely preserving a currently successful manuscript surface.

## Tier 1 — LOAD-BEARING / HIGHEST PRIORITY

These control architecture and wording even if satisfying them requires changing previously strong sections.

### T1.1 — Rebuild publication vocabulary / remove experiment-infrastructure leakage

The critique's governing diagnosis is that the manuscript's main defect is **reader-interface contamination from experiment infrastructure**.

This includes:
- publication-facing terminology;
- removal of code/project labels;
- behavior names;
- metric names;
- selector names;
- comparator names;
- replication language;
- diagnostic upper-bound language;
- removal of CSV/JSON/SHA/run-oriented prose.

**This is the highest-priority user directive in the critique.**

A section may be restructured or rewritten if necessary to satisfy this vocabulary/interface requirement.

### T1.2 — Geometry-adaptive scientific framing

The critique explicitly calls confidence-space + feature-space geometry **“the most important conceptual insight from the manual review.”**

This is therefore architecture-level, not cosmetic terminology.

The final manuscript must present:
- confidence-space geometry;
- feature-space geometry;
- their complementary roles;
- geometry-adaptive selection;
- intuitive switching direction.

Any old A/B/C presentation that obscures this framing loses.

### T1.3 — No-target-leakage / target-blind information boundary

The critique says this **“must become impossible to miss.”**

This is a validity requirement:
- define surrogate-open behavior;
- define available evidence;
- state true-target unavailability;
- state when target outcomes become visible;
- distinguish deployable selection from retrospective evaluation.

If a section arrangement makes this boundary less obvious, change the section arrangement.

### T1.5 — No false contrast / strawman rhetoric

The user clarified that contrast constructions are **not banned outright**. They are acceptable when a real competing interpretation exists and rejecting it improves precision.

The prohibited failure mode is:
- inventing an obviously weak interpretation X;
- claiming “this is not X” when X is actually true;
- using that false denial only to make Y sound like the important contribution.

For this article, it is true that the study substantially expands robustness evidence **and** that its central methodological contribution is geometry-adaptive surrogate selection. The manuscript must state both accurately when both matter. It must not deny the expanded-evidence contribution merely to foreground the geometry contribution.

Default prose should state the positive scientific claim directly. Contrast is reserved for genuine ambiguity.

### T1.4 — Reader-facing scientific names over project history

Direct bans on PA IDs, p/t shorthand, six-rep, code variables, DQN-IDS-style, meta-oracle language, known-budgeted, and publication-type adjectives are hard constraints.

These are not optional cleanup items.

---

## Tier 2 — STRONG SCIENTIFIC / ARGUMENTATIVE DIRECTIVES

These should normally survive, but their exact surface may change.

- self-contained inherited DQNGuard/data/model exposition;
- target/surrogate formalization;
- known-rejection operating interpretation;
- cross-fitting semantics;
- four major Results questions / evidence jobs;
- target-surrogate matrix as central evidence;
- residual/failure analysis;
- geometry-complementarity Discussion;
- VarMax relationship where scientifically useful;
- exact historical/current comparison discipline;
- figure/table redundancy elimination;
- conclusion significance landing.

These are important because they determine what the article proves and how a reviewer can audit it.

---

## Tier 3 — PRESERVATION PREFERENCES / SUCCESSFUL CURRENT SURFACES

These are **not frozen architecture**.

Examples:
- Introduction and Related Work were judged the strongest parts of that draft;
- Methodology was judged generally very good;
- the current conclusion was judged mostly strong;
- an updated hero/orientation figure was strongly favored.

Interpretation:
**preserve the successful scientific functions and good prose where they remain useful; do not preserve section boundaries, placement, or wording merely because the old draft was good.**

The new TDSC architecture may:
- restructure these sections;
- move material;
- merge/split subsections;
- change Related Work placement;
- replace the hero concept;
provided the high-value content and Tier-1/Tier-2 directives are better served.

---

## Tier 4 — IMPLEMENTATION / PRODUCTION DETAILS

Important later, but they do not control architecture:

- LaTeX reference macro consistency;
- float whitespace;
- exact label placement;
- exact column width;
- point annotations;
- final table formatting;
- page-by-page render cleanup.

These become binding during component construction and final production.

---

## Conflict rule

When two critique directives conflict:

**Tier 1 > Tier 2 > Tier 3 > Tier 4.**

Example:
if preserving the old Introduction structure would force awkward Rule B/C language or obscure the target-blind boundary, **change the Introduction structure**.

The critique's section-preservation comments must never be used to block the more strongly emphasized vocabulary, geometry, or information-boundary repairs.

---

Classification:
- **PRESERVE** — carry directly into the TDSC architecture/rebuild.
- **STRENGTHEN** — preserve and give more explicit structural authority.
- **MODIFY** — preserve the underlying intent but change implementation because later evidence gives a better form.
- **OBSOLETE** — no longer needed because a factual/provenance question has already been resolved or a later user decision supersedes it.
- **DEFER TO COMPONENT REVIEW** — directive remains active but final implementation belongs to the later figure/table/section review.

The user's critique wins over generic exemplar preferences whenever both are compatible with TDSC requirements and frozen scientific evidence.

---

# 1. Overall verdict

Original critique:
the draft is scientifically strong and already has a good high-level composition; the main problem is reader-interface contamination from experiment infrastructure.

**Classification: PRESERVE — architecture-level constraint.**

This remains the governing diagnosis.

The rebuild is **not** authorized to behave as if the original manuscript were structurally bad.

The default action is:

- preserve strong scientific/story structure;
- remove internal/project vocabulary;
- rebuild evidence interfaces;
- strengthen self-contained exposition;
- repair visual rhetoric;
- strengthen the middle/results/discussion chain.

Do not rewrite strong material merely to create activity.

### Architecture consequence

The article architecture review must begin from:
**“what deserves preservation?”**
not:
**“how would we write a new paper from scratch?”**

---

# 2. Introduction and Related Work

Original critique:
Sections I and II are the strongest part of the manuscript and should receive only targeted revision.

Preserve:
- operational open-world RF framing;
- preliminary-action motivation;
- original DQNGuard feasibility → unresolved surrogate robustness question;
- RQ structure;
- compact literature progression.

Targeted repairs:
- remove vague conference/journal adjectives;
- consistently name original DQNGuard / fixed-Scan evaluation;
- ensure self-contained inherited explanation;
- propagate final selector/comparator terminology.

**Classification: PRESERVE and STRENGTHEN.**

Later exemplar analysis independently supports:
- operational failure before technical fix;
- narrowing problem funnel;
- explicit prior-work boundary;
- self-contained archival reading.

### Architecture consequence

Preserve the **successful functions** of the existing Introduction and Related Work:
- operational RF framing;
- preliminary-action motivation;
- original DQNGuard → unresolved robustness progression;
- compact literature logic.

Do **not** freeze:
- their exact section boundaries;
- Related Work placement;
- paragraph order;
- current wording.

These are Tier-3 preservation preferences. They may be reorganized if doing so improves the higher-priority vocabulary, geometry-adaptive framing, target-blind information boundary, or overall TDSC argument.

The correct default is:
**reuse strong material where it still fits, not preserve the shell.**

---

# 3. Methodology

Original critique:
Methodology is generally very good and can become excellent with focused revision.

Preserve:
- target/surrogate formalization;
- known-rejection calibration logic;
- outer leave-one-target-out threshold fitting;
- leakage boundary;
- gate mathematics where it aids auditability.

Repair:
- publication-history adjectives;
- implementation identifiers;
- A/B/C project naming;
- surrogate-open explanation;
- explicit true-unknown exclusion;
- inherited DQNGuard/data/CNN context.

**Classification: PRESERVE and STRENGTHEN.**

### Architecture consequence

Preserve the current Methodology's **scientifically correct formal content** where useful, but do not freeze its current section shell or organization.

The new architecture should ensure two reader-facing layers regardless of where they live:

1. a compact inherited DQNGuard/data/evidence-flow orientation;
2. a plain-language geometry-adaptive selector overview before detailed formalism.

The strongest current equations/calibration logic remain candidates for direct reuse.

---

# 4. Confidence-space + feature-space geometry framing

Original critique:
this is the most important conceptual insight from the manual review.

The current Rules B/C should be reframed as two complementary views of novelty:

- confidence-space geometry;
- feature-space geometry;

combined by a geometry-adaptive selector.

**Classification: STRENGTHEN — central method identity.**

Later exemplars strongly reinforce this framing:
- conceptual mechanism before formal detail;
- components should answer named failure modes;
- disagreement/complementarity is more informative than winner-take-all ranking.

### Architecture consequence

This framing must appear in:

- Introduction contribution preview;
- Methodology conceptual overview;
- final public selector terminology;
- Results mechanism/complementarity evidence;
- Discussion interpretation.

The architecture must **not** present B and C as arbitrary rules or unrelated baselines.

Do not imply:
- raw-score averaging;
- global superiority of either geometry;
- true-target outcome use in switching.

---

# 5. Gate direction must be intuitive

Original critique:
the manuscript must make low/high confidence-margin direction, selected expert, and no-target learning/evaluation intuitive.

**Classification: STRENGTHEN.**

### Architecture consequence

The gate/switching rule receives a dedicated explanatory surface:
- prose + equation;
- and a mechanism/regime visual only if that visual materially improves comprehension.

The figure/table system must not rely on project memory to decode:
- which side selects confidence geometry;
- which side selects feature geometry;
- what the vertical outcome axis means;
- which regions correspond to correct/incorrect switching.

---

# 6. No-target-leakage requirement

Original critique:
this must become impossible to miss.

Required explanation:
- what surrogate-open behavior is;
- why a surrogate is needed;
- four candidate surrogates for one target;
- allowed evidence;
- true target never used for surrogate choice;
- target outcomes revealed only after selection for evaluation.

Required placement:
- plain-language Methodology;
- cross-fitting explanation;
- Experimental Design;
- beside retrospective upper bounds.

**Classification: STRENGTHEN — non-negotiable scientific boundary.**

Later TDSC synthesis independently elevates the information boundary to a first-class scientific object.

### Architecture consequence

The final architecture should include a clearly named **information-boundary / target-blind selection subsection or equivalent unmistakable block**.

This is no longer merely “maybe a boundary paragraph.”

It needs an obvious reviewer destination.

The exact heading remains a wording decision, but the structural job is mandatory.

---

# 7. Terminology cleanup

Original critique bans:
- PA numeric aliases in public prose;
- mixed names such as Burst/PA2;
- p0t0 etc.;
- six-rep;
- target×rep group;
- unexplained decision group;
- code variable names;
- journal/conference evidence shorthand;
- DQN-IDS-style;
- unnecessary meta-oracle language;
- known-budgeted.

Stable public labels:
- Scan
- Burst
- Sustain
- Hop
- Replay
- Unknown F1
- Known rejection
- OSR macro-F1
- known-rejection budget

**Classification: PRESERVE — already promoted into the integrated policy.**

### Architecture consequence

No architecture proposal may use retired project labels as section/figure/table terminology.

---

# 8. Rule A

Original critique:
Rule A is difficult to understand and may be only a baseline.

Directive:
determine exact scientific role; if not part of final geometry-adaptive method, remove A/B/C as the public paradigm and retain Rule A only as a baseline with a descriptive name.

**Classification: PRESERVE, with implementation DEFERRED TO COMPONENT REVIEW.**

Later synthesis independently retires A/B/C as mandatory public terminology.

### Architecture consequence

Rule A gets **no dedicated method-architecture status merely because it is historically called Rule A**.

If it is needed:
- explain it in plain language;
- place it as a selector baseline/comparison;
- give it a descriptive public name.

The final mechanism architecture is confidence-space + feature-space + adaptive selection.

---

# 9. Inherited DQNGuard / data / model exposition

Original critique requires enough detail for a reader who has not read MILCOM:

- OTA windows;
- raw I/Q;
- FFT;
- DCT;
- polar magnitude/phase;
- eight channels;
- adaptive average pooling;
- current `L=16,384`;
- enough CNN architecture to locate confidence/logit/embedding evidence;
- DQNGuard decision layer;
- surrogate-open calibration.

Verified architecture details were recorded in the critique.

**Classification: PRESERVE and STRENGTHEN.**

Later vCNN/Invisible Finger analysis reinforces:
teach the relevant system/mechanism before asking the reader to interpret the new method.

### Architecture consequence

A compact **System / DQNGuard Background** block is required somewhere before the new selector formalism.

It should be concise but sufficient.

The old 8,192 historical wording does not belong in the main scientific narrative merely to preserve provenance conflict. Current paper-facing value remains `L=16,384`.

---

# 10. Hero / orientation figure concept

Original critique strongly favored an updated hero capable of showing:

1. RF observation / transforms;
2. CNN evidence flow;
3. surrogate-open calibration;
4. true-target quarantine;
5. confidence geometry;
6. feature geometry;
7. adaptive gate;
8. final decision.

**Classification: MODIFY, not discard.**

Later TDSC exemplars show:
- a page-1 hero is not mandatory;
- one comprehensive mechanism figure is valuable if legible;
- mechanism and information-boundary jobs may need separation.

### Architecture consequence

The **orientation/mechanism visual remains strongly favored**, because the user critique identified a concrete self-contained-reading problem it can solve.

What changes:
- it is not required on page 1;
- it is not required to be one monolithic figure;
- if combining inherited system + selector + quarantine makes it unreadable, split into:
  - compact system/evidence-flow figure;
  - target-blind selection/information-boundary figure.

Final choice belongs to architecture/visual review.

---

# 11. Replication vocabulary and semantics

Original critique:
recover exact semantics behind:
- p0t0...p4t0;
- p0t1;

then explain:
- what is held constant;
- five partition replications;
- initialization replication;
- why both matter;
- why six replications improve robustness evidence.

**Classification: PRESERVE.**

Current known reader-facing description:
**five dataset split seeds + one model initialization seed**.

### Architecture consequence

Experimental Design must contain a plain-language replication paragraph/table entry.

Internal shorthand remains prohibited.

If exact executable semantics require re-verification during drafting, re-open the evidence before final prose.

---

# 12. Original DQNGuard versus current study identity

Original critique:
do not make causal claims about performance changes until old/current experiment identities are reconciled.

**Classification: PRESERVE.**

### Architecture consequence

Historical performance may be used to establish context/extension boundary.

But direct causal statements such as:
- “performance changed because training was more thorough”;
- “Scan degraded because of split/seed changes”
remain prohibited unless exact provenance supports them.

A historical-vs-current comparison table is **not** automatically required.

---

# 13. Figure 1 — target-surrogate matrix

Original critique:
strong and central; directly answers RQ1; keep unless a better redesign emerges; empty/N/A diagonal.

**Classification: PRESERVE.**

Later technical/writing synthesis strongly confirms the target-surrogate matrix as high-value relational evidence.

### Architecture consequence

A target-surrogate matrix remains a **primary main-text visual candidate** and should anchor the first robustness/failure question.

Exact styling/size remains unfrozen.

---

# 14. Figure 2 — cross-method heatmaps

Original critique:
current three-method heatmap repeats DQNGuard matrix from Fig. 1; reconsider duplication.

**Classification: PRESERVE critique / MODIFY visual.**

### Architecture consequence

Do not keep repeated DQNGuard panel by default.

Possible final forms:
- only comparator matrices;
- combined matrix family with distinct purpose;
- table for method-level exact comparison plus a smaller directional visual.

Admission depends on unique reader question.

---

# 15. Figure 3 vs old Table I

Original critique:
likely redundant aggregate method summary.

**Classification: PRESERVE critique.**

### Architecture consequence

Default:
**keep one primary exact/trade-off surface, not both.**

Final choice follows:
- table if exact U-F1/KR/OSR comparison is the main job;
- figure only if it reveals a trade-off structure not obvious from exact values.

---

# 16. Figure 4 vs old Table II

Original critique:
same redundancy test for selector progression.

**Classification: PRESERVE critique.**

### Architecture consequence

No automatic retention.

One evidence object must have a unique job.

---

# 17. Figure 5 — geometry-adaptive regime / gate visual

Original critique:
concept valuable, current interpretive burden too high.

Required:
- intuitive x-axis;
- explicit threshold sides;
- explicit selected expert;
- clear held-out performance difference;
- correct/incorrect switching regions;
- readable case labels.

**Classification: PRESERVE job, MODIFY implementation.**

### Architecture consequence

A complementarity/switching visual remains a strong candidate **if** it explains why adaptive selection works.

It is not admitted merely because it exists.

---

# 18. Figure 6 — target-specific behavior

Original critique:
meaningful but poorly integrated; if retained, introduce and explicitly use in RQ4.

**Classification: PRESERVE job, DEFER TO VISUAL SELECTION.**

### Architecture consequence

Target-specific residual structure must appear somewhere.
Whether this exact figure survives depends on overlap with the residual-risk matrix / other tail visual.

---

# 19. Figure 7 — regret/rank

Original critique:
conceptually useful; bad placement; replace “decision group”; make zero regret clear; emphasize typical behavior if supported.

**Classification: PRESERVE job, MODIFY implementation.**

Later Better Be Computer exemplar independently supports disagreement/failure-set diagnosis.

### Architecture consequence

A regret/tail evidence surface remains a strong candidate near the end of Results, **before Discussion**.

---

# 20. Figure placement / whitespace

Original critique:
page-7 whitespace was a composition failure; final audit must treat white space, section splitting, figure proximity, and float order as composition variables.

**Classification: PRESERVE.**

### Architecture consequence

Page-by-page render audit remains mandatory during rebuild.
No final float strategy is frozen before manuscript-scale rendering.

---

# 21. Four-RQ Results architecture

Original critique:
**Preserve the four-RQ architecture.**
RQ1 wording/structure was explicitly judged strong.

Later integrated synthesis had left exact RQ count open because exemplars supported multiple possibilities.

**Classification: PRESERVE AS STRONG USER-SPECIFIC PRIOR.**

### Resolution

The user's manuscript-specific directive takes precedence over generic exemplar flexibility.

Therefore the architecture should retain **four major Results questions** unless architecture review reveals a concrete contradiction or redundancy.

Exact wording can be refined, but the four scientific jobs remain:

1. surrogate-transfer dependence;
2. method-level robustness / operating cost;
3. target-blind adaptive selection;
4. residual risk / tail failure.

This is now the default architecture recommendation.

---

# 22. RQ2 metric interpretation

Original critique:
Unknown F1 and Known rejection are co-equal operating criteria; OSR macro-F1 is the joint summary; VarMax U-F1 cannot be interpreted without its KR.

**Classification: STRENGTHEN.**

### Architecture consequence

RQ2 must be designed around the **operating point**, not a single-score leaderboard.

---

# 23. RQ3 geometry-adaptive framing

Original critique:
- confidence intervals consistently if supported;
- repair prose break;
- integrate geometry-adaptive framing.

**Classification: STRENGTHEN.**

### Architecture consequence

RQ3 is the main selector/mechanism answer:
confidence expert → feature expert → geometry-adaptive selection → cross-fitted operating evidence.

Do not frame it as “which rule wins?”

---

# 24. RQ4 residual-risk framing

Original critique:
- label discussed points;
- real behavior names;
- human-readable replication descriptions;
- explain gate quadrants first;
- explicitly reference retained visuals.

**Classification: PRESERVE and STRENGTHEN.**

### Architecture consequence

RQ4 must remain a real failure-analysis section, not a short cleanup paragraph.

---

# 25. Figure/table reference consistency

Original critique:
use consistent LaTeX reference macros/conventions.

**Classification: PRESERVE.**

Implementation detail for drafting/production.

---

# 26. Discussion — preserve known-rejection interpretation

Original critique:
preserve known-rejection interpretation paragraph.

**Classification: PRESERVE.**

### Architecture consequence

Discussion requires a dedicated operating-cost interpretation block.

---

# 27. Discussion — preserve Leakage and Deployment Boundary

Original critique:
preserve Leakage and Deployment Boundary.

**Classification: STRENGTHEN.**

### Architecture consequence

The exact old subsection prose is not automatically retained, but its job is mandatory.

Because the information boundary is central to the scientific validity, this material may partly migrate earlier into Methodology/Experimental Design while Discussion retains the deployment interpretation.

Thus:
- **method boundary early**;
- **deployment implication later**.

---

# 28. Discussion — VarMax surrogate-all relationship

Original critique:
preserve relationship to VarMax surrogate-all; explain it early enough for later Discussion comparison.

**Classification: PRESERVE, terminology MODIFY.**

### Architecture consequence

The conceptual comparison remains if it answers a distinct scientific question.

Internal terminology must be made publication-facing and consistent with the final VarMax description.

---

# 29. Discussion — complementary geometry interpretation

Original critique:
confidence and feature geometry are two sides of the same novelty-selection problem; discuss how one covers failure regimes of the other.

**Classification: STRENGTHEN.**

This becomes one of the principal Discussion jobs.

---

# 30. Discussion — reproducibility/provenance subsection

Original critique:
remove current paper-facing “Reproducibility and Provenance” subsection; replace with concise public availability statement; internal CSV/JSON/SHA bookkeeping stays in repository.

**Classification: PRESERVE.**

### Architecture consequence

No internal-provenance Discussion subsection.

Use a concise Data/Code Availability / Reproducibility statement where appropriate.

---

# 31. Limitations

Original critique:
use real behavior names; remove shorthand; describe multiple unknown classes plainly.

**Classification: PRESERVE and STRENGTHEN.**

Later VeriFi/TDSC synthesis confirms explicit limitations improve a complex security paper.

### Architecture consequence

A clearly localized Limitations subsection is now **favored**.

It may live under Discussion rather than as a standalone top-level section.

The exact structure is an architecture choice, but limitations should not be scattered beyond easy reviewer recovery.

---

# 32. Conclusion

Original critique:
current conclusion mostly strong; repair labels/contrast prose; do not end on limitation dump; land on scientific significance:
- robust surrogate choice without observing true unknown;
- complementary geometry reduces lucky-surrogate dependence;
- hidden calibration dependency becomes explicit/auditable.

**Classification: PRESERVE.**

### Architecture consequence

Conclusion is a targeted revision surface, not a full rewrite from nothing.

Final sentence should land on demonstrated significance, not future-work inventory.

---

# 33. Venue / page budget

Original critique:
advisor direction around 12 pages; do not optimize for former IoT-J 8-page concern; TDSC/TSP candidate venues.

**Classification: PRESERVE intent; TDSC-specific details supersede TSP alternatives for current target.**

### Architecture consequence

Primary target remains TDSC.
Use approximately 11–13 formatted pages as a loose information budget.
No old 8-page compression logic.

---

# 34. Work order

Original critique work order began:

1. freeze critique/heuristics;
2. recover replication semantics;
3. publication terminology dictionary;
4. reconstruct old/current experiment identity;
5. redesign article/hero/figure-table plan;
6. revise Methodology;
7. rebuild Experimental Design;
8. rebuild Results RQ by RQ;
9. rebuild Discussion/Conclusion;
10. harmonize Intro/Related Work/Abstract;
11. venue fit;
12. build/render/reviewer audit;
13. Overleaf ZIP;
14. advisor feedback;
15. presentation.

**Classification: MODIFY — same dependency logic, updated for completed work.**

Already complete:
- critique frozen;
- terminology principles frozen;
- technical/writing exemplar synthesis complete;
- prior heuristic classification complete;
- architecture policy complete.

Still valid ordering:
1. architecture freeze;
2. evidence/replication checks needed by specific prose;
3. visual selection;
4. rebuild middle sections;
5. Results RQ by RQ;
6. Discussion/Limitations/Conclusion;
7. targeted harmonization of strong Intro/Related Work/Abstract;
8. manuscript-scale visual/render audit;
9. hostile/rushed reviewer audit;
10. final Overleaf/advisor package.

---

# 35. What the Dec. 2 critique changes in the architecture gate

The generic integrated TDSC policy intentionally left several choices open.

The user's manuscript-specific critique now resolves or biases several of them.

## Weighted by the critique

### Highest-priority architecture constraints
1. **Publication vocabulary / reader interface must be rebuilt.**
2. **Confidence-space + feature-space geometry must become the scientific framing.**
3. **Target-blind / no-target-leakage semantics must be impossible to miss.**
4. **Project/internal labels must not dictate public structure or names.**

These may justify restructuring previously strong sections.

### Strong scientific priors
- preserve the four major Results evidence jobs unless a better architecture demonstrably improves them;
- retain target-surrogate dependence as central evidence;
- retain KR/operating-cost interpretation;
- retain residual-risk analysis;
- retain self-contained inherited DQNGuard exposition.

### Preservation preferences, not freezes
- reuse strong Introduction material;
- reuse strong Related Work material;
- reuse correct Methodology formalism;
- reuse a strong Conclusion landing where possible.

Their exact placement, boundaries, and wording remain open.

### Target-surrogate matrix
**Primary main-text visual.**

### Information boundary
**Must have an obvious structural destination.**

### Discussion
**Preserve KR interpretation + leakage/deployment meaning + geometry complementarity + VarMax relationship.**

### Reproducibility
**Concise availability statement, not internal provenance Discussion.**

### Conclusion
**Targeted repair and strong significance landing.**

## Still genuinely open

1. exact Methodology subsection names/order;
2. whether system orientation + selector/information boundary use one figure or two;
3. exact final wording of the four RQs;
4. exact selector-baseline treatment of former Rule A;
5. exact visual inventory after redundancy elimination;
6. exact placement/form of Limitations under Discussion;
7. exact first visual placement;
8. exact page allocation.

---

# 36. Architecture authority hierarchy after this crosswalk

For manuscript-specific composition choices:

1. **frozen scientific evidence / experiment semantics**
2. **current TDSC requirements**
3. **Tier-1 user directives from the Dec. 2 manual critique**
4. **Tier-2 user directives from the Dec. 2 manual critique**
5. **TDSC technical exemplar synthesis**
6. **composition/writing exemplar synthesis**
7. **Tier-3 preservation preferences from the Dec. 2 critique**
8. existing manuscript/assets as reusable material

The exemplar corpus informs the user's critique; it does not erase it.

---

# 37. Crosswalk verdict

The Dec. 2 critique remains highly current.

Very little is obsolete.

Its central judgments survive:

- original draft was scientifically strong;
- Intro/Related Work are valuable;
- Methodology spine is valuable;
- reader-interface contamination was the main defect;
- geometry-adaptive framing is central;
- no-target leakage must be impossible to miss;
- A/B/C naming should not dictate the science;
- self-contained inherited DQNGuard exposition is needed;
- four-RQ Results architecture is strong;
- target-surrogate matrix is central;
- visuals require unique jobs and less redundancy;
- Discussion must interpret KR, leakage/deployment, complementarity, and residual risk;
- conclusion should land on significance;
- internal provenance language belongs outside publication prose.

**The critique should be treated as a primary architecture input, not merely as a historical artifact.**

Next safe action:
present the architecture proposal using this crosswalk, with preserved versus changed components clearly identified before freezing.
