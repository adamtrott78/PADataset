# 09 — Composition and Writing Heuristic Synthesis

Status: **FROZEN WRITING/COMPOSITION EXEMPLAR HEURISTICS — 2026-12-03**

Scope:
- derived from the five COMPLETE composition/writing exemplar cards;
- intended to complement, not replace, `08_TDSC_TECHNICAL_HEURISTICS.md`;
- same-journal TDSC exemplars carry venue-adjacent composition evidence;
- conference exemplars contribute craft patterns only and do **not** override TDSC structural/format conventions;
- does **not** yet incorporate the reusable prior journal-extension / IoT-J-era heuristic inventory;
- does **not** authorize manuscript rewriting or final architecture freeze.

Composition/writing exemplar set:

1. **vCNN: Verifiable Convolutional Neural Network Based on zk-SNARKs** — same-journal award-level technical exposition
2. **VeriFi: Towards Verifiable Federated Unlearning** — same-journal award-level question/evidence architecture
3. **Invisible Finger** — award-winning physical-signal security narrative
4. **Alert Alchemy** — award-winning operational-security Discussion/recommendation craft
5. **“Better Be Computer or I’m Dumb”** — award-winning mixed-method human/signal empirical narrative

The purpose of this file is to turn exemplar-specific craft observations into a reusable writing/composition policy while preserving role-specific differences and negative-transfer warnings.

---

# 1. Synthesis rule

A writing heuristic is promoted to **cross-exemplar** when:
- multiple independent exemplar roles support it;
- or one role provides a uniquely strong craft solution to a problem DQNGuard demonstrably has.

A behavior that appears only because of:
- conference page limits;
- cryptographic proof requirements;
- qualitative interview methods;
- human-subjects methods;
- physical attack hardware

is retained as **conditional**, not universal.

The synthesis therefore distinguishes:

1. **mandatory argumentative jobs**;
2. **conditional surface choices**;
3. **role-specific patterns**;
4. **negative-transfer rules**;
5. **DQNGuard-specific craft implications that remain non-architectural.**

---

# 2. Cross-exemplar craft matrix

| Writing/composition question | Supporting exemplars | Synthesized conclusion |
| --- | --- | --- |
| Should the problem be established before technical detail? | all five | Yes. Every exemplar earns the mechanism/evidence by first establishing the failure, gap, or operational question. |
| Should the Introduction narrow rather than accumulate background? | vCNN, VeriFi, Invisible Finger, Alert Alchemy, Better Be Computer | Yes. Strong openings form a funnel or question contract. |
| Should the reader see the conceptual mechanism before dense prerequisites? | vCNN, VeriFi, Invisible Finger | Yes when the method is technically dense. |
| Should RQs map visibly to evidence? | VeriFi, Better Be Computer; Alert Alchemy indirectly | Yes. Exact subsection mirroring is optional, but the mapping must be obvious. |
| Should evidence modalities be separated by role? | vCNN, Better Be Computer, Alert Alchemy, Invisible Finger | Yes. Proof, measurement, qualitative explanation, stress tests, and Discussion should not be conflated. |
| Should negative evidence be visible? | all five | Yes. Failures, trade-offs, resource limits, non-consensus, and disagreement sets improve credibility. |
| Should a headline metric be paired with cost/error structure? | all five | Yes. “Better” is incomplete without the competing error, resource, workflow, or security consequence. |
| Should Discussion repeat Results? | Alert Alchemy, Better Be Computer, VeriFi; vCNN shows weaker counterexample | No. Discussion should interpret trade-offs, deployment, residual risk, and boundary. |
| Must there be a standalone Limitations section? | VeriFi yes; others mostly distributed | No. But complex unsupported conditions must be explicit and easy to locate. |
| Must there be a page-1 hero or constant visuals? | no exemplar supports this as universal | No. Visual pacing follows cognitive task. |
| Can dense prose/formal pages be good composition? | vCNN, Alert Alchemy, Better Be Computer | Yes when the reader has already been oriented and the current task benefits from sustained reasoning. |
| Should complex figures carry semantic captions? | VeriFi, Better Be Computer, Alert Alchemy | Yes. Caption semantics are part of navigation. |
| Should the conclusion end on future work? | mixed; several exemplars are weaker here | Prefer no. Close on supported significance when possible. |
| Does award status make all prose exemplary? | all cards reject this | No. Exemplar authority is component-specific. |

---

# 3. Mandatory writing/composition heuristics

## CW-S1 — Build the opening as a narrowing chain

Strong openings do not accumulate generic background.

Observed patterns:

- vCNN: application consequence → verification need → naive solution failure → zk-SNARK possibility → proving-cost bottleneck → convolution bottleneck.
- VeriFi: right to be forgotten → federated unlearning difficulty → verification gap → three research questions.
- Invisible Finger: touchscreen use → capacitive sensing → prior attack limitation → new IEMI capability.
- Alert Alchemy: alert fatigue → downstream automation → upstream rule source → rule-management knowledge gap.
- Better Be Computer: deepfake threat → detector benchmarks → users omitted → unknown human susceptibility → human/model comparison gap.

**DQNGuard implication:** the Introduction should progressively narrow toward surrogate dependence and target-blind selection rather than beginning with a broad catalog of RF/open-set background.

---

## CW-S2 — Establish the reader question before presenting the object that answers it

Examples:

- vCNN earns QPP by first showing why standard convolution proofs are too expensive.
- VeriFi earns specialized markers by first showing why unlearning cannot simply be trusted or checked with generic metrics.
- Invisible Finger earns locator/feedback hardware by naming practical attack obstacles first.
- Alert Alchemy earns rule-quality recommendations by showing downstream alert filters do not address upstream rule generation.
- Better Be Computer earns the human/model comparison only after human behavior has been measured and explained.

**Rule:** never introduce a mechanism, figure, metric, or analysis simply because it exists in the project.

---

## CW-S3 — Give the reader a conceptual model before dense formal or procedural detail

Strong examples:

- vCNN “Main Idea” before long cryptographic preliminaries;
- VeriFi framework + timeline before method equations;
- Invisible Finger target-system/circuit intuition before IEMI derivation.

**DQNGuard implication:** a concise reader-facing overview should explain:
- what surrogate must be selected;
- what information is available;
- what true-unknown information is unavailable;
- why confidence-space and feature-space evidence are complementary;
before detailed selector/cross-fitting formalism.

---

## CW-S4 — Make contribution bullets correspond to distinct scientific obligations

Strong contribution lists separate:
- problem/method;
- system/mechanism;
- security property;
- evaluation;
- reproducibility/operational evidence.

Do not create several bullets that restate one novelty claim.

**DQNGuard implication:** contribution bullets should make the new problem, target-blind mechanism/information boundary, robustness evidence, and operating-cost/failure analysis separately legible.

---

## CW-S5 — Research questions must create a visible question-to-evidence contract

VeriFi is the strongest direct example.
Better Be Computer shows the same pattern across quantitative, qualitative, and comparative evidence.
Alert Alchemy shows that empirically derived themes may mediate the mapping without breaking it.

**Rule:** a reviewer should be able to answer:
- where is this question tested?
- which evidence object answers it?
- what is the direct finding?
- what boundary remains?

without reconstructing the paper manually.

---

## CW-S6 — Order sections by epistemic dependency, not convention

Observed dependency chains:

- vCNN: conceptual idea → prerequisites → construction → proof → measurement.
- VeriFi: questions → framework → taxonomy → core answers → stress conditions → limits.
- Invisible Finger: system physics → threat → theory → validation → practical control → exploit → defenses.
- Alert Alchemy: workflow → rule evidence → cross-theme interpretation → recommendations.
- Better Be Computer: measure → explain → compare → diagnose → interpret.

**Rule:** section order should follow what the reader must know next.

Venue-specific constraints still come from the TDSC technical synthesis.

---

## CW-S7 — Keep evidence types in distinct blocks until each has earned its own conclusion

Do not prematurely fuse:
- mechanism definition;
- proof/security argument;
- experimental outcome;
- qualitative interpretation;
- deployment recommendation.

Better Be Computer is the strongest mixed-method example:
quantitative human performance → qualitative reasoning → model comparison → Discussion.

vCNN similarly separates proof from performance.

**DQNGuard implication:** fixed-surrogate failure evidence, selector definition, evaluation semantics, operating results, residual failures, and deployment interpretation should remain distinguishable.

---

## CW-S8 — Increase realism monotonically

Strong patterns:

- vCNN: primitive → controlled network → deep network → canonical real models.
- Invisible Finger: theory → simulation → POC → precision → device/environment variation → practical infrastructure → end-to-end attack.
- VeriFi: core question answers → adversarial server/participant → multi-leaver/Non-IID.
- Better Be Computer: individual → consensus → operating metrics → same-sample model comparison.

**Rule:** evidence should become progressively harder/more realistic, not jump randomly among conditions.

---

## CW-S9 — Show heterogeneity before collapsing to an aggregate when heterogeneity is scientifically important

Better Be Computer shows individual/dataset variation before “average human.”
Invisible Finger shows device/environment differences.
VeriFi shows method-combination differences.
Alert Alchemy shows organization/deployment variation.

**DQNGuard implication:** ordered target-surrogate structure and replication variation should not disappear behind a single selector mean.

---

## CW-S10 — Headline benefit must be followed by the error/cost vector

Examples:

- vCNN: proving speed + CRS + verify time + proof size.
- VeriFi: unlearning quality + task cost + time + storage + security/invasiveness.
- Invisible Finger: attack success + spatial accuracy + field strength + distance/material constraints.
- Alert Alchemy: coverage + false positives + workload + resource cost.
- Better Be Computer: accuracy + precision/recall/F1 + FPR/FNR.

**DQNGuard implication:** Unknown F1 must remain coupled to Known rejection and OSR macro-F1.

---

## CW-S11 — Diagnose disagreement/failure sets rather than stopping at leaderboard rank

Better Be Computer is the strongest exemplar:
it analyzes samples where:
- human wins;
- model wins;
- both fail.

Invisible Finger explains failed attack attempts mechanistically.
VeriFi separates method failures under harder settings.
Alert Alchemy treats non-consensus as meaningful.

**DQNGuard implication:** residual selector failures/regret and difficult target-surrogate directions should be interpreted, not hidden.

---

## CW-S12 — Negative evidence should eliminate naive narratives

Examples:

- vCNN exposes memory failures and remaining FC overhead.
- VeriFi shows natural forgetting/generic metrics/invasive markers can fail.
- Invisible Finger shows material/distance/device failures.
- Alert Alchemy shows more automation/resources/coverage are not universally better.
- Better Be Computer rejects “models simply beat humans.”

**Rule:** adverse evidence should sharpen the contribution and boundary.

---

## CW-S13 — Reviewer navigability is a scientific writing property

Navigation surfaces include:

- answerable section titles;
- Main Idea;
- named RQs;
- algorithms;
- taxonomy tables;
- boxed findings;
- explicit stress/limitations sections;
- semantic captions.

**Rule:** every major reviewer objection/obligation should have an obvious destination.

---

## CW-S14 — Use tables to reduce reader memory load

Strong uses:
- method/capability taxonomies;
- exact cost vectors;
- codebooks;
- statistical tests;
- device/environment comparisons.

A table should answer:
**what multi-dimensional comparison would otherwise be difficult to remember?**

Do not use tables to inventory manuscript history.

---

## CW-S15 — Use figures for conceptual, spatial, temporal, causal, or disagreement structure

Strong figure jobs:

- service/framework mechanism;
- timeline/procedure;
- physical causal chain;
- workflow location of the problem;
- heterogeneity;
- disagreement sets;
- stress behavior.

Do not create a figure merely because a metric exists.

---

## CW-S16 — Complex figures need semantic captions

Strong captions explain:
- axes/rows/columns;
- encoded cases;
- failure criterion;
- main takeaway.

This is especially important for:
- matrices;
- heatmaps;
- multi-condition plots;
- disagreement diagrams.

**DQNGuard implication:** target-surrogate matrices and any selector-regime visual should be understandable from caption + figure without reconstructing experiment code.

---

## CW-S17 — Visual pacing may group cognitive modes

The exemplar set rejects constant alternation as a universal rule.

Examples:
- vCNN: orientation visuals → formal pages → result-figure burst.
- Alert Alchemy: sparse visuals → long contextual Results → prose Discussion.
- Better Be Computer: methodology → quantitative visuals → qualitative evidence → comparative visuals → prose Discussion.

**Rule:** group pages according to the reader's current cognitive task.

---

## CW-S18 — Discussion should reorganize Results around meaning and trade-offs

Strong Discussion patterns:

- Alert Alchemy: specificity × alerts × coverage × organizational context.
- Better Be Computer: human/model error asymmetry → pipeline order → training trade-off.
- VeriFi: stress/security boundaries and explicit Limitations.

vCNN is a useful counterexample: its Discussion is narrower/future-work-heavy and should not be treated as universal authority.

**DQNGuard implication:** Discussion should not walk figure-by-figure. It should interpret:
- target-blindness;
- Known-rejection burden;
- residual dependence/regret;
- deployment assumptions;
- generalization boundary.

---

## CW-S19 — Operational recommendations/implications must include their countervailing cost

Examples:

- Alert Alchemy: more specificity lowers noise but can reduce coverage.
- Better Be Computer: more suspicious human training may reduce false negatives but increase false positives.
- VeriFi: strong verification can create security/resource costs.
- Invisible Finger: better attack coverage may require antenna density/complexity.

**Rule:** recommendations are stronger when written:
**finding → implication → trade-off → scope condition.**

---

## CW-S20 — Make limitations explicit after the contribution is demonstrated

VeriFi proves a standalone Limitations section can strengthen a complex paper.
Other exemplars distribute limits successfully.

**Rule:** heading is conditional; visibility is mandatory.

For DQNGuard, a dedicated or clearly localized boundary surface is likely valuable because:
- true-unknown quarantine;
- evaluated protocol/action corpus;
- residual selector failures;
- unevaluated deployment conditions
are central to claim validity.

---

## CW-S21 — Reproducibility statements should name both availability and boundary

Better Be Computer explicitly lists:
- released coded data/models/figure code;
- withheld participant responses due to IRB.

DQNGuard should likewise distinguish:
- public dataset/code;
- regeneration surface;
- supplemental diagnostics;
- information not used by the deployed selector.

Avoid vague “data available online” claims.

---

## CW-S22 — Terminology discipline is part of argument validity

Examples:
- Alert Alchemy distinguishes alert vs alarm.
- Better Be Computer avoids “deepfake” in participant-facing prompts.
- vCNN centralizes cryptographic vocabulary.
- VeriFi uses stable unlearning/verification roles.

**DQNGuard implication:** publication terms for:
known behavior, true unknown, target unknown, surrogate, selection, rejection, confidence geometry, feature geometry, and quarantine
must be frozen before final drafting.

---

## CW-S23 — End on demonstrated significance, not a future-work dump

Alert Alchemy is the strongest positive example.
Several other exemplars are weaker because future work dominates the final impression.

**DQNGuard implication:** the last substantive sentence should return to why target-blind robust open-world RF sensing matters, with limitations already bounded earlier.

---

## CW-S24 — Award status is a selection signal, not blanket writing authority

Across all five cards:
- some award papers have awkward sentences;
- some have weaker Discussion;
- some have dense/visually demanding results;
- some have distributed limitations.

**Rule:** borrow component-specific craft, never a whole-paper aesthetic by prestige.

---


## CW-S25 — Define semantics affirmatively before corrective negation

Strong papers establish the operative facts first:
- what the system does;
- when each stage occurs;
- what information is available;
- what outputs leave the system;
- what larger operational role the system serves.

Only after those semantics are clear should prose reject a plausible competing interpretation.

Exemplar pattern:
- **RearView** states threat/design conditions before the mechanism, so later architecture prose does not need defensive caveats.
- **Perception-Aware** localizes attacker knowledge and unavailable information before method details.
- **vCNN** explains the service relation in prose and uses figures/captions to reinforce that relation rather than introduce it for the first time.
- **Alert Alchemy** uses an operational pipeline to show upstream/downstream position while the prose supplies the interpretation.
- **KARMA** explains operational usability and unevaluated interface scope in prose instead of overloading the framework caption.

**Rule:**
prefer:
**positive semantic definition → visual reinforcement → targeted clarification if still necessary**

over:
**ambiguous description → caption disclaimer → “this is not X” repair**.

This rule generalizes the anti-strawman policy:
- do not manufacture a false interpretation merely to negate it;
- do not lead with what the system does *not* do when the reader can be told directly what it *does*;
- use negation only when a real, plausible misunderstanding remains after positive definition.

**DQNGuard implication:**
pre-deployment surrogate selection, live RF inference, target-blind information access, CWoS operational context, and downstream cyber/EMS reasoning should be defined affirmatively in prose before Fig. 1. The figure visualizes those already-defined semantics; the caption remains concise and descriptive.

# 4. Role-specific craft patterns

## 4.1 vCNN — dense technical exposition

Use when DQNGuard needs:
- conceptual preview before formal detail;
- centralized vocabulary;
- separation of method validity from empirical performance;
- technical slowdown without decorative visuals.

Do not copy:
- acronym density;
- theorem/proof surfaces;
- future-work-heavy Discussion.

---

## 4.2 VeriFi — broad question/evidence architecture

Use when DQNGuard needs:
- explicit RQ contract;
- framework + information/timing distinction;
- core Results separated from stress/failure conditions;
- explicit Limitations;
- semantic captions for dense matrices/heatmaps.

Do not copy:
- heavy symbolic method prefixes;
- radar-chart density;
- repeated “systematic/holistic” language.

---

## 4.3 Invisible Finger — physical-signal causal narrative

Use when DQNGuard needs:
- signal mechanism before security consequence;
- operational threat/information assumptions;
- monotonic realism;
- component tied to named obstacle;
- instrumentation/deployment information distinction.

Do not copy:
- conference order;
- high figure count;
- hardware/demo spectacle where not evidence-supported.

---

## 4.4 Alert Alchemy — operational interpretation

Use when DQNGuard needs:
- metric meaning in workflow context;
- coupled trade-off Discussion;
- non-universal operating implications;
- recommendations with exceptions;
- root-cause framing.

Do not copy:
- interview-heavy prose;
- qualitative prevalence logic;
- unsupported operational conversions.

---

## 4.5 Better Be Computer — multi-layer empirical diagnosis

Use when DQNGuard needs:
- heterogeneity before aggregate;
- error-asymmetry analysis;
- same-case disagreement analysis;
- explicit findings as reviewer landmarks;
- quantitative difference followed by explanatory diagnosis.

Do not copy:
- human-study machinery;
- qualitative taxonomy unless real evidence exists.

---

# 5. Resolved writing/composition disagreements

## 5.1 “Research questions must appear verbatim as Results subsection titles”

**Rejected as universal.**

VeriFi strongly benefits from near-verbatim mapping.
Alert Alchemy uses thematic Results derived from coding.
Both remain navigable.

Rule:
**question-to-evidence mapping must be obvious; exact title mirroring is optional.**

---

## 5.2 “Every complex paper needs a standalone Limitations section”

**Rejected as universal.**

VeriFi demonstrates the value of one.
Other papers distribute limits credibly.

Rule:
**complex unsupported conditions must be explicit and easy to locate.**

For DQNGuard, the technical boundary is complex enough that a clearly localized limitations/boundary surface is favored.

---

## 5.3 “Every paper needs a concrete scenario in the Introduction”

**Rejected as universal.**

vCNN benefits greatly from a concrete AI-doctor service.
Other papers establish significance without a single story.

Rule:
**use a concrete scenario when it compresses an abstract security property into a decision the reader can understand.**

---

## 5.4 “More visuals make a paper easier to read”

**Rejected.**

Invisible Finger legitimately needs many physical visuals.
Alert Alchemy succeeds with two figures.
vCNN intentionally sustains long formal pages.

Rule:
**visual count follows rhetorical jobs and cognitive mode.**

---

## 5.5 “Related Work belongs in one fixed position”

**Rejected.**

The craft stream includes both early and late literature placement.

Rule:
venue conventions come from the TDSC technical synthesis; compositionally, literature should not interrupt the highest-value causal chain.

---

## 5.6 “Every empirical paper should use boxed Findings”

**Rejected as universal.**

Better Be Computer uses them effectively.
Other papers achieve navigation through RQs/subsections/tables.

Rule:
**use explicit finding landmarks when long evidence blocks would otherwise be hard to summarize.**

---

## 5.7 “A Discussion should be long”

**Rejected.**

Discussion quality is defined by interpretive work, not length.

Rule:
**Discussion must explain meaning, trade-off, deployment, boundary, and residual risk with minimal repetition.**

---

# 6. DQNGuard composition constraints from the craft stream

These are craft constraints, not yet a frozen outline.

## 6.1 Introduction craft candidate

The five exemplars jointly support a narrowing chain resembling:

**open-world RF preliminary-action detection matters**
→ **DQNGuard (conference) establishes feasibility with a fixed surrogate**
→ **expanded evidence exposes surrogate identity as a dependability failure**
→ **choosing with the true unknown would violate the deployment/information contract**
→ **target-blind surrogate selection is therefore the new problem**
→ **confidence-space and feature-space geometry provide complementary evidence**
→ **this article evaluates whether adaptive target-blind selection reduces dependence while controlling known rejection and residual risk**

This is not final prose and does not freeze paragraph count.

---

## 6.2 Method exposition craft candidate

Before formal selector details, the reader should know:

- what is being selected;
- which candidate evidence exists;
- what true-unknown information is unavailable;
- why two geometry views exist;
- where cross-fitting enters;
- what output the selector produces.

Then formal names/equations can be introduced.

---

## 6.3 Results craft candidate

The writing stream supports a reviewer-question sequence such as:

1. **How severe is fixed-surrogate dependence?**
2. **What operating behavior does the target-blind selector achieve?**
3. **How does behavior vary across directions/replications rather than only in the mean?**
4. **When/why do confidence-space and feature-space evidence differ?**
5. **Where does the adaptive selector still fail or incur regret?**
6. **What Known-rejection cost accompanies the improvement?**
7. **What does the residual structure mean for deployment/generalization?**

This is a craft/evidence sequence only; final section architecture remains deferred.

---

## 6.4 Reviewer-landmark candidate

DQNGuard may benefit from explicit one- or two-sentence answer statements after each RQ/evidence cluster.

Possible form:
- “RQ-A answer: …”
- “Finding: …”
- short bold lead sentence.

Exact surface remains unfrozen.

---

## 6.5 Discussion craft candidate

The eventual Discussion should use:

**measured finding**
→ **security/dependability interpretation**
→ **operational cost/trade-off**
→ **residual failure**
→ **scope condition**

Avoid:
- figure-by-figure recap;
- generic “future work” catalog;
- unsupported universal deployment advice.

---

## 6.6 Caption policy candidate

For complex visuals, captions should state:

- what rows/columns/axes mean;
- what is empty/not applicable;
- what condition is being compared;
- the main takeaway;
- any information-boundary caveat needed for correct interpretation.

---

# 7. Writing/composition anti-patterns rejected by the exemplar set

Do not:

1. open with generic domain history before the specific failure is visible;
2. introduce the selector before the surrogate-dependence problem is earned;
3. use contribution bullets as five novelty adjectives;
4. make RQs that do not map to distinct evidence obligations;
5. mix method definition and result interpretation until neither is locatable;
6. show only aggregate means when directional heterogeneity is central;
7. let one metric stand in for the complete operating trade-off;
8. treat an adverse result as something to hide;
9. claim one method “wins” when failure/error structure is more nuanced;
10. infer causality from a proxy/correlation without validation;
11. create dense figures without semantic captions;
12. create a visual merely to avoid a prose-heavy page;
13. copy award-paper sentence style mechanically;
14. copy conference section order into TDSC;
15. move central information-boundary semantics to supplement/appendix;
16. let Discussion restate Results;
17. make deployment recommendations without a countervailing cost/boundary;
18. invent operational cost conversions that were not measured;
19. use “systematic,” “holistic,” “novel,” “state-of-the-art,” or similar adjectives as substitutes for evidence;
20. use internal experiment naming in publication prose;
21. claim unrestricted reproducibility without naming what is actually public;
22. close on a laundry list of future work if a stronger supported significance landing exists.

---

# 8. Writing/composition exemplar stop decision

The selected five-paper craft stream covers the intended roles:

- same-journal dense technical exposition: **vCNN**
- same-journal question/evidence architecture: **VeriFi**
- physical-signal security narrative: **Invisible Finger**
- operational-security Discussion/recommendations: **Alert Alchemy**
- human/signal mixed-method empirical narrative: **Better Be Computer**

The stream is mature enough for synthesis.

**Stop rule:**
do not add another composition/writing exemplar merely to enlarge the corpus.

Reopen exemplar acquisition only if later drafting exposes a named uncovered craft problem, for example:
- a specific sentence-economy gap;
- an unusually difficult caption/visual-rhetoric problem;
- a specific threat-model exposition problem not covered here.

No such gap currently blocks the methodology.

---

# 9. What this synthesis does NOT decide

Still unfrozen:

- final manuscript title;
- exact Abstract wording;
- exact Introduction paragraph count;
- exact section names/order;
- final Related Work placement;
- exact RQ labels;
- whether explicit “Finding” callouts are used;
- final hero/first visual;
- final figure/table count;
- exact method diagram count;
- standalone Limitations heading versus integrated boundary treatment;
- exact Discussion subsection titles;
- final conclusion wording;
- sentence-level voice.

These require:
1. prior-heuristic reuse inventory;
2. conflict resolution between TDSC technical heuristics, writing/composition heuristics, and reusable prior methodology;
3. article-architecture freeze;
4. then component-by-component drafting with user review.

---

# 10. Next safe action

Proceed to the **reusable prior-heuristics inventory and conflict-resolution phase**.

Use:
- `03_PRIOR_HEURISTICS_REUSE_MAP.md`;
- prior journal-extension / writing / evidence / visual heuristics;
- `08_TDSC_TECHNICAL_HEURISTICS.md`;
- this writing/composition synthesis.

Classify prior heuristics as:
- **KEEP**
- **ADAPT**
- **RETIRE**
- **TDSC-OVERRIDDEN**

Explicitly retire:
- IoT-J-specific constraints;
- eight-page pressure heuristics;
- any composition rule that came from venue compression rather than scientific clarity.

Do **not** rewrite manuscript sections yet.

Do **not** redesign final figures yet.

Do **not** reopen experiments.
