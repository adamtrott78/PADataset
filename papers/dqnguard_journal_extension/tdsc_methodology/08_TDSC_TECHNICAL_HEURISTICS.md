# 08 — TDSC Technical Exemplar Synthesis

Status: **FROZEN TECHNICAL-EXEMPLAR HEURISTICS — 2026-12-03**

Scope:
- derived only from the six COMPLETE TDSC technical exemplar cards;
- informed by the existing TDSC target profile;
- does **not** yet incorporate the separate composition/writing exemplar stream;
- does **not** yet synthesize reusable prior IoT-J/journal-extension heuristics;
- does **not** authorize manuscript rewriting or final article-architecture freeze.

Technical exemplar set:

1. **IS-WARS** — RF / wireless / physical-signal security
2. **CARD** — robustness / transfer / distribution shift
3. **SMILE → Toward Secure Live Enclave Introspection** — conference-to-TDSC extension + security mechanism
4. **Perception-Aware Attack...** — conference-to-TDSC extension + signal-security attack/defense
5. **RearView** — modern intrusion/anomaly detection + dependability
6. **KARMA** — compact/page-efficient TDSC anomaly-detection article

The purpose of this file is to convert exemplar-specific observations into a TDSC-only construction policy while preserving disagreements and conditional patterns.

---

# 1. Synthesis method

A rule is treated as **cross-exemplar** only when it is supported by multiple independent exemplar roles or when two extension lineages independently show the same archival pattern.

A behavior that appears in only one role is retained as **conditional**, not promoted to a universal TDSC convention.

Conflicts are not averaged away.

Examples:
- some papers use a page-1 figure; others use none;
- some place Related Work early; IS-WARS places it late;
- some use many figures; KARMA uses only three;
- some use explicit Threat Model sections; KARMA does not;
- some use explicit limitations sections; others distribute claim boundaries through threat/evaluation/deployment sections.

The correct synthesis is therefore:
**TDSC is strict about argumentative jobs and evidentiary boundaries, but flexible about the exact surface used to perform those jobs.**

---

# 2. Cross-exemplar evidence matrix

| Construction question | Supporting exemplars | Synthesized conclusion |
| --- | --- | --- |
| Must the paper establish the failure before the fix? | IS-WARS, CARD, RearView, SMILE, Perception-Aware | Yes. The mechanism is strongest when it is visibly a response to a demonstrated limitation/failure. |
| Must security/dependability benefit be paired with a cost or competing objective? | IS-WARS, CARD, Perception-Aware, RearView, KARMA | Yes when a trivial or operationally unacceptable route to the headline metric exists. |
| Must the information/threat boundary be clear? | IS-WARS, CARD, SMILE, RearView; implicit/deployment-bound in KARMA | Yes when the scientific claim depends on what the mechanism/attacker can observe or do. |
| Should evaluation follow the motivating failure model? | IS-WARS, CARD, RearView, SMILE, Perception-Aware | Yes. Robustness evidence should attack the assumptions used to motivate the method. |
| Should failure regimes be shown rather than hidden by aggregates? | IS-WARS, CARD, RearView, SMILE, KARMA | Yes. Heterogeneity, tail behavior, weaker conditions, and residual limits increase credibility. |
| Are figures/tables allowed to be numerous? | CARD, RearView, Perception-Aware | Yes, when each answers a distinct reviewer question. |
| Are figures/tables allowed to be sparse? | KARMA | Yes, when exact-value tables and one comprehensive framework figure carry the argument better. |
| Is a page-1 hero required? | Perception-Aware and KARMA: no; RearView: page-1 problem figure, page-2 hero; IS-WARS/CARD: early orienting visuals | No. Visual placement follows argumentative need. |
| Is Related Work position fixed? | Perception-Aware/CARD/KARMA/RearView: early; IS-WARS: late | No. Position is conditional on what the reader must know before the method. |
| Is a standalone Limitations section required? | Perception-Aware/RearView/KARMA: explicit Discussion/Limits; IS-WARS/CARD: boundaries distributed | No. The claim boundary is required; the heading/location is not. |
| Can inherited conference material remain in an archival extension? | SMILE, Perception-Aware | Yes, when needed for self-contained reading and clearly separated from new technical territory. |
| Is “more experiments” sufficient archival novelty? | SMILE, Perception-Aware | No. New technical objects and changed evaluation questions are the stronger extension pattern. |
| Should Discussion restate Results? | RearView, KARMA, Perception-Aware, CARD | No. Discussion should interpret deployment, cost, generalization, residual risk, and claim boundaries. |
| Should the Conclusion end on limitations? | all six | No. End on supported technical/security significance. |

---

# 3. Mandatory TDSC construction heuristics

These are the strongest cross-exemplar rules.

## TDSC-H1 — Establish the dependability/security failure before presenting the fix

A mechanism should appear as the answer to a concrete failure, limitation, or deployment contradiction.

Observed patterns:
- IS-WARS: CTI vulnerability and stealth constraints precede attack optimization.
- CARD: standard transfer learning fails to preserve robustness under deployment change.
- SMILE: conference mechanism exposes a deployment/security limitation that motivates Hyper-SMILE.
- Perception-Aware: non-differentiable qDev / narrow attack search / conceptual-only defense create the archival opening.
- RearView: intra-flow ambiguity and static-graph cost precede the two-stage system.
- KARMA: high anomaly-detection accuracy conflicts with edge-device resource constraints.

**DQNGuard implication:** fixed-surrogate dependence is not background trivia. It is the central dependability failure that must be made legible before the geometry-adaptive selector is presented.

---

## TDSC-H2 — Make the scientific boundary explicit when the claim depends on information access

When correctness depends on what is or is not observable, that boundary is part of the method.

Cross-exemplar support:
- attacker knowledge tiers in IS-WARS;
- threat model / source-target conditions in CARD;
- security-property/trust boundaries in SMILE;
- black-box assumptions in Perception-Aware;
- adversary/design goals in RearView.

KARMA shows that not every anomaly-detection paper needs a standalone threat-model section, but it does **not** weaken this rule when the boundary is scientifically central.

**DQNGuard implication:** true-target/true-unknown quarantine, target-blind selector inputs, and cross-fitting boundaries must be localized and unmistakable. They cannot be left for the reader to infer from experimental prose.

---

## TDSC-H3 — Pair the headline benefit with the metric that prevents trivial success

Strong TDSC arguments repeatedly couple success with cost:

- IS-WARS: attack effectiveness + throughput/stealth.
- CARD: robustness + clean behavior/resource cost.
- Perception-Aware: attack success + perceptual quality.
- RearView: weighted F1 + FPR/FNR + operational burden.
- KARMA: F1 + parameters/latency/memory.

**DQNGuard implication:** Unknown F1 and Known rejection are co-equal operating criteria. OSR macro-F1 provides joint context. A reader must not be able to interpret indiscriminate rejection as a successful open-world detector.

---

## TDSC-H4 — Build evaluation as a skeptical-reviewer evidence ladder

The six papers do not organize evaluation as a flat catalog.

Recurring ladder:

1. establish the principal outcome;
2. expose the operating cost/error structure;
3. test the motivating failure condition;
4. test harder or changed conditions;
5. attribute behavior to mechanism/components;
6. report residual failures;
7. interpret deployment/generalization boundaries.

Role-specific examples:
- IS-WARS: physical effect → profile corruption → learned-system failure → benign-interference control → denoising boundary.
- CARD: scarce-data transfer → more data → ablation → adaptive attacks → cost → deployment.
- RearView: main performance → FPR/FNR → adversarial stress → CrossAttack → ablation/sensitivity → efficiency → deployment.
- KARMA: accuracy → complexity → hardware → streaming → ablation → deployment boundaries.

**DQNGuard implication:** Results should be sequenced by reviewer questions, not by the order experiments happened or files were generated.

---

## TDSC-H5 — Robustness experiments must correspond to the failure model

Do not add generic stress tests merely to make the paper look broader.

Examples:
- CARD attacks domain/model change and adaptive evasion because those define its robustness problem.
- RearView attacks mimicry, pollution, IP randomization, and coordinated cross-session behavior because those threaten its design assumptions.
- IS-WARS tests NLOS, benign interference, and denoising because they threaten attack feasibility/stealth.

**DQNGuard implication:** the ordered target-surrogate matrix, replication variation, selector regret/failure cases, and target-blind selection behavior are central because they test surrogate-dependence. They are stronger than unrelated benchmark expansion.

---

## TDSC-H6 — Report heterogeneous and residual failure structure

Aggregate means are insufficient when dependability is the claim.

Observed forms:
- class-/activity-specific susceptibility in IS-WARS;
- scenario/task-dependent robustness in CARD;
- mechanism trade-offs in SMILE;
- attack/quality trade-offs and population/model limits in Perception-Aware;
- multiple attack regimes and residual FPs in RearView;
- deployment/generalization/adversarial limits in KARMA.

**DQNGuard implication:** residual selector failures, difficult target-surrogate directions, replication variation, and any supported regret/tail-risk evidence should be visible rather than hidden behind aggregate selector means.

---

## TDSC-H7 — Every major visual or table must have one reviewer-facing job

This is the strongest visual rule across the set.

Figures are used when the reader needs:
- mechanism;
- spatial/geometric structure;
- trend/trajectory;
- causal intuition;
- physical setup;
- failure pattern.

Tables are used when the reader needs:
- exact values;
- capability matrices;
- settings;
- multidimensional auditability;
- compact ablation comparisons.

KARMA proves that TDSC does not reward figure count.
CARD and RearView prove that many figures are acceptable when each asks a different scientific question.

**DQNGuard implication:** visual selection must be job-based. No figure survives merely because it already exists.

---

## TDSC-H8 — Do not duplicate exact-value and trend evidence without a distinct purpose

Examples:
- RearView uses Table II for exact cross-dataset metrics and Fig. 7 for FPR/FNR intuition.
- KARMA uses tables for exact comparisons and figures only for framework/trends/time series.
- IS-WARS uses tables for exact network/control values and figures for causal/physical behavior.

**DQNGuard implication:** if a table already reports exact selector/comparator metrics, a figure must reveal structure that the table cannot—e.g., target-surrogate geometry, switching regimes, or failure concentration.

---

## TDSC-H9 — The mechanism figure is earned by the argument; page-1 hero placement is optional

The exemplar set rejects a universal “hero on page 1” rule.

Patterns:
- Perception-Aware: no page-1 hero.
- KARMA: no figure until page 3.
- RearView: page 1 proves the problem; page 2 presents the architecture hero.
- IS-WARS/CARD: early orienting/problem-space visuals.

Synthesized rule:
**place the first major visual where it answers the highest-value unresolved reader question.**

**DQNGuard implication:** the fixed-surrogate dependency visual may earn earlier placement than the final selector architecture if it is the clearest proof of the paper's motivating dependability failure. This is a later architecture decision, not yet frozen.

---

## TDSC-H10 — Self-contained reading justifies inherited background

SMILE and Perception-Aware explicitly retain substantial conference-era foundation.
IS-WARS also supplies enough domain background for non-specialists.

The correct archival extension is not:
“delete inherited material because it is old.”

It is:
“retain only the inherited material required to understand the new problem/mechanism, while making the new technical territory unmistakable.”

**DQNGuard implication:** the article must re-explain enough original DQNGuard, open-set calibration, feature/input construction, and surrogate logic for a reader who has never read MILCOM.

---

## TDSC-H11 — Archival extension novelty should be embodied in named technical objects

The two direct conference→TDSC lineages converge strongly.

SMILE:
conference mechanism → deployment/security limitation → Hyper-SMILE → new trust/security/evaluation territory.

Perception-Aware:
qDev/timbre-search limitation → differentiable SNN → CEMF-PA → implemented defense → new evaluation territory.

The extension is recognizable without counting paragraphs.

**DQNGuard implication:** the archival paper's center of gravity must be the new target-blind selection problem and its technical response—not “more directions,” “more seeds,” or a larger matrix.

---

## TDSC-H12 — Archival novelty should change the evaluation question

Both extension exemplars show this.

New mechanisms create new questions:
- new deployment/trust model;
- new comparative trade-offs;
- new computational behavior;
- new attack/defense robustness;
- new operating costs.

**DQNGuard implication:** the new article should ask whether target-blind selection removes fixed-surrogate dependence while respecting the true-unknown information boundary and known-rejection cost—not merely whether more target-surrogate combinations reproduce the MILCOM result.

---

## TDSC-H13 — New archival work should occupy visible technical and visual territory

Perception-Aware gives the new SNN, CEMF-PA, and defense their own method/evaluation territory.
SMILE gives the new mechanism its own architecture/security/evaluation territory.

This does not require a publication-history table.

**DQNGuard implication:** the selector mechanism, quarantine/cross-fitting protocol, robustness evidence, and residual-risk analysis should be visible as major article objects.

---

## TDSC-H14 — Discuss operating/deployment meaning, not only statistics

RearView translates FPR into alert burden.
KARMA connects precision and resource metrics to operator/deployment feasibility.
CARD explicitly maps robustness evidence to deployment scenarios.
IS-WARS interprets throughput as stealth.
Perception-Aware interprets perceptual degradation as the cost of attack success.

**DQNGuard implication:** Known rejection should be explained as the cost imposed on legitimate known preliminary actions. Do not invent unsupported traffic-volume conversions; interpret only what the frozen evidence supports.

---

## TDSC-H15 — Discussion should define meaning, boundary, and residual risk

Across recent exemplars, Discussion does work that Results should not:

- deployment implications;
- cost interpretation;
- generalization;
- untested conditions;
- residual failure;
- operational boundaries.

It should not merely repeat numeric findings.

**DQNGuard implication:** Discussion should interpret target-blind selection, information quarantine, known-rejection burden, residual surrogate dependence, and supported deployment limits.

---

## TDSC-H16 — End on demonstrated significance

All six exemplars land on the mechanism/system significance rather than allowing limitations/future work to become the final substantive impression.

**DQNGuard implication:** the final paragraph should return to why robust target-blind surrogate selection matters for dependable open-world RF/security sensing.

---

## TDSC-H17 — Reproducibility details belong to the evaluation contract, but internal orchestration does not

CARD, RearView, and KARMA expose the details needed to understand/reproduce their operating claims.
The target profile also favors a clean public repository/data surface.

The lesson is not to publish internal experiment-system vocabulary.

**DQNGuard implication:** expose:
- datasets/data release;
- partition/replication semantics;
- selector fitting/evaluation boundary;
- model/input configuration needed for comprehension;
- exact regeneration surface where appropriate.

Do not expose:
- p#t# IDs;
- code-variable names;
- orchestration labels;
- CSV/JSON evidence bookkeeping.

---

## TDSC-H18 — Compactness is an information-design problem, not a scientific-thinning problem

KARMA is the clearest evidence:
12 pages still support method, broad comparison, hardware/streaming, ablation, Discussion, and limitations.

RearView also fits a large evaluation program into a bounded article by sequencing questions tightly.

**DQNGuard implication:** the ~12-page target should be pursued by removing redundancy and assigning one job per object—not by deleting reviewer-critical boundaries, self-contained explanation, or failure evidence.

---

# 4. Conditional TDSC heuristics

These are legitimate TDSC patterns but are **not universal rules**.

## C1 — Dedicated Threat Model section

Use when adversary capability or information access is central to validity.

Supported by:
IS-WARS, CARD, RearView, SMILE/Perception-Aware variants.

Not universal:
KARMA distributes its deployment/security boundary.

**DQNGuard resolution:** explicit information-boundary treatment is mandatory because leakage/target blindness is central; exact heading/section placement remains unfrozen.

---

## C2 — Related Work placement

Early:
CARD, Perception-Aware, RearView, KARMA.

Late:
IS-WARS.

No universal venue rule is supported.

**Decision rule:** place Related Work where it minimizes reader uncertainty without interrupting the strongest problem→mechanism chain.

---

## C3 — Page-1 visual

Possible jobs:
- problem evidence;
- system/threat orientation;
- none.

No universal hero rule.

**Decision rule:** the first visual should answer the most important question that prose alone cannot answer efficiently.

---

## C4 — Figure-heavy versus table-heavy Results

Figure-heavy:
CARD, RearView, Perception-Aware, IS-WARS.

Table-heavy:
KARMA.

Both are TDSC-valid.

**Decision rule:** use figures for structure/trends/geometry and tables for exact auditability.

---

## C5 — Standalone Limitations section

Useful but not mandatory.

Boundary may be carried through:
- explicit Discussion/Limits;
- threat model;
- harder-condition results;
- deployment discussion;
- conclusion framing.

**Decision rule:** claim boundaries must be explicit and easy to locate even if no section is titled “Limitations.”

---

## C6 — Algorithm/pseudocode

Useful when a discrete procedure is more auditable as steps.

KARMA and IS-WARS use algorithms effectively.
Not every mechanism requires one.

**DQNGuard resolution:** do not create pseudocode unless it clarifies the selector/cross-fitting procedure more efficiently than prose/equations.

---

## C7 — Hardware/runtime evidence

Required only when deployability/performance cost is part of the scientific claim.

KARMA makes hardware central.
RearView measures runtime/memory.
Other papers do not make identical hardware claims.

**DQNGuard resolution:** do not reopen experiments for hardware evidence unless manuscript construction exposes a genuine separately authorized evidence gap.

---

# 5. Resolved exemplar disagreements

## 5.1 “TDSC papers need a page-1 hero”

**Rejected.**

Evidence:
- Perception-Aware and KARMA do not.
- RearView deliberately delays the architecture until page 2.
- Other exemplars use early visuals for orientation/problem structure rather than a mandatory full pipeline.

Rule:
**hero placement is argumentative, not ceremonial.**

---

## 5.2 “TDSC prefers many figures”

**Rejected.**

KARMA succeeds with three figures and eleven tables.
CARD and RearView use many figures because their robustness programs contain many distinct visual questions.

Rule:
**TDSC rewards nonredundant evidence objects, not a target figure count.**

---

## 5.3 “Related Work must come immediately after Introduction”

**Rejected as universal.**

IS-WARS demonstrates a late Related Work placement.
Recent exemplars often place it early.

Rule:
**Related Work position is conditional.**

---

## 5.4 “Every security paper needs a standalone Threat Model heading”

**Rejected as universal, retained as a scientific-boundary requirement.**

KARMA does not use one.
Other exemplars localize the boundary strongly.

Rule:
**the relevant information/threat/deployment boundary must be explicit; its heading is secondary.**

---

## 5.5 “A limitations section weakens the paper”

**Rejected.**

Recent exemplars use limitations to define the supported claim.
Older/other exemplars distribute boundaries through evaluation and deployment conditions.

Rule:
**credible boundary-setting strengthens the paper when it follows demonstrated evidence.**

---

## 5.6 “Conference extension means replacing inherited content”

**Rejected.**

SMILE and Perception-Aware retain inherited foundation for reader independence.

Rule:
**replace or compress only inherited material that no longer performs a reader-facing job.**

---

## 5.7 “More replications/conditions are themselves archival novelty”

**Rejected.**

The direct extension exemplars show stronger novelty as:
predecessor limitation → new technical object → new security/evaluation question.

Rule:
**broader evidence validates the new problem/mechanism; it does not substitute for one.**

---

# 6. DQNGuard TDSC-only construction constraints

These are consequences of the technical synthesis, not a frozen manuscript outline.

## 6.1 Central problem

The article must make this reviewer-legible:

**fixed surrogate choice creates a dependability failure in open-world RF preliminary-action detection.**

The broader target-surrogate evidence is valuable because it demonstrates that failure.

---

## 6.2 Central technical response

The archival contribution should be legible as:

**target-blind surrogate selection under a strict true-unknown information boundary, using complementary confidence-space and feature-space geometry with leakage-safe fitting/evaluation.**

Exact final naming remains governed by the publication terminology work and later synthesis.

---

## 6.3 Non-negotiable information boundary

The reader must be able to identify:

- what “true unknown” means;
- which samples/outcomes are quarantined;
- what candidate-surrogate evidence is available;
- where selector fitting occurs;
- how cross-fitting / leave-one-target-out prevents leakage;
- which information is unavailable at selection time.

---

## 6.4 Metric contract

The paper must keep:

- **Unknown F1** — unknown-detection benefit;
- **Known rejection** — cost to legitimate known behavior;
- **OSR macro-F1** — joint operating summary.

No headline claim should make Unknown F1 interpretable without Known rejection.

---

## 6.5 Evidence ladder candidate

Without freezing section order, the technical set supports the following **reviewer-question sequence**:

1. Does fixed-surrogate dependence actually exist?
2. Why is this a dependability/security problem rather than ordinary hyperparameter sensitivity?
3. What information may the selector use?
4. What mechanism selects a surrogate without the true unknown?
5. Does it improve the aggregate operating point?
6. Does it improve behavior across ordered target-surrogate conditions and replications?
7. Where does it still fail or incur regret?
8. What does Known rejection mean operationally?
9. What claims/generalization remain unsupported?

This is an evidence sequence, not yet the manuscript section architecture.

---

## 6.6 Visual policy candidate

The technical exemplars support:

- preserve a strong target-surrogate spatial visual because the failure is inherently relational;
- use one comprehensive mechanism visual if it can legibly carry inherited DQNGuard + geometry selector + quarantine boundary;
- keep exact metric summaries in tables where a plot does not reveal additional structure;
- retain a regime/switching visual only if it makes the selector mechanism easier to reason about;
- retain residual-risk/failure visualization only if it reveals concentration/structure not already visible elsewhere;
- remove any visual that repeats another object's rhetorical job.

Final visual selection remains deferred until writing/composition exemplar synthesis and article-architecture freeze.

---

## 6.7 Extension framing candidate

The strongest TDSC-only framing is:

**original DQNGuard establishes fixed-surrogate feasibility**
→ **expanded evidence exposes surrogate identity as a dependability failure**
→ **target-blind selection becomes the new technical problem**
→ **geometry-adaptive selection + leakage-safe information boundary become the new technical response**
→ **robustness/failure/cost evidence establishes what dependence is removed and what residual risk remains**

This is a synthesis candidate, not final manuscript wording.

---

# 7. Anti-patterns rejected by the technical exemplar set

Do not:

1. equate larger experiment count with archival novelty;
2. lead with the selector before proving why surrogate selection is a problem;
3. hide the true-unknown information boundary in implementation detail;
4. report Unknown F1 without Known rejection context;
5. use aggregate means to hide difficult target-surrogate directions;
6. add generic robustness experiments unrelated to the stated failure model;
7. create a figure because a result exists;
8. create a table because exact values exist if the values do not answer a reviewer question;
9. duplicate the same result as plot + table without distinct jobs;
10. force a page-1 hero;
11. force Related Work into a fixed venue position;
12. treat Discussion as a Results recap;
13. invent deployment numbers from unsupported assumptions;
14. claim robustness or generalization outside the evaluated boundary;
15. use internal experiment-system vocabulary in publication prose;
16. compress away inherited DQNGuard machinery needed for reader independence;
17. end the paper on a limitations/future-work dump;
18. reopen experiments merely to imitate an exemplar.

---

# 8. Technical-exemplar stop decision

The six selected technical exemplars cover all required roles:

- A — conference-to-TDSC extension: **SMILE + Perception-Aware**
- B — robustness / transfer: **CARD**
- C — RF / wireless / physical-signal security: **IS-WARS**
- D — security mechanism / system design: **SMILE** with support from IS-WARS/RearView
- E — intrusion/anomaly detection: **RearView**
- F — compact/page-efficient TDSC: **KARMA**

There is no current uncovered technical composition gap requiring another technical exemplar.

Supplemental papers such as Air-Gap Electromagnetic Covert Channel and Anomaly Detection in Event-Triggered Traffic Time Series remain available but should **not** be analyzed merely to enlarge the corpus.

Reopen technical exemplar acquisition only if later synthesis identifies a named gap that the current six cannot answer.

---

# 9. What this synthesis does NOT decide

Still unfrozen:

- final title;
- final Abstract;
- final Introduction;
- exact section order;
- Related Work placement;
- exact threat/information-boundary section placement;
- page-1 visual choice;
- final hero-figure content/layout;
- final figure/table inventory;
- exact table count;
- exact page budget by section;
- final prose style;
- final paragraph/sentence architecture;
- final conclusion wording.

Those decisions require:
1. the separate composition/writing exemplar stream;
2. TDSC writing/composition heuristic synthesis;
3. classification of reusable prior journal-extension/writing heuristics;
4. explicit conflict-resolution synthesis;
5. only then, article-architecture freeze.

---

# 10. Next safe action

Proceed to the **composition/writing exemplar stream one exemplar at a time** under `04_COMPOSITION_WRITING_EXEMPLAR_PROTOCOL.md`.

Do not rewrite the manuscript yet.

Do not redesign the final figures yet.

Do not reopen scientific experiments.

The technical TDSC construction policy is now durable enough to serve as one input to the later full methodology synthesis.
