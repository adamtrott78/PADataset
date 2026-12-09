# CW-03 — Invisible Finger: Practical Electromagnetic Interference Attack on Touchscreen-based Electronic Devices

## Status

**COMPLETE — SOURCE, WRITING/COMPOSITION, AND 17/17 PAGE VISUAL AUDIT COMPLETE**

Stream:
**Composition / writing exemplar**

Primary role:
**award-winning physical-signal security writing exemplar**

Selection signal:
**IEEE Symposium on Security and Privacy 2022 Distinguished Paper Award** (selection signal only; writing/composition independently evaluated below).

Important boundary:
this is a conference-paper craft exemplar. Its physical-signal security narrative and writing/composition patterns are useful, but its section order, page pressure, and conference formatting do **not** override the separate TDSC technical heuristic system.

---

# 1. Bibliographic identity

**Title:** Invisible Finger: Practical Electromagnetic Interference Attack on Touchscreen-based Electronic Devices

**Authors:** Haoqi Shan, Boyi Zhang, Zihao Zhan, Dean Sullivan, Shuo Wang, Yier Jin

**Venue:** 2022 IEEE Symposium on Security and Privacy (S&P)

**DOI:** 10.1109/SP46214.2022.9833718

**Published length:** 17 PDF pages including references and Appendix.

---

# 2. Exact source provenance

Exact source identities used from the transferred exemplar corpus:

- PDF SHA-256:
  `3c3651a129e873f1aad21c9cc74cf1fd50a65cb25520abba647de352711be6a9`
- Mathpix Markdown SHA-256:
  `6c19646aee0784f71b79d3dd48b297a8c101f8f5dc388ed72009780e3d41efe1`
- PDF page count: 17
- exact PDF rendered locally at 200 DPI: 17 PNG pages
- every rendered PNG page visually inspected individually: 17/17
- PDF metadata confirms title, IEEE S&P 2022 identity, and DOI
- Mathpix hierarchy, equations, threat model, figures, tables, practical attack evaluation, countermeasures, Related Work, Conclusion, and Appendix cross-checked against the PDF

The exact PDF footer records download through University of Massachusetts Dartmouth IEEE Xplore access on 3 December 2026.

---

# 3. Why this is a writing/composition exemplar

Invisible Finger must connect several domains without losing the security argument:

- capacitive touchscreen sensing;
- charge-transfer circuitry;
- electromagnetic coupling;
- signal frequency and field strength;
- simulated sensor behavior;
- physical proof-of-concept;
- precision touch generation;
- device/location detection;
- attack feedback;
- practical end-to-end security scenarios;
- defenses.

The paper's strongest craft is its **causal escalation**:

**touchscreen physics**
→ **explicit attacker model**
→ **IEMI theory**
→ **simulation**
→ **proof-of-concept**
→ **precision/control**
→ **environmental/device factors**
→ **practical obstacles**
→ **locator + feedback + antenna machinery**
→ **end-to-end attacks**
→ **countermeasures**

The paper does not ask the reader to accept a dramatic security demo before establishing the physical mechanism that makes the demo possible.

That makes it unusually relevant to DQNGuard's physical-signal/security communication problem.

---

# 4. Overall craft scorecard

Scale:
- **5 — exemplary**
- **4 — strong**
- **3 — adequate/mixed**
- **2 — weak**
- **1 — poor**

| Dimension | Score | Evidence-based assessment |
| --- | ---: | --- |
| Opening compression | 4 | Abstract and first two pages quickly establish touchscreen ubiquity, safety relevance, prior passive/limited active attacks, the no-contact IEMI attack, and concrete contribution bullets. |
| Problem funnel | 5 | The paper narrows from touchscreen sensing → active attack gap → synchronization limitations → physical mechanism → practical end-to-end attack. |
| Contribution visibility | 5 | Four contribution bullets separate mechanism, theory/empirics, controlled touch injection, and practical end-to-end attack infrastructure. |
| Threat/information boundary clarity | 5 | Dedicated Section III states attacker equipment, placement, victim-device assumptions, no prior location/orientation knowledge, and example attack goals. |
| Section architecture | 5 | Background → threat → attack theory → proof-of-concept → precise control → performance factors → practicalities → end-to-end attacks → countermeasures is strongly causal. |
| Paragraph function | 4 | Most paragraphs have clear jobs; some device/electromagnetic explanation is verbose. |
| Transitions | 5 | Section openings explicitly state what prior analysis established and what the next stage will validate or operationalize. |
| Terminology discipline | 4 | IEMI, E field, ghost touch, QT sensor, screen locator, touch-event detector, and antenna array remain stable; some circuit notation adds unavoidable density. |
| Equation staging | 5 | Touchscreen sensing equations precede attack equations; intuitive circuit/field figures accompany the derivation; Appendix carries heavier derivations. |
| Figure rhetoric | 5 | Visuals move from device structure → circuit → field model → simulation → proof-of-concept → precision → hardware → locator → practical attack. |
| Table rhetoric | 4 | Four tables give simulation settings, device attack success/accuracy, material effects, and locator results. Exact values are used where auditability matters. |
| Results ladder | 5 | Theory validation → field/frequency validation → precise control → device/environment factors → practical location/feedback → real attack scenarios. |
| Negative-result handling | 5 | Lower success/accuracy, failed devices/materials, thickness effects, adjacent-button failures, array-density tradeoffs, and countermeasures are stated directly. |
| Cost coupling | 4 | Attack success is repeatedly paired with accuracy, E-field/frequency requirements, distance/thickness, time, antenna density, and practical setup constraints. |
| Discussion quality | 4 | There is no generic Discussion section, but Practicalities, failure explanations, Countermeasures, and future-work boundaries perform substantial interpretive work. |
| Limitations boundary | 4 | Limitations are explicit through distance/thickness, antenna precision, scanning differences, failure causes, countermeasures, and future antenna designs; no dedicated Limitations section. |
| Conclusion landing | 4 | Concise synthesis of theory→validation→practical attack→countermeasure contribution, followed by concrete future-work limitations. |
| Sentence-level economy | 3 | Generally direct but often repetitive, grammatically awkward, and more verbose than the strongest craft exemplars. |
| Visual pacing | 5 | Early background/circuit visuals → theory/simulation → experimental visuals → practical hardware/photos → prose Countermeasures/Related Work/Conclusion → Appendix derivation. |
| Reviewer navigability | 5 | Section titles map cleanly onto scientific obligations; theory, POC, precision, performance factors, practicalities, real attacks, and defenses are easy to locate. |

**Overall craft assessment:** **excellent physical-signal security narrative and evidence-staging exemplar; strong reviewer navigation; mixed sentence-level polish.**

---

# 5. Opening funnel

The Introduction creates a clear physical-security funnel.

## Job 1 — establish the system surface

Touchscreens are ubiquitous in phones, tablets, laptops, vehicles, and medical systems.

The paper connects correct touchscreen behavior to user safety rather than treating touch sensing as a generic device feature.

## Job 2 — explain the physical sensing basis

The reader is told that capacitive touchscreens detect changes in electric fields at electrodes.

This prepares the attack mechanism before the term IEMI is asked to carry any meaning.

## Job 3 — distinguish prior attack classes

Prior touchscreen attacks are mostly:
- passive;
- inference-based;
- limited active attacks;
- often dependent on human touch or synchronization.

## Job 4 — state the new attack capability

The paper introduces a radiated IEMI attack that:
- requires no physical contact;
- works without synchronization;
- supports short taps, long presses, multi-touch, and omni-directional swipe gestures.

## Job 5 — state why the improvement is technically possible

The key difference is tied to:
- touchscreen operating theory;
- electric-field strength;
- signal frequency;
- scanning variation.

## Job 6 — enumerate four distinct contributions

The contribution list separates:
1. underlying mechanism;
2. theory + empirical factors;
3. accurate/complex touch injection;
4. practical end-to-end attack infrastructure.

### Craft lesson

The paper does not open with a dramatic exploit story alone.

It makes the exploit plausible by connecting:
**system surface → physical sensing → prior limitation → new physical mechanism → practical capability.**

---

# 6. Background before threat model

The paper devotes Section II to capacitive touchscreen operation.

It explains:
- self versus mutual capacitance;
- Tx/Rx electrodes;
- charge-transfer sensing;
- switches;
- sensed capacitance;
- touch threshold.

This is substantial background.

The dedicated Threat Model appears immediately afterward in Section III.

### Why this works

The attacker assumptions are easier to understand after the reader knows:
- what is being sensed;
- where the touch information originates;
- what electrical quantity must be perturbed.

### Transfer candidate

For physical-signal security papers, **system/signal background may need to precede the threat model** when the threat model would otherwise be unintelligible.

This does not mean background should be long by default.

For DQNGuard, inherited RF/preliminary-action/open-set machinery should be explained only to the level required to make the surrogate-dependence threat/information boundary understandable.

---

# 7. Threat-model writing

Section III is short and unusually concrete.

It states:

- attacker equipment:
  electrode plates, signal generator, RF power amplifier;
- physical placement:
  plates hidden under a table or desk;
- victim condition:
  capacitive touchscreen;
- device/OS generality:
  no fixed brand or operating system required;
- realistic usage assumption:
  victim places device face down on table;
- information assumption:
  no prior device location or orientation is required;
- capability goal:
  inject precise touch events and manipulate the device;
- concrete security outcomes:
  accessory abuse / malicious application installation.

### Craft strength

The threat model uses **operational nouns**, not abstract “strong attacker / weak attacker” labels.

A reviewer can immediately visualize:
- what the attacker owns;
- where it is placed;
- what is unknown;
- what success means.

### DQNGuard transfer

The true-unknown/quarantine contract should be written with the same operational concreteness:
what data exist, what are observed, what remain unavailable, what is selected, and what constitutes an invalid information leak.

---

# 8. Theory before demonstration

Section IV is titled **IEMI Attack Preliminaries**, but compositionally it is the scientific mechanism section.

It proceeds through:

1. attack intuition;
2. generating a targeted radiated IEMI signal;
3. effect on the touchscreen;
4. critical E-field strength;
5. critical frequencies.

The equations establish:
- how real touch perturbs the sensor;
- how external E field creates an equivalent disturbance;
- when the disturbance crosses the touch threshold;
- how signal phase/frequency affects the result.

Simulation is then used to validate the modeled sensor response.

### Craft lesson

The paper separates:
**“we can make the screen react”**
from
**“here is why the screen reacts.”**

The second comes first in the argument.

This makes the later attack demo evidence of a mechanism rather than a magic trick.

---

# 9. Appendix as derivation pressure valve

The main paper gives the essential equations and conclusions.

The Appendix carries:
- touchscreen scanning-mechanism details;
- full IEMI frequency derivation;
- detailed field-strength derivation;
- an additional cross-device signal figure.

This is a strong compression strategy.

### Why it works

The main paper retains:
- physical intuition;
- critical formulas;
- experimentally testable predictions.

The Appendix retains:
- derivation completeness;
- deeper device-scanning evidence.

### Transfer candidate

DQNGuard should keep reviewer-critical method semantics in the main paper, but supporting derivations/diagnostics that do not change the main reasoning path may be supplemental.

Do not move leakage/quarantine semantics or central metric definitions out of the main article.

---

# 10. Proof-of-concept as theory validation

Section V is explicitly framed as validating Section IV.

The paper states that the theory has been developed and simulation-validated; now a relatively ideal experimental setup tests:
- required field strength;
- frequencies;
- actual ghost-touch behavior.

This is excellent transition writing.

The evaluation is not introduced as:
“we conducted experiments.”

It is introduced as:
**“we will now test the predictions made by the preceding mechanism.”**

### Craft heuristic

Experimental sections are stronger when their first paragraph states **which prior claim they are validating**.

---

# 11. Results ladder

The empirical/security argument climbs through distinct realism levels.

## Stage 1 — idealized physical validation

- E-field simulation;
- minimum field strength;
- stationary ghost touches;
- moving plates;
- frequency sweep.

Question:
**does the physical theory predict real touchscreen behavior?**

## Stage 2 — precise screen control

The paper connects touch location to scanning timing.

Question:
**can the effect be localized rather than merely causing random ghost touches?**

## Stage 3 — practical-factor evaluation

Across devices and environments:
- success rate;
- spatial accuracy;
- table material;
- table thickness;
- antenna interference.

Question:
**what physical conditions govern practical reliability?**

## Stage 4 — practical infrastructure

Three obstacles are named:
1. attack antenna;
2. unknown phone location;
3. knowing whether a touch succeeded.

Solutions:
1. antenna array;
2. screen locator;
3. touch-event detector.

Question:
**what prevents the laboratory effect from becoming a real attack?**

## Stage 5 — end-to-end attack scenarios

Only after the prior stages does the paper show:
- iOS accessory/Siri abuse;
- Android malicious-app workflow;
- human-operated short tap;
- press-and-hold money transfer;
- omni-directional gesture unlock.

Question:
**does the complete mechanism produce security-relevant outcomes?**

## Stage 6 — countermeasures

Question:
**what defenses can break the demonstrated mechanism?**

### Craft lesson

The end-to-end exploit is the **last empirical rung**, not the first.

This is one of the strongest lessons in the entire composition exemplar corpus for physical-signal security.

---

# 12. Practical obstacles as a narrative device

Section VIII opens by explicitly naming three obstacles to a practical attack:

1. antenna design;
2. victim-device location;
3. knowledge that a touch injection succeeded.

The paper then maps each obstacle to one implemented component:

1. antenna array;
2. screen locator;
3. touch-event detector.

### Why this is strong writing

The reader can keep a three-item mental checklist through a long section.

The section becomes:
**obstacle → mechanism → validation**

instead of:
**hardware detail → hardware detail → hardware detail.**

### Transfer candidate

When DQNGuard has multiple mechanism components, each should be tied to a named failure/problem rather than introduced as implementation inventory.

---

# 13. Failure and negative-result handling

Invisible Finger is unusually candid about weaker conditions.

Examples:

## Device-specific spatial accuracy

Android devices can achieve 100% touch triggering while spatial accuracy is much worse than iOS devices.

The paper explains the scatter as leakage/unwanted EMI sensitivity rather than hiding it behind success rate.

## Table material

Metal/copper tabletops block the attack path.

This is reported as a genuine failure condition.

## Table thickness

Success drops as acrylic thickness increases.

The paper connects this directly to practical attack distance.

## iPad practical attack failures

The paper reports 6/10 success on iPad and identifies antenna-spacing/density as the main failure mechanism.

## Android malicious-app scenario

Only 3/10 complete attacks succeed.

The paper explains that adjacent-button touches frequently cause immediate failure.

## Human-operated attack failures

Human error / attack-distance variation is explicitly reported.

### Craft heuristic

When a physical attack fails, identify **which physical/control assumption broke**.

That creates credibility and useful boundary information.

---

# 14. Figure rhetoric

The main article contains **21 numbered figures**, plus **Fig. A-1** in the Appendix.

Despite the high count, the visual progression is coherent.

## Figs. 1–5 — target-system operation

- touchscreen structure;
- self/mutual capacitance;
- sensing-system architecture;
- charge-transfer circuit;
- switch timing.

Job:
**teach the physical system before attacking it.**

## Figs. 6–8 — attack mechanism

- E-field interference/equivalent circuit;
- simulated threshold crossing;
- equivalent sensor circuit / timing.

Job:
**make the mechanism visually auditable.**

## Figs. 9–12 — theory validation

- E-field simulation;
- observed ghost touches;
- moving-touch locations;
- field strength versus frequency.

Job:
**connect equations to physical behavior.**

## Fig. 13 — precise touch control

Job:
**show how timing + scan position can yield localized touch injection.**

## Figs. 14–15 — practical precision / table thickness

- hardware photo;
- spatial touch scatter.

Job:
**make accuracy and physical deployment visible.**

## Figs. 16–18 — locating and detecting

- device scan signatures;
- location-estimation result;
- success/failure feedback signal.

Job:
**show the sensing infrastructure needed for an out-of-sight attack.**

## Figs. 19–21 — end-to-end security scenarios

- complete laboratory attack rig;
- under-table installation;
- iOS/Android attack outcomes.

Job:
**make the final exploit path physically credible.**

## Fig. A-1 — cross-device scanning diversity

Job:
**support the claim that synchronization-dependent attacks are difficult to generalize.**

### Visual-system lesson

The figures track the causal ladder.

The paper's high figure count is justified because the claim itself is spatial, electrical, physical, and experimental.

---

# 15. Table rhetoric

The paper uses four main tables.

## Table I — QT sensor simulation parameters

Job:
**make the simulation assumptions auditable.**

## Table II — device success and accuracy

Columns include:
- device;
- OS;
- success;
- frequency;
- field strength;
- success rate;
- spatial dispersion.

Job:
**separate “attack triggers” from “attack is accurate.”**

This is especially strong.

## Table III — table-material effects

Job:
**show physical deployment limits across materials.**

## Table IV — screen-location detection

Job:
**show location-estimation performance and timing across devices/scanning methods.**

### Craft lesson

The strongest table columns correspond to **different dimensions of practical validity**, not merely multiple metrics from the same classifier.

---

# 16. Cost / practicality coupling

Attack effectiveness is never a single “success” number.

The paper repeatedly couples it with:

- required field strength;
- frequency;
- spatial accuracy/dispersion;
- table material;
- table thickness;
- antenna density;
- device geometry;
- locator computation time;
- attack completion time;
- failure due to adjacent controls;
- need for feedback.

This is analogous to the technical TDSC heuristic that security benefit must be paired with the condition/cost that prevents trivial interpretation.

---

# 17. Practical attack evaluation writing

The practical attack section is concrete.

The setup specifies:
- under-table antenna array;
- MDF bench thickness;
- randomly placed face-down device;
- participant unaware of antenna-array location;
- locator used first;
- attack mode switched after location estimation;
- touch-event detector used between sequential steps.

The paper explicitly distinguishes visualization instrumentation from attacker requirements:
the mirrored display / touch detection app is installed to illustrate experiments, while the attack itself does not require the victim to have those tools.

### Craft strength

This anticipates a skeptical reviewer question:
**“Does the demo only work because you instrumented the victim?”**

The paper answers it directly.

### Transfer candidate

DQNGuard should similarly distinguish:
- research instrumentation/evaluation access;
from
- information actually available to the deployed selector.

---

# 18. Countermeasure placement

Countermeasures receive a full Section X **before Related Work and Conclusion**.

The paper evaluates:
- force/pressure-based detection;
- low-cost shielding/accessory defense.

This is more persuasive than listing defenses in Future Work.

The countermeasures also expose the mechanism boundary:
- ghost touches have no physical pressure;
- shielding blocks the electromagnetic path.

### Craft heuristic

A defense/countermeasure section is strongest when defenses are derived from the demonstrated mechanism.

---

# 19. Related Work placement

Related Work is late.

This works because the paper's opening needs to quickly establish:
- touchscreen physics;
- threat model;
- mechanism;
- practical attack.

The late Related Work compares:
- IEMI attacks;
- touchscreen attacks;
- synchronization-dependent GhostTouch.

### Important boundary

This is a conference composition choice.
It is not evidence that DQNGuard's final TDSC article should place Related Work late.

The transferable lesson is only:
**do not let literature taxonomy interrupt the most important causal setup when the reader needs mechanism grounding first.**

---

# 20. Limitations and boundary setting

There is no dedicated Limitations section, but the paper repeatedly exposes boundaries.

Examples:

- synchronization varies substantially across devices;
- high-frequency behavior can diverge from simplified theory;
- >3.4 MHz ghost touches disappear in the tested setup;
- copper/metal tables block the attack;
- greater table thickness reduces success;
- antenna density versus coverage is a tradeoff;
- Android spatial precision is weaker;
- adjacent-button errors break multi-step attacks;
- attack distance/accuracy remain future-work targets;
- stronger antenna types would introduce implementation challenges.

### Craft judgment

Boundary handling is credible but distributed.

For DQNGuard, VeriFi remains the stronger model for an explicit limitations surface.

---

# 21. Conclusion landing

The Conclusion compresses the full causal chain:

- theory;
- simulation;
- experimental validation;
- critical field strength/frequency;
- commercial-device testing;
- environmental/physical factors;
- antenna array;
- locator;
- feedback detector;
- end-to-end scenarios;
- countermeasures.

The second paragraph gives concrete future work:
- greater distance;
- better accuracy;
- waveguide/needle;
- phased array;
- Yagi-Uda;
- implementation tradeoffs.

### Strength

The reader is reminded that the contribution is more than a proof-of-concept touch event.

### Weakness

The final impression is future-work-heavy rather than a pure significance landing.

---

# 22. Sentence-level economy

This paper is not a sentence-style exemplar.

Strengths:
- concrete nouns;
- explicit physical quantities;
- clear local section introductions;
- frequent cause/effect language;
- practical failure explanations.

Weaknesses:
- awkward grammar;
- repeated “we show / we find / we use” constructions;
- some redundancy;
- long sentences;
- occasional typographic/wording defects.

### Transfer judgment

Extract its **argument sequencing and evidence cadence**, not its sentence surface.

---

# 23. Visual pacing

The 17-page PDF has a strong composition rhythm.

## p. 1

Title, abstract, Introduction.

No large figure.

The paper establishes the security gap and begins the physical mechanism.

## p. 2

Four figures:
- touchscreen stack;
- electrode models;
- sensing architecture;
- charge-transfer circuit.

Contribution bullets and Background share the page.

This is a rapid visual tutorial.

## p. 3

Equation-heavy background.
Fig. 5 switch timing.
Threat Model begins.
IEMI Attack Preliminaries begins.

The page transitions from target-system physics to attacker physics.

## p. 4

Fig. 6 interference/equivalent circuit.
Fig. 7 simulated response.
Table I.
Equations for critical field strength.

This is the densest theory-validation bridge page.

## p. 5

Fig. 8 timing/circuit.
Frequency derivation.
Proof-of-Concept Evaluation begins.

Theory is closed by explicitly pointing to the next experimental validation.

## p. 6

Figs. 9–11.

Physical simulation and ghost-touch experiments dominate.

The page is nearly entirely theory→measurement validation.

## p. 7

Fig. 12 large frequency plot.
Fig. 13 precise attack illustration.
Sections VI–VII begin.

The visual transition is:
**can it happen? → can it be controlled?**

## p. 8

Fig. 14 hardware photo.
Experiment-design prose.
Accuracy/material/thickness analysis.

This is a practical-factor page.

## p. 9

Tables II–III + Fig. 15.
Section VIII Practicalities begins.

Exact device/environment evidence transitions into real-attack engineering.

## p. 10

Fig. 16 scan signals.
Screen-locator derivation.

Dense prose/equation page focused on locating the target.

## p. 11

Fig. 17 locator results.
Table IV.
Fig. 18 feedback signals.
Section IX begins.

The three practical obstacles are now experimentally closed.

## p. 12

Large Fig. 19 attack rig.
Fig. 20 under-table setup.
End-to-end iOS/Android scenario prose.

This is the first truly “attack-demo” visual page, deliberately late.

## p. 13

Fig. 21 attack screenshots.
Human-operated attack vectors.
Countermeasures begin.

The paper moves from end-to-end capability to defenses without lingering on spectacle.

## p. 14

Countermeasures finish.
Related Work.
Conclusion/Future Work.

No major result visual.

This is an interpretive slowdown.

## p. 15

References only.

## p. 16

References finish.
Appendix begins with scanning mechanism and frequency derivation.

## p. 17

Fig. A-1 dominates the top.
Appendix derivation closes below.

Large whitespace remains at the bottom.

---

# 24. Reviewer-question map

A skeptical reviewer can navigate the paper as follows.

1. **What physical system is being attacked?**
   - Section II / Figs. 1–5.

2. **What can the attacker do and what is unknown?**
   - Section III.

3. **Why should EM interference look like a touch?**
   - Section IV / Figs. 6–8.

4. **What field strength/frequency should trigger it?**
   - Section IV-D/E.

5. **Does the theory predict real behavior?**
   - Section V / Figs. 9–12.

6. **Can the touch be localized?**
   - Section VI / Fig. 13.

7. **How well does it work across devices/environments?**
   - Section VII / Tables II–III / Fig. 15.

8. **How can an attacker find an unseen device?**
   - Section VIII-B / Figs. 16–17 / Table IV.

9. **How does the attacker know the last injection succeeded?**
   - Section VIII-C / Fig. 18.

10. **Does the complete system produce real security outcomes?**
    - Section IX / Figs. 19–21.

11. **Where does it fail?**
    - Sections VII–IX, practical failure explanations.

12. **What blocks it?**
    - Section X.

13. **How does it differ from prior IEMI/touch attacks?**
    - Section XI + Appendix A.

This is excellent reviewer navigability.

---

# 25. DO EMULATE

1. **Explain the physical/signal mechanism before presenting the security exploit as evidence.**
2. **Use a dedicated, concrete threat model with equipment, placement, knowledge, and goals.**
3. **Make experiments explicitly validate predictions made by the preceding theory.**
4. **Increase realism in stages rather than jumping from theory directly to an end-to-end demo.**
5. **Name practical obstacles before introducing the components that solve them.**
6. **Map each practical obstacle to a distinct mechanism and validation.**
7. **Separate trigger success from spatial/operational accuracy.**
8. **Report physical/environmental failure conditions directly.**
9. **Explain failed attack attempts mechanistically.**
10. **Distinguish experimental instrumentation from attacker-accessible information.**
11. **Use hardware/photos/setup visuals when physical credibility matters.**
12. **Let figures follow the causal chain from target physics to end-system security outcome.**
13. **Use tables for exact cross-device/environment auditability.**
14. **Evaluate countermeasures derived from the mechanism rather than adding generic defense prose.**
15. **Use an Appendix for derivation detail that would interrupt the main causal narrative.**
16. **Slow down into prose after a dense experimental/attack sequence.**
17. **Keep the final attack scenario as the culmination of prior evidence, not as the opening spectacle.**

---

# 26. DO NOT EMULATE

1. Do not copy the conference section order into TDSC.
2. Do not copy the late Related Work placement automatically.
3. Do not copy the sentence-level grammar/style.
4. Do not use a large figure count unless the scientific claim is genuinely visual/physical.
5. Do not include hardware photos merely for atmosphere; they must answer credibility/setup questions.
6. Do not bury central DQNGuard information-boundary semantics in an Appendix.
7. Do not treat an end-to-end demo as proof of mechanism.
8. Do not claim generality across devices/protocols beyond tested evidence.
9. Do not let future-work hardware ideas become the final significance statement.
10. Do not assume every physical limitation requires a new experiment in DQNGuard.
11. Do not invent practical attack/deployment scenarios that the DQNGuard evidence does not support.
12. Do not confuse experimental instrumentation with deployable information access.

---

# 27. Provisional writing/composition heuristic candidates

These remain provisional until the full composition/writing exemplar stream is synthesized.

### CW-H31 — Physical-security narratives should earn the exploit through mechanism evidence

Target system → physical mechanism → theory → validation → practical control → end-to-end consequence.

### CW-H32 — Threat models are strongest when written operationally

List equipment, placement, available/unknown information, victim conditions, and concrete success capabilities.

### CW-H33 — Experimental sections should explicitly state which theoretical claim they validate

The Proof-of-Concept section is introduced as validation of Section IV's predictions.

### CW-H34 — Realism can be increased monotonically

Ideal POC → precision → device/environment variation → practical infrastructure → end-to-end attack.

### CW-H35 — Name practical obstacles before presenting engineering components

Three practical obstacles become antenna array, locator, and touch detector.

### CW-H36 — Security demonstrations should distinguish “can trigger” from “can control accurately”

Table II separates success rate from spatial dispersion/accuracy.

### CW-H37 — Failure cases should be explained through the mechanism

Adjacent-button failures, table thickness, metal surfaces, antenna spacing, and human error are interpreted physically/operationally.

### CW-H38 — Instrumentation and attacker information must be distinguished explicitly

Mirroring/detection tooling used for evaluation is not silently treated as attacker access.

### CW-H39 — The final end-to-end scenario should integrate already-validated components

The attack demo is evidence integration, not the first proof that the mechanism works.

### CW-H40 — Physical setup visuals can be scientific evidence

Room/table/antenna/device photos and diagrams increase credibility when geometry materially affects the claim.

### CW-H41 — Countermeasures are strongest when they interrupt the demonstrated causal path

Pressure sensing attacks the no-pressure property; shielding attacks the EM path.

### CW-H42 — Supporting derivations can move to an Appendix if the main argument retains the necessary prediction

The main article remains readable while derivation completeness is preserved.

### CW-H43 — Visual sequences can mirror causal sequences

System → circuit → attack field → simulation → observed effect → precision → practical infrastructure → end-to-end attack.

### CW-H44 — After visual/attack saturation, give the reader an interpretive slowdown

Countermeasures, Related Work, and Conclusion arrive after the dense practical-attack pages.

### CW-H45 — Award-level physical-security composition and award-level sentence style are separable

Invisible Finger's narrative architecture is excellent even though prose polish is mixed.

---

# 28. Specific transfer candidates for DQNGuard

These remain craft candidates, not final manuscript architecture.

## 28.1 Mechanism-before-performance

DQNGuard should not present selector performance before the reader understands:

- why surrogate choice affects open-world behavior;
- what evidence about candidate surrogates is available;
- what true-unknown information is quarantined;
- what confidence-space and feature-space geometry measure.

This is the closest transfer from Invisible Finger's theory-before-exploit structure.

## 28.2 Evidence realism ladder

A later DQNGuard Results architecture may benefit from a monotonic sequence:

1. expose fixed-surrogate dependence;
2. establish selector mechanism/decision behavior;
3. show aggregate improvement;
4. show ordered target-surrogate/replication robustness;
5. expose hard directions/residual failures;
6. interpret deployment/known-rejection consequences.

No new experiments are implied.

## 28.3 Practical-obstacle framing

If the final method contains multiple selector components, their introduction should answer named problems.

For example:
- one geometry view captures confidence-space separability;
- another captures feature-space geometry;
- cross-fitting/quarantine prevents forbidden target information;
- the adaptive decision resolves the “which evidence should dominate?” problem.

Exact framing remains deferred.

## 28.4 Instrumentation versus available information

Invisible Finger strongly reinforces a DQNGuard requirement:

**research/evaluation access must never be confused with selection-time access.**

The manuscript should visibly distinguish:
- information available to compute/fit the selector;
- true-target outcomes used only for held-out evaluation.

## 28.5 Physical-signal credibility

DQNGuard's RF domain should be explained with enough signal/process detail to make the security mechanism credible without turning the paper into a generic signal-processing article.

---

# 29. Comparison with CW-01 and CW-02

The three writing exemplars are complementary.

## vCNN

Strongest at:
- technical bottleneck funnel;
- conceptual Main Idea before prerequisites;
- formal proof versus empirical separation;
- reviewer navigation through dense formalism.

## VeriFi

Strongest at:
- explicit research-question contract;
- method taxonomy;
- core Results versus stress conditions;
- negative evidence;
- cost/security coupling;
- explicit Limitations.

## Invisible Finger

Strongest at:
- physical-signal mechanism narrative;
- operational threat model;
- theory → validation → realism ladder;
- practical obstacle decomposition;
- end-to-end consequence only after component evidence;
- mechanistic failure explanations;
- mechanism-derived countermeasures.

## Shared convergence

All three:
- establish the reason before the detailed mechanism;
- make the reader's next question visible;
- use visuals/tables as argumentative tools;
- disclose non-ideal behavior;
- preserve a clear route from claim to evidence.

---

# 30. Final craft verdict

**Why retain Invisible Finger:**  
It is an exceptional model for converting a physical phenomenon into a security argument without skipping causal steps. Its strongest craft is the mechanism-before-demo sequence, explicit operational threat model, monotonic realism ladder, practical-obstacle decomposition, failure explanation, and end-to-end attack as culmination.

**What not to overlearn:**  
Its conference section order, late Related Work, sentence-level polish, high figure count, and future-work-heavy final landing are not universal models.

**Best DQNGuard lesson:**  
A physical-signal security paper becomes persuasive when the reader can follow the complete causal chain from signal/mechanism assumptions to the final security consequence—and see exactly where that chain weakens or fails.

---

# 31. Verification manifest

- exact published IEEE S&P PDF: verified
- DOI: verified
- PDF SHA-256: `3c3651a129e873f1aad21c9cc74cf1fd50a65cb25520abba647de352711be6a9`
- Mathpix Markdown SHA-256: `6c19646aee0784f71b79d3dd48b297a8c101f8f5dc388ed72009780e3d41efe1`
- PDF page count: 17
- exact PDF rendered locally at 200 DPI: verified
- every rendered page visually inspected individually: 17/17
- Introduction/contributions: verified
- Background: verified
- Threat Model: verified
- theory/equation staging: verified
- Proof-of-Concept Evaluation: verified
- precise-control section: verified
- device/environment-factor evaluation: verified
- Practicalities section: verified
- practical attack evaluation: verified
- Countermeasures: verified
- Related Work: verified
- Conclusion/Future Work: verified
- Appendix derivations: verified
- main numbered figures: 21, visually cross-checked
- Appendix Fig. A-1: visually cross-checked
- main tables: 4, visually cross-checked
- all 20 composition/writing protocol dimensions scored

**CW-03 completion gate: PASS.**
