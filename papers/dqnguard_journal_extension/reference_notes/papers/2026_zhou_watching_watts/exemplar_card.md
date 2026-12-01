# Exemplar Card — Catching Hackers by Watching Watts

## Identity

**Title:** Catching Hackers by Watching Watts: A Measurement Study of Power-Only Attack Detection on Consumer IoT Devices  
**Authors:** Yuanyuan Zhou, Hashim Zia, Jiahui Qin, Sandra Siby, and Anna Maria Mandalari  
**Venue:** IEEE Internet of Things Journal  
**Year:** 2026  
**DOI:** 10.1109/JIOT.2026.3702795  
**Analyzed version:** UCL Discovery author accepted manuscript  
**Rendered length:** 14 pages  
**PDF SHA-256:** `89607d8e5d38b69e43cabaecf4f4154bede205f982a37bf45c20db756402fc8a`  
**Mathpix MD SHA-256:** `c4de6a25eb0f8e4e681b9729ccc563666a12b7680641cb2a3cecd85049f53528`

Three-view verification details live in `manifest_verified.json`.

## Decision

**CORE_MODEL**

Primary roles:

- JOURNAL_VENUE_STYLE_MODEL
- PRIOR-FEASIBILITY-TO-ARCHIVAL-EXTENSION_MODEL
- ROBUSTNESS_STUDY_MODEL
- FAILURE_REGIME_MODEL
- MULTI_FIGURE_RESULTS_NARRATIVE_MODEL
- DISCUSSION_LIMITATIONS_MODEL
- REPRODUCIBILITY_MODEL
- PAGE_BUDGET_MODEL

## Why this paper is in the library

This is the strongest current structural analogue for the DQNGuard journal extension.

Its central archival move is:

**prior feasibility exists, but stability/reliability under realistic variation remains uncertain; therefore characterize when the method remains reliable, when it degrades, and what structural factors explain the regimes.**

That maps directly to DQNGuard:

- MILCOM established strong fixed-surrogate feasibility;
- the journal asks whether that behavior is robust across target/surrogate identity and replications;
- the expanded study exposes structured transfer heterogeneity rather than hiding it behind a mean;
- Rules B/C expose complementary target-blind evidence;
- the B/C gate mitigates catastrophic selection failures;
- residual misses remain explicit evidence boundaries.

This is a composition analogy only, not a scientific equivalence.

## Verified page / section architecture

Approximate accepted-manuscript flow:

- **p. 1:** Abstract + Introduction.
- **p. 2:** contribution list completes; Threat Model + Research Questions.
- **p. 3–4:** Testbed and measurement/evaluation setting.
- **p. 4–5:** System Design and ML pipeline.
- **p. 5–7:** Behavioral and Traffic Characterization.
- **p. 7–11:** Evaluation / results.
- **p. 11–12:** Related Work.
- **p. 12–13:** Discussion.
- **p. 13:** Conclusion begins.
- **p. 13–14:** References.

The paper spends much more space on characterization/evaluation than on generic background.

## Page-1 heuristic

The first page follows this sequence:

1. establish an operational observability problem;
2. introduce the measurable signal;
3. acknowledge existing feasibility evidence;
4. identify the missing robustness/reliability question;
5. enumerate realistic sources of variation;
6. explain why those sources can mask or alter the signal;
7. define the systematic study;
8. state concrete contributions.

### DQNGuard transfer

Do not re-sell DQNGuard from zero.

The journal Introduction should move quickly from:

**fixed-surrogate feasibility was established**

to:

**surrogate-transfer robustness and selection reliability remain unresolved.**

That makes the new archival question visible before a reviewer can mistake the paper for a conference reprint with more runs.

## Research questions as long-form control

The paper defines three research questions before detailed evaluation, then explicitly organizes Evaluation around them.

This is effective because each RQ has a distinct job:

- prove baseline feasibility;
- expose a realistic robustness stressor;
- explain the structural mechanism of failure.

### Candidate DQNGuard RQ structure

Not yet frozen; evaluate against the other exemplars:

- **RQ1:** How sensitive is DQNGuard to surrogate identity across targets and replications?
- **RQ2:** How do DQNGuard, DQN-IDS-style, and VarMax differ across the complete transfer matrix under the known-rejection operating constraint?
- **RQ3:** Can target-blind surrogate evidence improve DQNGuard selection without observing the held-out unknown?
- **RQ4:** What failure regimes remain after the B/C gate?

## Method / experiment exposition

### What works

The paper separates:

- physical/testbed conditions;
- scenario design;
- measurement/synchronization;
- classifier pipeline;
- dataset/windowing statistics.

The system figure is deliberately simple. It provides orientation before dense parameter detail.

A compact dataset-statistics table removes constants from prose and improves auditability.

The paper also states important deployment and attack-scope limitations **inside the experimental setup**, not only in Discussion.

### Transfer

For DQNGuard:

- give the reader the target/surrogate experiment geometry before selector equations;
- put the 20 directions × 6 reps = 120 cases in one audit-friendly summary;
- state no-leakage and operating-point constraints before asking the reader to interpret results;
- use the pipeline/selection figure for orientation, not neural-architecture ornament.

## Results architecture

This is the paper's strongest transferable feature.

The results escalate in analytical depth:

1. **aggregate feasibility**;
2. **condition-specific degradation**;
3. **attack/category breakdown**;
4. **feature ablation / design justification**;
5. **behavioral clustering / regimes**;
6. **group-level performance differences**;
7. **feature-structure verification**;
8. **mechanism correlation / performance verification**.

Each major RQ subsection ends with an explicit **Takeaway** statement.

### DQNGuard analogue

Our Results should similarly escalate:

1. F1/F2 — expose target-surrogate heterogeneity;
2. F3 — compare methods across all 120 cases;
3. F4 — show that individual selectors improve on random but remain imperfect;
4. F5 — establish B/C complementarity and the margin regime;
5. F6 — demonstrate target-specific gate behavior and tail suppression;
6. F7 — quantify regret/rank consequences;
7. F8 — distinguish useful adaptation from seed-driven switching;
8. close with oracle-gap and residual-failure interpretation.

The mitigation/gate should appear **after** the reader has seen the failure mode it addresses.

## Visual hierarchy

Observed roles:

- early testbed/system figures orient the physical measurement problem;
- a compact ML pipeline explains processing order;
- tables carry reproducibility constants and dense per-condition values;
- representative traces make the masking mechanism visually intuitive;
- PCA/group plots establish behavioral regimes;
- heatmaps/correlation plots support mechanism verification.

### Transfer

A figure earns space by answering a distinct question. Do not add visuals merely because a 12-page paper has room.

Our F1–F8 sequence should be treated as an **argument**, not an asset gallery.

## Results prose heuristics

The paper repeatedly uses the structure:

**observation → condition-specific contrast → interpretation → next analytical question.**

It does not stop after reporting a mean.

Strong transferable rules:

1. Treat heterogeneity as a result when it is systematic.
2. Show a failure condition before introducing the mitigation.
3. Move from aggregate scores to regimes/mechanisms.
4. End dense subsections with the scientific interpretation needed for the next subsection.
5. Use explicit takeaways selectively when a long result sequence risks losing the reader.
6. Keep model/design ablations tied to a decision the paper actually makes.

## Related Work placement

Related Work appears **after** Evaluation.

This works here because the first half of the paper is an empirical measurement narrative; the reader understands the study before receiving the broader taxonomy.

### Transfer boundary

Do **not** automatically copy this placement.

DQNGuard has deeper technical lineage in OSR/OOD, VarMax, DQN-IDS, and RFML. We need the remaining exemplars before deciding whether Related Work should stay early, become a compact Background section, or move later.

## Discussion role

The Discussion is genuinely distinct from Results.

It explicitly addresses:

- wider activity diversity not evaluated;
- threat/attack representativeness;
- per-device modeling and scalability;
- drift/recalibration implications;
- class imbalance and alternative detection paradigms.

### Transfer

Our Discussion should similarly handle:

- five-PA taxonomy scope;
- one dataset/capture lineage;
- surrogate availability assumptions;
- limited number of independent targets for meta-selection;
- residual PA4/Hop miss;
- diagnostic oracle non-deployability;
- generated/synthetic unknowns;
- multiple simultaneous unknowns;
- broader protocol/dataset validation.

Do not turn Discussion into a second Results section.

## Claim-boundary heuristics

The paper frequently places limitations near the assumption that creates them.

Examples of the pattern:

- attack representativeness is constrained where attacks are described;
- sampling-rate limitations are stated where measurement resolution is described;
- hardware/scalability limitations are stated where the testbed instrumentation is explained;
- broader deployment limitations return in Discussion.

### Transfer

Use **local limitation + global Discussion**.

For DQNGuard, no-target-leakage, diagnostic oracle status, and surrogate availability should be stated at the exact methodology/evaluation points where a skeptical reviewer would otherwise infer too much.

## Reproducibility heuristic

The paper puts public software/data availability immediately after the contribution list.

Transfer: if our artifact state is ready for public release, a concise availability statement near the Introduction can increase confidence. Do not promise public artifacts that are not actually ready.

## Writing-style heuristics

- Dense but straightforward IEEE prose.
- Topic sentence usually tells the reader what the paragraph is doing.
- Specialized concepts are explained before being used as evidence.
- Technical sections use descriptive mini-headings to lower navigation cost.
- Evaluation prose repeatedly restates which RQ is being answered.
- Important condition boundaries are explicit rather than implied.
- The paper favors direct causal/operational phrasing over rhetorical flourish.
- Short Takeaway boxes/sentences reduce reviewer effort after dense multi-figure sequences.

## Do emulate

- Feasibility → unresolved robustness question framing.
- Research-question-controlled evaluation.
- Aggregate → heterogeneity → regime → mechanism progression.
- Early and local statement of scope limitations.
- Simple orientation figures before parameter detail.
- Explicit subsection takeaways.
- Distinct Discussion with deployment/scalability/evidence-boundary content.
- Results that explain **when and why**, not merely which method wins.

## Do not emulate

- Do not copy its threat-model organization unless our operational framing truly requires it.
- Do not force explicit RQs if the other journal exemplars show a cleaner structure for our problem.
- Do not move Related Work late merely because this paper does.
- Do not imitate its many per-device tables when our matrices/selector figures carry the argument more efficiently.
- Do not import assumptions from power-side-channel intrusion detection into RF preliminary-action OSR.

## Transferable heuristics extracted

1. **A journal extension is strongest when it is organized around the uncertainty left by the conference paper, not the extra page allowance.**
2. **In a robustness paper, variation is a first-class scientific object, not error bars to hide.**
3. **Establish the failure regime before presenting the mechanism or mitigation.**
4. **Long Results sections need an escalation path: aggregate → condition → regime → mechanism → mitigation → residual failure.**
5. **Each figure/table should answer one named question in that escalation.**
6. **Use explicit takeaways to reduce reviewer effort after dense result sequences.**
7. **State evidence boundaries locally where assumptions arise, then synthesize them globally in Discussion.**
8. **Discussion should explain deployment/scalability/scope implications, not repeat numerical Results.**
9. **The archival contribution can be stronger when it identifies when a method is reliable and why than when it reports only a higher mean score.**
10. **The journal Introduction should make the conference→journal delta impossible to misunderstand on page 1.**
