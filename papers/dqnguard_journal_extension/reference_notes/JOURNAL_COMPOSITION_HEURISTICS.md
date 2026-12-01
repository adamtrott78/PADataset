# DQNGuard Journal Composition Heuristics

## Purpose and authority

This document is the Phase-10 synthesis of the six fully verified priority journal exemplars plus the recovered MILCOM composition rules and reviewer-clarity doctrine.

It is not a generic IEEE writing guide. It is a DQNGuard-specific rule set for constructing the MTH602 final report / journal manuscript from the frozen scientific evidence.

Source exemplar cards:

1. Watching Watts — robustness-study / failure-regime / Discussion model.
2. Xie et al. few-shot open-set RFFI — RF/open-set venue style / formal exposition / experiment-density model.
3. Yu et al. DQN open-set IIoT — known-vs-unknown tradeoff / train-test information-flow model.
4. Unauthorized Broadcasting — RF hard-condition / multi-stage Results-sequencing model.
5. GRETEL — fixed-operating-point robustness / calibration / error-analysis / consistency model.
6. HADES-IoT Extended — explicit conference-to-journal extension / deployment / Discussion-boundary model.

The recovered MILCOM heuristics remain active where they do not conflict with the journal synthesis. The reviewer clarity doctrine remains mandatory for late-stage revision.

## Phase-9 completion verdict

All six individual exemplar cards satisfy the required analysis dimensions:

- reason for inclusion;
- manuscript role;
- section/page pacing;
- page-1 framing;
- conference/prior-result transition;
- method inputs/outputs/assumptions;
- equation/algorithm staging;
- figure/table inventory and rhetorical roles;
- Results progression;
- negative/failure-regime treatment;
- Discussion function;
- limitations;
- reproducibility;
- writing style;
- do-emulate / do-not-transfer rules;
- transferable heuristics.

No named communication gap remains that justifies adding a seventh exemplar before drafting.

**Stop rule:** do not add another paper merely to enlarge the library. Add another exemplar only if manuscript construction later exposes a concrete communication problem not covered by the current set.

---

# 1. Cross-paper consensus

The six exemplars repeatedly support the following rules.

## 1.1 The journal story is the unresolved question, not the extra page allowance

The strongest conference-to-journal models do not say “the conference paper, but longer.”

They say:

1. what prior work established;
2. what uncertainty remained;
3. what new evidence resolves or characterizes that uncertainty;
4. what limitations remain after the archival extension.

For DQNGuard:

- MILCOM established strong fixed-surrogate feasibility.
- The journal asks whether that result is robust to surrogate identity, target identity, and replication.
- The 20-direction × six-rep study shows structured transfer risk.
- Rules A/B/C expose complementary target-blind evidence.
- The cross-fitted B/C gate recovers most of the diagnostic oracle gap while keeping known rejection low.
- Residual target-specific failures remain and must be named.

## 1.2 Robustness is a sequence of reviewer questions

Do not compress robustness into one mean.

A strong archival Results section asks, in order:

- What is the phenomenon?
- How large is the variation?
- Does the effect persist across conditions/replications?
- What mechanism or selector behavior explains it?
- What intervention/policy improves it?
- What operating cost is paid?
- Which tail failures remain?

For DQNGuard the empirical arc is:

**surrogate heterogeneity -> method-level robustness -> selector complementarity -> cross-fitted gate -> tail suppression -> diagnostic oracle gap -> residual failure.**

## 1.3 Operating cost stays beside the benefit

The DQN open-set and RF anomaly exemplars repeatedly show that unknown-detection benefit is incomplete without its known-data or false-alarm cost.

For DQNGuard:

- U-F1 never stands alone when the comparison could be explained by over-rejection.
- KR must remain visible in method/selector comparisons.
- OSR macro-F1 is the joint system-level summary.
- The known-rejection operating semantics must not change silently across figures/tables.

## 1.4 Inherited machinery should shrink as journal novelty moves elsewhere

Long mathematical/network derivations are appropriate when the architecture itself is new.

For this journal, the multi-domain encoder and original DQNGuard machinery are inherited from MILCOM.

Therefore new page budget should go primarily to:

- robustness design;
- target/surrogate information boundaries;
- Rules A/B/C;
- B/C gate;
- cross-fitting / leakage firewall;
- failure-regime evidence;
- Discussion.

## 1.5 Negative results are part of the archival contribution

Repeated exemplar lesson:

- performance degradation should be stated;
- components/selectors need not dominate in every regime;
- residual failures should be localized;
- “degrades more slowly” can be more credible than “is robust.”

For DQNGuard:

- Rule C’s catastrophic tail is a result, not an embarrassment.
- The gate’s 7/7 demotion of the severe Rule-C losses is a central robustness result.
- The residual Hop/PA4 p1t0 miss must remain visible.
- The five-PA / one-dataset scope must remain explicit.

## 1.6 Discussion is not optional

Four exemplar analyses independently identify missing or valuable Discussion content.

For DQNGuard, Discussion must do work that Results cannot:

- interpret surrogate dependence;
- explain why seed expansion indicates structure rather than only randomness;
- explain B/C complementarity;
- explain diagnostic vs deployable quantities;
- state residual failures;
- state taxonomy/dataset/surrogate-availability limits;
- separate evaluated evidence from Future Work.

---

# 2. Overall article architecture

## 2.1 Recommended section order

1. Abstract
2. Introduction
3. Related Work
4. Methodology
5. Experimental Design
6. Results
7. Discussion and Limitations
8. Conclusion
9. References

Do not move Related Work late merely because one exemplar does. The current DQNGuard story benefits from establishing the OSR / RF / selector lineage before the new target-blind selection method.

## 2.2 Working 10–12-page information budget

This is a working composition budget, not an official IoT-J page limit.

Target including references: approximately 10–12 IEEE-style pages.

Recommended body allocation:

- Abstract + Introduction: **1.3–1.6 pages**
- Related Work: **0.7–1.0 page**
- Methodology: **1.5–1.8 pages**
- Experimental Design: **1.2–1.5 pages**
- Results: **3.4–4.1 pages**
- Discussion / Limitations: **0.9–1.2 pages**
- Conclusion: **0.25–0.4 page**
- References: **~1.0–1.4 pages**, adjust after bibliography stabilizes

Priority when over budget:

1. cut repeated inherited MILCOM machinery;
2. cut redundant prose around visuals;
3. demote secondary diagnostics to appendix/supplement;
4. preserve definitions, operating conditions, leakage boundaries, failure cases, and Discussion.

## 2.3 Early versus late information

### Must appear early

- operational RF/open-world failure;
- what MILCOM established;
- what MILCOM did not establish;
- exact archival robustness question;
- journal-extension contribution list;
- plain-language meaning of surrogate selection;
- no-target-leakage premise.

### Can appear later

- detailed selector score definitions;
- cross-fit threshold mechanics;
- oracle-gap accounting;
- seed-responsiveness diagnostics;
- residual target-specific failure detail;
- broader Future Work.

## 2.4 Explicit research questions

Use four compact RQs because the evidence package naturally divides into four reviewer questions and the Watching-Watts exemplar shows that RQs can control a long robustness narrative.

Recommended frozen RQs:

**RQ1. Surrogate sensitivity:** How strongly does surrogate identity affect DQNGuard across target PAs and replications?

**RQ2. Method robustness:** How do DQNGuard, RF-adapted DQN-IDS-style, and VarMax behave across the complete transfer matrix when unknown detection is interpreted together with known rejection?

**RQ3. Target-blind selection:** Can target-blind surrogate evidence improve DQNGuard selection without observing the held-out unknown target?

**RQ4. Residual risk:** Which failure regimes remain after the cross-fitted B/C gate, and what do they imply about deployment and generalization?

The RQs should appear near the end of the Introduction and should directly map to Results subsections. Do not add more RQs.

## 2.5 Conference-extension disclosure

Use an explicit HADES-style boundary.

Required structure in the Introduction:

- cite the MILCOM DQNGuard paper;
- state what the conference paper established;
- state what it did not evaluate;
- introduce the journal extension as a different robustness/selection question;
- list the new evidence/contributions.

The reviewer should never need to infer which parts are inherited.

---

# 3. Section-specific heuristics

## 3.1 Abstract

Required arc:

1. operational context / fixed-surrogate DQNGuard premise;
2. unresolved surrogate-transfer risk;
3. 20 ordered directions × six replications = 120 directional cases;
4. target-blind selector/gate contribution;
5. headline gate result with KR visible;
6. tail-suppression / residual-scope statement.

Preferred numerical center:

- gate U-F1: 0.9104;
- KR: 0.0562;
- OSR macro-F1: 0.9039;
- closes 87.1% of the full-oracle gap from random surrogate selection.

Do not put the diagnostic full-oracle result in the abstract without explicitly labeling it non-deployable.

No new claim may appear only in the abstract.

## 3.2 Introduction

Page-1 job:

- start from the operational RF/open-world failure, not generic ML progress;
- define DQNGuard’s sensing/triage role;
- summarize the prior fixed-surrogate success briefly;
- state surrogate identity as the unresolved risk;
- make the journal delta explicit;
- end with contributions + four RQs.

Contribution wording should be evidence-bound and auditable.

Avoid:

- broad 6G/AI/security hype;
- lengthy architecture explanation;
- treating the historical MILCOM and 120-direction evidence partitions as directly identical.

## 3.3 Related Work

Target length: under one page unless the bibliography forces modest expansion.

Organize by the distinctions needed to understand the contribution:

1. RF open-set / unknown rejection;
2. VarMax / confidence-calibration lineage;
3. DQN-style open-set decision approaches;
4. robustness / model-selection / target-blind selection under shift.

End with a short synthesis paragraph stating the remaining gap.

Do not build a full-page comparison table unless it removes more ambiguity than it costs.

## 3.4 Methodology

Reader order:

1. task and information available at selection time;
2. inherited DQNGuard evidence outputs, compressed;
3. four candidate surrogates per target;
4. Rule A / Rule B / Rule C in plain language;
5. why B and C are complementary;
6. B-margin;
7. B/C gate;
8. outer leave-one-target-out threshold fitting;
9. deployment-form refit versus evaluation-time cross-fit;
10. diagnostic oracles clearly separated.

Formalism rule:

- prose first;
- then equations for selector scores / B-margin / gate;
- then compact pseudo-algorithm only if it makes the leakage boundary easier to audit.

Do not re-derive the inherited network unless needed to understand the selector evidence.

## 3.5 Experimental Design

Put the full robustness design in one auditable story:

- five PA identities;
- 20 ordered target-surrogate directions;
- six replications per direction;
- 120 directional cases;
- three decision-head families;
- 30 target×rep selector decision groups;
- random expectation;
- Rules A/B/C;
- outer leave-one-target-out gate fitting;
- diagnostic meta-oracles;
- U-F1 / KR / OSR macro-F1;
- confidence intervals / dispersion;
- exact evidence partition from MILCOM.

Explain why this design tests robustness rather than merely increasing sample count.

State the no-target-leakage rule again here.

## 3.6 Results

Use question-oriented subsection titles mapped to RQ1–RQ4.

Recommended progression:

### RQ1 — Surrogate-transfer heterogeneity

- F1 first.
- Explain row-level best/worst differences.
- Use representative extreme cells to show structured dependence.
- Do not jump immediately to the gate.

### RQ2 — Method-level robustness and operating cost

- F2 / F3 / T1.
- Compare DQNGuard, DQN-IDS-style, VarMax.
- Keep KR visible beside U-F1.
- State that all-direction means are not a direct repeat of the historical MILCOM partition.

### RQ3 — Target-blind selectors and the B/C gate

- F4 / T2 establish selector progression.
- F5 explains why B-margin can choose between B and C.
- State outer cross-fitting before gate performance.
- Label meta-oracles diagnostic/non-deployable every time they appear.

### RQ4 — Tail suppression, regret, and residual failure

- F6 exposes target-specific B/C/gate behavior.
- F7 summarizes regret/rank.
- F8 is secondary unless page space permits.
- State the 7/7 severe Rule-C demotions.
- State the Burst/PA2 6/6 routing behavior.
- State the residual Hop/PA4 p1t0 miss.
- End with oracle-gap interpretation and what remains unsolved.

Results prose should follow:

**question -> evidence -> interpretation -> boundary.**

Do not use a flat “Fig. 1 shows… Fig. 2 shows…” catalog.

## 3.7 Discussion and Limitations

Discussion questions:

1. Why is surrogate identity a structural risk rather than harmless seed noise?
2. Why are Rules B and C complementary rather than globally ordered?
3. Why is the B-margin gate leakage-safe under the evaluation protocol?
4. Why can common-threshold VarMax intuition not be transferred mechanically to surrogate-specific DQNGuard scorers?
5. What does the low KR imply about the source of the U-F1 gains?
6. What deployment assumptions are required for a candidate-surrogate pool?
7. What does the residual Hop/PA4 failure show?
8. What conclusions are limited by the five-PA / one-dataset/capture evidence?
9. Which quantities are diagnostic only?
10. Which next steps belong in Future Work rather than the present claim?

Mandatory limitations:

- five-PA taxonomy;
- one dataset / capture lineage;
- surrogate-availability assumption;
- residual Hop/PA4 gate miss;
- diagnostic oracle non-deployability;
- generated/synthetic surrogate unknowns not evaluated;
- multiple simultaneous unknown classes not evaluated;
- broader protocols/datasets not evaluated.

Limitations must use specific nouns, not boilerplate.

## 3.8 Conclusion / Future Work

Conclusion:

- restate the exact problem;
- restate the evidence-supported solution;
- restate the operating-cost condition;
- restate the residual boundary.

No new numbers or claims.

Future Work may include:

- generated/synthetic surrogate unknowns;
- learned pseudo-unknown generation;
- multiple simultaneous unknown classes;
- broader datasets/capture conditions/protocols;
- learned expert gates after more independent targets/groups exist.

---

# 4. Visual and table heuristics

## 4.1 Visual count is not a target

The exemplars range from compact to highly visual. The repeated lesson is that every visual needs a unique argumentative job.

For DQNGuard:

- figures should carry heterogeneity, regimes, mechanism, and tail structure;
- tables should carry compact operating-point comparisons and exact summary values.

## 4.2 Main-text priority

Highest-priority main-text visuals:

- F1 — primary surrogate-transfer phenomenon;
- F2 — directional method comparison;
- F3 — aggregate U-F1/KR/OSR tradeoff;
- F4 — selector progression;
- F5 — gate mechanism / B-margin;
- F6 — target-specific tail suppression;
- F7 — regret/rank summary.

Secondary / page-pressure candidates:

- F8 — seed responsiveness / surrogate-choice grid;
- T3 — per-target gate summary if F6 already carries the point;
- T4 — MILCOM-versus-journal evidence partition if prose can state it unambiguously.

Main-text tables:

- T1 — all-120 method summary;
- T2 — selector/gate/oracle summary.

## 4.3 Single-column versus double-column roles

Prefer double-column width for:

- F1 5×5 heatmap;
- F2 three-panel heatmaps;
- F5 gate scatter when labels/threshold explanation need room;
- F6 target-specific selector/gate comparison;
- F8 if retained.

Prefer single-column when legible for:

- F3 compact method comparison;
- F4 selector progression;
- F7 regret/rank if designed as a compact combined figure;
- T1 / T2.

Do not force a complex matrix into one column to save lines.

## 4.4 Figure introduction order

Before every important visual, answer in prose:

1. what question the visual answers;
2. what operating condition applies;
3. what the reader should compare.

After the visual:

1. state the dominant pattern;
2. explain the mechanism only to the extent supported;
3. state the exception/residual failure;
4. connect to the next question.

## 4.5 Captions

Captions should state:

- population / evidence partition;
- metric;
- aggregation level;
- operating condition;
- whether a threshold/oracle is diagnostic;
- what visual encoding matters.

A caption should not make the reader reconstruct the experiment from Methods.

---

# 5. Writing-style heuristics

## 5.1 Paragraph purpose

Most technical paragraphs should have one dominant job:

- define;
- motivate;
- specify protocol;
- report evidence;
- interpret;
- bound a claim;
- transition.

If a paragraph does three or more of these, split it unless the page cost is clearly worse.

## 5.2 Orientation sentences

Use a one-sentence orientation at the start of:

- Methodology;
- Experimental Design;
- each major Results RQ;
- Discussion.

This has repeatedly high clarity improvement per added line.

## 5.3 Equation setup

Before an equation:

- define the operational question;
- define inputs;
- define the output;
- state why the expression is needed.

After an equation:

- state how it is used;
- state what information is unavailable;
- connect to the decision flow.

Never let prose, equations, pseudo-code, captions, and implementation names define different rules.

## 5.4 Claim -> evidence -> interpretation -> boundary

This is the default Results rhythm.

Example abstract pattern:

- claim: surrogate choice creates large transfer variability;
- evidence: F1 / six-rep matrix;
- interpretation: transfer risk is structured by target-surrogate pairing;
- boundary: the gate reduces but does not eliminate dependence.

## 5.5 Repetition

Helpful repetition:

- known-rejection operating meaning;
- cross-fitted/no-target-leakage boundary;
- diagnostic oracle label;
- historical-vs-new evidence partition when directly relevant.

Wasteful repetition:

- re-explaining inherited DQN architecture;
- repeating the contribution list verbatim;
- restating every number in prose when a table is adjacent.

## 5.6 Terminology discipline

Freeze and use consistently:

- target PA;
- surrogate PA / surrogate-open class;
- known set;
- DQNGuard;
- RF-adapted DQN-IDS-style;
- VarMax;
- Rule A / Rule B / Rule C;
- B-margin;
- frozen B/C gate;
- outer leave-one-target-out cross-fitting;
- random surrogate expectation;
- B/C meta-oracle;
- full four-surrogate oracle;
- U-F1;
- KR;
- OSR macro-F1.

Do not alternate between “unknown accuracy,” “unknown F1,” and “U-F1” as though interchangeable.

---

# 6. Reviewer-proof rules

## 6.1 Hostile-reviewer ambiguity traps

Prevent these explicitly:

- historical MILCOM result presented as directly comparable to the new 120-direction mean;
- adapted DQN-IDS-style comparator described as an exact reproduction;
- diagnostic oracle described like a deployable policy;
- full-data refit threshold confused with cross-fitted evaluation thresholds;
- U-F1 improvement presented without KR;
- target-blind selection described without saying what target information is unavailable;
- selector/gate equation differing from algorithm/caption/implementation naming;
- claim that the gate “solves” surrogate dependence;
- generated surrogate work described as evaluated;
- broad protocol/dataset generalization inferred from one evidence lineage.

## 6.2 Low-effort-reviewer cognitive-load traps

The reader must not need to infer:

- why a surrogate exists;
- what the four candidate surrogates are;
- what Rule B measures;
- what Rule C measures;
- what B-margin means;
- why B-margin chooses between experts;
- what cross-fitting holds out;
- why random surrogate expectation is meaningful;
- why KR matters;
- why the oracle is diagnostic;
- why Burst/PA2 matters;
- what the residual Hop/PA4 failure is.

## 6.3 No-leakage explanation requirements

State the leakage firewall in three places:

1. Methodology — information available at selection time.
2. Experimental Design — outer leave-one-target-out fitting protocol.
3. Results — reminder before reporting gate performance.

Minimum plain-language statement:

> For each held-out target PA, all six target groups are excluded while the scalar gate threshold is fit on the remaining targets; the held-out target’s unknown-performance outcomes are not used to select its surrogate or tune its gate threshold.

Use exact final wording only after checking the implementation/evidence files during drafting.

## 6.4 Deployable versus diagnostic labels

Deployable/evaluation-relevant:

- Rule A/B/C selectors;
- cross-fitted B/C gate;
- deployment-form full-data refit rule after evaluation, described separately.

Diagnostic only:

- retrospective B/C meta-oracle;
- full four-surrogate oracle.

Every oracle figure/table/caption must say “diagnostic” or “non-deployable.”

## 6.5 Operating-point explanation

The paper must make clear that:

- unknown rejection is not free;
- known rejection is the corresponding operating cost;
- KR remains near ~0.056 for the frozen gate;
- improved U-F1 is therefore not explained by indiscriminate known rejection.

Do not silently change threshold semantics between figures.

---

# 7. Cross-exemplar repeated versus paper-specific lessons

## Repeated consensus — treat as manuscript rules

- operational failure before ML abstraction;
- explicit experiment condition before results;
- top-down method flow before equations;
- robustness as heterogeneity/regime analysis;
- benefit paired with operating cost;
- negative results exposed locally;
- visuals with one argumentative job;
- inherited machinery compressed;
- real Discussion with concrete limitations;
- no unsupported generalization;
- orientation sentences to reduce reviewer effort.

## Strong paper-specific tactics — use selectively

### Watching Watts
- four RQs as long-form control;
- aggregate -> condition -> regime -> mechanism -> residual failure.

### Few-Shot RFFI
- taxonomy figure only if problem formulations remain confusing;
- dense equations/visuals are acceptable only when each carries novelty.

### DQN Open-Set IIoT
- known-vs-unknown subproblem decomposition;
- train-time versus deployment-time information boundary;
- pseudo-algorithm when decision order/leakage is complex.

### Unauthorized Broadcasting
- hard operating condition first;
- orthogonal shift/robustness evidence after main benchmark;
- phenomenon -> mechanism -> policy -> cost sequencing.

### GRETEL
- fixed operating condition repeated near each relevant result;
- calibration/algorithm/threshold definitions must be internally identical;
- regime-specific ablation rather than universal component claims.

### HADES-IoT
- explicit preliminary-paper versus journal-extension list;
- each extension maps to later evidence;
- Discussion names exactly what the system does not cover.

---

# 8. DQNGuard manuscript non-negotiables

Before any section is considered stable:

- every numerical claim traces to PAPER_EVIDENCE_MAP / DATA_REGISTRY;
- historical and expanded evidence partitions remain distinct;
- U-F1 gains are paired with KR where relevant;
- diagnostic oracles are labeled every time;
- no-target-leakage semantics are explicit;
- residual PA4/Hop failure is not hidden;
- generated-surrogate / multi-unknown work remains Future Work;
- terminology is consistent across prose, figures, tables, equations, and pseudo-code;
- Discussion contains concrete scope limits;
- Conclusion introduces no new claim.

---

# 9. Composition rule of thumb

When deciding whether to add a line, equation, paragraph, figure, or table, ask:

> Does this reduce reviewer effort, clarify the scientific boundary, or carry unique evidence?

If not, cut it.

When deciding what to cut first, cut inherited repetition before cutting explanation of the journal novelty.
