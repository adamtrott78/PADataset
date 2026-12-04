# 11 — Integrated TDSC Composition Heuristics

Status: **INTEGRATED PRE-ARCHITECTURE POLICY — 2026-12-03**

This file integrates:

- `00_TDSC_TARGET_PROFILE.md`;
- `08_TDSC_TECHNICAL_HEURISTICS.md`;
- `09_COMPOSITION_WRITING_HEURISTICS.md`;
- `10_PRIOR_HEURISTICS_CLASSIFICATION.md`;
- active user-reviewed terminology/style constraints.

It is the authority for the next step: article-architecture review/freeze.

It does **not** yet freeze:
- exact section order;
- exact RQ wording/count;
- Related Work placement;
- first/hero visual;
- final figure/table inventory;
- exact page allocation;
- final prose.

No manuscript rewriting is authorized until architecture is reviewed.

---

# 1. Central article claim

The article's central scientific/dependability problem is:

**open-world RF preliminary-action detection is not dependable if unknown-rejection performance depends strongly on an arbitrarily fixed surrogate, and a deployable selector cannot choose a favorable surrogate using the true unknown it is supposed to detect.**

The archival article therefore centers on:

**target-blind surrogate selection under an explicit true-unknown information boundary, using complementary confidence-space and feature-space geometry, evaluated with leakage-safe fitting, known-rejection cost, and residual-risk analysis.**

This framing supersedes:
- “MILCOM plus more experiments”;
- “journal version” as a scientific identity;
- a generic classification-accuracy extension.

---

# 2. Scientific progression

The argument should make the following progression reviewer-legible:

1. **Original feasibility:** DQNGuard established useful open-world behavior under a fixed surrogate.
2. **Dependability failure:** expanded target-surrogate evidence shows that surrogate identity materially changes outcomes.
3. **Deployment constraint:** the true unknown cannot be observed to choose the favorable surrogate.
4. **New problem:** surrogate choice must therefore be target-blind.
5. **New mechanism:** confidence-space and feature-space geometry provide complementary target-blind evidence.
6. **Adaptive decision:** a geometry-adaptive selector chooses which evidence to trust under leakage-safe fitting.
7. **Operating result:** improved unknown detection must be interpreted with Known rejection and OSR macro-F1.
8. **Residual risk:** hard directions, regret, replication variation, and remaining failures stay visible.
9. **Scope boundary:** claims remain bounded to the evaluated corpus/protocol/candidate-surrogate regime.

This progression is scientific, not a frozen section outline.

---

# 3. Introduction policy

The Introduction should function as a narrowing chain.

Required jobs:

1. establish the security/dependability importance of open-world RF preliminary-action detection;
2. define DQNGuard's sensing/triage role without overselling downstream capabilities;
3. state what the original DQNGuard study established;
4. expose fixed-surrogate dependence as the unresolved reliability problem;
5. explain why true-unknown-based surrogate selection is invalid for deployment;
6. define target-blind selection as the new technical problem;
7. preview the complementary-geometry response;
8. state distinct contribution obligations;
9. state reader questions / RQs only after the problem is clear.

Avoid:
- generic AI/6G/cybersecurity hype;
- lengthy inherited architecture detail;
- publication-history adjectives;
- “more experiments” framing.

A concrete deployment scenario is optional. Use one only if it materially simplifies the information-boundary/security consequence.

---

# 4. Reader-independence policy

The article must be self-contained.

Re-explain enough inherited DQNGuard machinery to understand:

- RF window / preprocessing representation;
- classifier/open-set routing context;
- what is known versus unknown;
- what a surrogate is and why one exists;
- where confidence-space evidence originates;
- where feature-space evidence originates;
- how rejection thresholds are calibrated conceptually.

Compress or cite:

- conference-era search history;
- implementation dead ends;
- obsolete figure sequencing;
- code/config bookkeeping;
- inherited detail that does not change interpretation.

Reader independence overrides the desire to minimize overlap with the prior paper.

---

# 5. Information-boundary policy

The information boundary is a first-class scientific object.

The paper must make explicit:

## Selection-time available information

- known-class evidence;
- allowed candidate-surrogate evidence;
- confidence-space quantities;
- feature-space quantities;
- training/calibration information allowed by the final selector protocol.

## Unavailable information

- true-target / true-unknown samples used as the held-out unseen condition;
- target-unknown performance outcomes;
- retrospective ideal-selector labels/outcomes.

## Evaluation protocol

- outer leave-one-target-out or equivalent frozen cross-fitting semantics;
- held-out target exclusion;
- when target outcomes become visible;
- distinction between evaluation-time diagnostics and deployment-time inputs.

The boundary should appear:
- conceptually in Method/Mechanism;
- procedurally in Experimental Design;
- briefly again before selector Results.

Do not bury this in implementation detail or supplement.

---

# 6. Terminology policy

Preferred reader-facing names:

- Scan;
- Burst;
- Sustain;
- Hop;
- Replay;
- target unknown;
- candidate surrogate / surrogate-open behavior, once formally defined;
- confidence-space geometry selector;
- feature-space geometry selector;
- geometry-adaptive selector;
- Unknown F1;
- Known rejection;
- OSR macro-F1;
- six replications.

Diagnostic upper bounds:

- ideal B/C selector;
- ideal all-surrogate selector;

Every diagnostic quantity must be labeled retrospective/non-deployable.

Retired from main prose:

- PA1/PA2/PA3/PA4/PA8 as routine labels;
- p0t0/p1t0/etc.;
- six-rep;
- Rule A/B/C as primary public names;
- DQN-IDS-style;
- meta-oracle;
- full four-surrogate oracle;
- invalid diagonal;
- code variable names;
- CSV/JSON/SHA authority prose;
- journal evidence/journal method/journal problem.

The adapted DQN-IDS comparator should name/cite the actual confidence-based component being adapted.

---

# 7. Contribution-list policy

Contribution bullets should correspond to distinct scientific obligations.

A likely obligation set is:

1. **dependability characterization** — replicated target-surrogate robustness evidence exposing fixed-surrogate dependence;
2. **target-blind selection methodology** — explicit information boundary and complementary confidence/feature geometry;
3. **adaptive selector evaluation** — leakage-safe cross-fitting and operating-point comparison;
4. **failure/operating-cost analysis** — Known rejection, OSR macro-F1, regret/tail/residual structure;
5. **reproducibility/publication package** — public data/code/regeneration surface where appropriate.

Exact number/wording remains unfrozen.

No contribution bullet should be “more experiments” or “more replications” by itself.

---

# 8. Research-question policy

Research questions are strongly supported but exact wording/count remains unfrozen.

Each RQ must:

- correspond to a distinct evidence obligation;
- have an obvious Results destination;
- end in a direct answer;
- expose its remaining boundary.

A strong current candidate spine is:

1. surrogate sensitivity / dependence;
2. method robustness and operating cost;
3. target-blind adaptive selection;
4. residual risk / failure structure.

This is a **candidate**, not yet a freeze.

Do not keep four RQs merely because the old manuscript had four.

---

# 9. Method exposition policy

Before equations or algorithm detail, the reader should be able to answer:

- what is selected;
- what candidate evidence exists;
- what the two geometry experts measure conceptually;
- why they are complementary;
- what the adaptive decision does;
- what information is withheld.

Recommended exposition order:

**problem/input-output view**
→ **conceptual selector overview**
→ **formal confidence-space quantity**
→ **formal feature-space quantity**
→ **adaptive decision rule**
→ **cross-fitting / fitting semantics**
→ **deployment/evaluation distinction**

Pseudocode is optional.
Use it only if it materially improves auditability of order/leakage.

Do not expose code-shaped names.

---

# 10. Experimental-design policy

Experimental Design must make the robustness contract auditable.

Required reader-facing content includes:

- five behaviors/actions;
- 20 ordered target-surrogate directions;
- six replications and what varies across them;
- comparator families;
- selector decision units;
- operating metrics;
- candidate-surrogate availability;
- cross-fitting / leave-one-target-out fitting;
- diagnostic ideal selectors;
- historical versus expanded evidence partitions where comparison is necessary.

The design should explain **why these conditions test surrogate robustness**, not merely list sample counts.

Do not silently change threshold or rejection semantics across experiments.

---

# 11. Results evidence ladder

The Results should follow reviewer questions, not experiment execution order.

Current preferred evidence sequence:

## Stage 1 — demonstrate the failure

Show:
- target-surrogate heterogeneity;
- directional structure;
- replication variation;
- important best/worst cases.

Purpose:
prove fixed-surrogate dependence is real and structured.

## Stage 2 — establish comparative operating behavior

Compare:
- DQNGuard;
- relevant adapted comparator(s);
- VarMax;
- any frozen selector baselines.

Keep:
- Unknown F1;
- Known rejection;
- OSR macro-F1
together where relevant.

Purpose:
place the dependability problem in method context.

## Stage 3 — establish target-blind selection

Show:
- confidence-space selector;
- feature-space selector;
- geometry-adaptive selector;
- leakage-safe cross-fitted evaluation.

Purpose:
answer whether target-blind evidence can reduce dependence.

## Stage 4 — explain mechanism / expert complementarity

Use a visual only if it reveals:
- when one expert is stronger;
- when the other is stronger;
- how the adaptive decision switches;
- where switching fails.

Purpose:
make the selector more than a black-box performance number.

## Stage 5 — expose residual risk

Show:
- difficult targets/directions;
- regret/rank/tail evidence;
- residual misses;
- replication sensitivity;
- diagnostic ideal-selector gap.

Purpose:
bound the claim and identify the remaining research problem.

## Stage 6 — translate operating meaning

Interpret:
- Known rejection;
- residual surrogate dependence;
- deployment assumptions;
- what the selector does and does not solve.

This is an evidence sequence; exact subsection boundaries remain unfrozen.

---

# 12. Metric contract

Primary public metrics:

- **Unknown F1** — unknown-detection benefit;
- **Known rejection** — burden/cost imposed on legitimate known behavior;
- **OSR macro-F1** — joint summary where useful.

Rules:

- Unknown F1 does not stand alone when over-rejection could explain improvement.
- Known rejection is not treated as an implementation nuisance.
- OSR macro-F1 does not replace the two component views.
- exact metric definitions remain stable across prose/tables/figures.
- do not alternate with ambiguous terms such as “unknown accuracy.”

Operational interpretation must remain evidence-bound.
Do not invent mission/traffic counts.

---

# 13. Failure-analysis policy

Failure analysis is part of the contribution.

Required behaviors:

- show difficult target-surrogate directions;
- show replication variation where material;
- expose selector mistakes/regret;
- explain residual failures using supported evidence;
- distinguish what the adaptive selector improves from what remains unsolved;
- keep diagnostic ideal-selector gap visible if it answers a unique question.

Do not hide a hard Hop/other target condition simply because the aggregate is strong.

Do not call the problem “solved.”

---

# 14. Visual-system policy

Every visual/table must have one unique reviewer-facing job.

## Figures are preferred for

- target-surrogate structure;
- geometry;
- switching/regime behavior;
- mechanism/information flow;
- residual concentration/tail structure;
- trends.

## Tables are preferred for

- exact metric comparisons;
- exact operating points;
- multi-axis capability comparison;
- compact ablations/settings.

## Admission test

For every candidate:

1. What question does it answer?
2. What claim becomes easier to understand/believe?
3. Why is prose insufficient?
4. Does another object already answer the same question?
5. Is the object main-text essential or supplemental?

No current F-number/T-number is authoritative.

---

# 15. First/hero visual policy

A page-1 hero is **not required**.

The first high-value visual should answer the most important unresolved reader question that prose cannot answer efficiently.

Candidates include:

- problem/dependence visual;
- integrated mechanism/information-boundary visual;
- later framework visual after the failure is earned.

One comprehensive mechanism figure is favored only if it remains legible and does not overload:
- inherited DQNGuard;
- candidate-surrogate evidence;
- confidence geometry;
- feature geometry;
- adaptive decision;
- true-unknown quarantine.

Placement/count remain an architecture decision.

---

# 16. Complex visual caption policy

For heatmaps/matrices/regime plots:

caption should state:

- evidence population;
- metric;
- aggregation unit;
- operating condition;
- row/column/panel meaning;
- empty diagonal semantics;
- threshold/region meaning;
- retrospective/non-deployable status if applicable;
- one-sentence primary takeaway where helpful.

A reviewer should not need to reverse-engineer Methods to decode the plot.

---


# 16A. Semantic ownership across prose, figures, and captions

Important lifecycle, scope, and information-boundary semantics belong first in prose.

Use this order:

1. **Prose defines the semantics positively**
   - what happens;
   - when;
   - with what information;
   - under what scope.

2. **Figure visualizes those semantics**
   - stages, boundaries, timing, or information flow should be legible from the visual structure.

3. **Caption identifies and reinforces**
   - describe what the figure encodes;
   - add interpretive help where useful;
   - do not make the caption the first place a reviewer learns a central timing/scope rule.

4. **Corrective negation is last resort**
   - use only when a real plausible misreading remains.

This is the visual/writing counterpart of the anti-strawman policy:
**define the true system first; do not build exposition around denying an invented alternative.**

For DQNGuard Fig. 1:
- prose defines pre-deployment surrogate configuration and live RF inference before the figure;
- the figure visibly separates those phases;
- the caption describes the workflow and CWoS context;
- no caption-first disclaimer is required.

# 17. Discussion policy

Discussion must reorganize evidence around meaning.

Core jobs:

1. explain why surrogate dependence is a dependability/security issue;
2. explain confidence/feature complementarity without overclaiming causality;
3. interpret Known rejection as an operating cost;
4. interpret residual selector failures/regret;
5. distinguish diagnostic ideal selectors from deployable policies;
6. explain deployment assumptions/candidate-surrogate availability;
7. bound generalization to the evaluated corpus;
8. identify what remains Future Work.

Preferred paragraph rhythm:

**finding**
→ **security/dependability meaning**
→ **operational trade-off**
→ **residual risk**
→ **scope condition**

Avoid:
- figure-by-figure recap;
- generic future-work lists;
- unsupported universal deployment recommendations.

---

# 18. Limitations policy

Limitations strengthen the article when specific.

Likely boundary categories:

- five-action taxonomy;
- current dataset/capture lineage;
- candidate-surrogate availability assumptions;
- residual target-specific failures;
- diagnostic ideal selectors are non-deployable;
- generated/synthetic surrogate unknowns not evaluated;
- simultaneous multiple unknown classes not evaluated;
- broader protocols/datasets/capture conditions not evaluated;
- hardware/deployment conditions not tested unless already supported.

Exact list remains evidence-bound.

Whether this is a standalone section/subsection remains an architecture choice.
The boundary itself is mandatory.

---

# 19. Reproducibility policy

Main paper should state:

- public PADataset/repository availability;
- dataset release/data card where applicable;
- figure/table regeneration path at a useful level;
- replication semantics;
- what supporting diagnostics are supplemental.

Do not expose:
- internal provenance implementation;
- CSV/JSON orchestration vocabulary;
- commit SHAs;
- run IDs.

Reproducibility strengthens, but never replaces, scientific explanation.

---

# 20. Related Work policy

Placement is not frozen.

Regardless of placement, Related Work must:

- distinguish open-set RF/security lineage;
- distinguish relevant DQN/open-set comparator lineage;
- explain how prior DQNGuard relates to this article;
- avoid becoming a literature catalog;
- avoid interrupting the strongest problem→mechanism chain without benefit.

Early versus late placement will be decided during architecture review.

---

# 21. Page-budget policy

Primary target:
TDSC.

Working expectation:
approximately **11–13 formatted pages** before final optimization, with current TDSC regular-paper baseline around 12 formatted pages.

Rules:

- do not compress early;
- do not restore IoT-J 8-page pressure;
- compactness comes from nonredundant information architecture;
- inherited repetition is cut before reviewer-critical explanation;
- page allocation is not frozen by section;
- final live author instructions must be reverified before submission.

---

# 22. Prose policy

Active style constraints:

- direct scientific verbs;
- one dominant paragraph job;
- topic sentences that state the paragraph's job;
- stable labels;
- no code-shaped prose;
- no project-history jargon;
- no repetitive “not X but Y” templates;
- use contrast only to reject a real, plausible competing interpretation;
- never invent a strawman X or deny a statement that is factually true merely to dramatize Y;
- no generic “journal novelty / journal evidence” wording;
- no “six-rep” shorthand;
- no DQN-IDS-style label;
- no “invalid” diagonal;
- avoid promotional adjectives when evidence can state the claim;
- explain specialized terms before using them as shorthand.

Reader test:

> Can a rushed but fair reviewer state the claim, know why it matters, and find its evidence without reconstructing project history?

---

# 23. Conclusion policy

Conclusion should:

- restate the exact dependability problem;
- restate the target-blind response;
- restate operating-cost interpretation;
- acknowledge residual dependence/boundary succinctly;
- end on supported significance for dependable open-world RF/security sensing.

Do not:
- introduce new metrics/results;
- end on a future-work laundry list;
- overclaim beyond evaluated protocols/actions.

---

# 24. Reviewer-proof audit

Before a component is considered stable, check both reviewer models.

## Hostile reviewer

Can they reasonably claim that:
- true unknown was leaked?
- comparator naming is unfair?
- historical/current evidence is conflated?
- diagnostic ideal selector is presented as deployable?
- Unknown F1 gain is caused by indiscriminate known rejection?
- generalization is overstated?
- selector equations/captions disagree?

If yes, repair before submission.

## Rushed fair reviewer

Can they quickly recover:
- the problem;
- the new technical object;
- information available/unavailable;
- metric meaning;
- why each major figure exists;
- the direct RQ answer;
- remaining failure?

If not, reduce reviewer effort.

---

# 25. Legacy manuscript status

The existing manuscript remains:

- preserved;
- scientifically useful;
- a source of reusable evidence/prose/assets;
- **not** composition authority.

No existing:
- section order;
- RQ wording;
- visual numbering;
- hero;
- table;
- float width
survives automatically.

Each component must be re-admitted under this policy.

---

# 26. Architecture decisions intentionally left for user review

The next step must resolve these major composition choices:

1. exact section order;
2. exact RQ count and wording;
3. early versus late Related Work;
4. whether the information boundary receives a dedicated subsection/title;
5. whether the first major visual proves surrogate dependence or explains the mechanism;
6. whether mechanism + information boundary fit in one comprehensive figure or require two;
7. final Results subsection grouping;
8. standalone Limitations versus Discussion-integrated limitations;
9. final main-text figure/table inventory.

These decisions are now sufficiently constrained to freeze without returning to exemplar collection.

---

# 27. Stop decision

The methodology synthesis phase is complete.

Completed authority layers:

- target profile;
- six technical exemplar cards;
- technical synthesis;
- five composition/writing exemplar cards;
- writing synthesis;
- prior-heuristic classification;
- integrated TDSC composition policy.

No additional exemplar or experiment is currently required.

**Next safe action:**
review/freeze the article architecture under this policy, then rebuild the paper component-by-component with user review.

Do not rewrite the manuscript before the architecture decision.
