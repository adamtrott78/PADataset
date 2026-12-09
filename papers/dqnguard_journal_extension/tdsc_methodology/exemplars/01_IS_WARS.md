# Exemplar 01 — IS-WARS

## Status

**COMPLETE — TECHNICAL, WRITING, AND PAGE-BY-PAGE VISUAL AUDIT COMPLETE**

Primary role: **C — RF / wireless / physical-signal security**

Secondary roles:
- D — security mechanism / system design
- B — robustness / physical-condition evaluation

This card records evidence from the complete published TDSC article. It is exemplar-specific analysis only. No observation below becomes a final TDSC heuristic until the full exemplar set is analyzed.

---

# 1. Bibliographic identity

**Title:** IS-WARS: Intelligent and Stealthy Adversarial Attack to Wi-Fi-Based Human Activity Recognition Systems

**Authors:** Pei Huang, Xiaonan Zhang, Sihan Yu, Linke Guo

**Venue:** IEEE Transactions on Dependable and Secure Computing

**Volume / issue:** Vol. 19, No. 6, November/December 2022

**Pages:** 3899–3912

**DOI:** 10.1109/TDSC.2021.3110480

**Published article length:** 14 formatted pages including references and author biographies.

Published-PDF sources:
- https://www.cs.fsu.edu/~xzhang/files/IS-WARS_Intelligent_and_Stealthy_Adversarial_Attack_to_Wi-Fi-Based_Human_Activity_Recognition_Systems.pdf
- https://cecas.clemson.edu/~linkeg/Publication/TDSC22-Huang.pdf

Visual inspection:
- exact 14-page published PDF inspected page-by-page;
- exact Mathpix Markdown cross-checked against the published layout;
- persistent 200-DPI per-page PNG render set available on the Lambda corpus;
- figure/table placement, whitespace, section boundaries, and page-level pacing verified from the rendered pages.

---

# 2. Why this exemplar was selected

IS-WARS is unusually useful for DQNGuard because it is a TDSC security article whose scientific mechanism is inseparable from wireless-signal behavior.

It teaches how TDSC can connect:
- RF/physical-layer phenomena;
- an explicit adversarial/security problem;
- attacker assumptions;
- theoretical feasibility;
- signal-level empirical evidence;
- a concrete attack mechanism;
- evaluation on a learned system;
- operational stealth/cost;
- defenses and limits.

This is substantially closer to DQNGuard's communication problem than a generic anomaly-detection paper.

---

# 3. What TDSC problem the article claims to solve

The paper begins from a system assumption: Wi-Fi-based human-activity recognition relies on CSI and is typically designed for benign or naturally noisy wireless environments.

It then turns cross-technology interference (CTI) into an adversarial mechanism.

The security failure is not simply reduced classification accuracy. The attacker seeks interference that:
1. changes CSI enough to cause misrecognition;
2. preserves normal Wi-Fi transmission/decoding closely enough to remain stealthy;
3. survives de-noising used by the receiver/recognition system.

The article therefore treats **stealthiness and attack effectiveness as simultaneous system requirements**.

This is a security-mechanism framing rather than a signal-classification framing.

---

# 4. Page count and pacing

Published pagination:
- 3899 through 3912 = 14 pages total.

Approximate pacing:
- pp. 3899–3900: Abstract, Introduction, Preliminaries.
- p. 3901: System Overview and Assumptions; attack overview; start of Feasibility Study.
- pp. 3902–3904: Feasibility Study, equations, empirical CTI study, vulnerability analysis, Table 1.
- pp. 3904–3906: Design of IS-WARS, optimization formulation, Algorithm 1, advanced scheme; transition into evaluation.
- pp. 3906–3909: Performance Evaluation, settings, network metrics, signal/profile effects, real learned system, control comparison.
- p. 3909 onward: Potential Defenses, Related Work.
- p. 3910: Conclusion / beginning of references.
- pp. 3911–3912: References and author biographies.

The technical body is allowed to breathe. Multiple pages establish feasibility and system assumptions before the full mechanism/evaluation sequence.

---

# 5. Section architecture

## 1 — Introduction

Security/application motivation, threat gap, consequences, key design challenges, high-level solution, contribution list.

## 2 — Preliminaries

### 2.1 CSI in Wi-Fi-Based Recognition
### 2.2 CTI in Heterogeneous Environment
### 2.3 Signal De-Noising and Threats

Provides enough signal/network background for a reader who is not already an RF-sensing specialist.

## 3 — System Overview and Assumptions

### 3.1 Problem Definition
### 3.2 IS-WARS Attacker Model

Defines the system, attacker knowledge, and three attack objectives.

## 4 — Feasibility Study

### 4.1 Theoretical Analysis of CTI Impact on CSI
### 4.2 Empirical Study on CTI-Impacted CSI
### 4.3 Existing Recognition Systems and Their Vulnerabilities
### 4.4 De-Noising Performance Against CTI

This is a major standalone section before the design itself.

## 5 — Design of IS-WARS

### 5.1 Wi-Fi Packet Sniffing
### 5.2 Malicious CTI Generation
### 5.3 Iterative Optimal Solution Finding
### 5.4 Advanced Scheme

Contains the optimization/mechanism and Algorithm 1.

## 6 — Performance Evaluation

### 6.1 Evaluation Settings
### 6.2 Throughput Analysis
### 6.3 Attacking Mathematical Profiles
### 6.4 Improvement With Advanced Attacking Scheme
### 6.5 Attacking a Real System
### 6.6 De-Noising Performance versus Interference

## 7 — Potential Defenses

Defense opportunities at signal preprocessing, feature extraction, and activity recognition.

## 8 — Related Work

### 8.1 Applications of Human Activity Recognition
### 8.2 Wireless Signal Interference
### 8.3 Attacks to Wireless Systems

## 9 — Conclusion

Short landing statement after defenses and related work.

---

# 6. Page-1 framing

The first page follows a strong security escalation:

1. establish the usefulness/ubiquity of Wi-Fi human-activity recognition;
2. explain the dependence on CSI;
3. identify the real-world wireless vulnerability;
4. distinguish ordinary jamming from the more consequential stealthy attack;
5. give a concrete harm example;
6. state the conflicting design requirements;
7. introduce CTI as the mechanism.

The page-1 argument is therefore:

**valuable system → hidden assumption → exploitable physical mechanism → operational consequence → nontrivial attack constraints → proposed attack**

The paper does not begin with the optimization algorithm.

---

# 7. Threat/system-model placement

Threat/system assumptions are elevated to a full early section before feasibility and design.

The attacker model distinguishes two knowledge levels:
- **Basic:** superficial/sensed environment information;
- **Advanced:** richer system/environment knowledge.

The article explicitly defines three objectives:
1. obtain sufficient environmental/system knowledge;
2. remain effective while preserving normal transmission/decoding closely enough for stealth;
3. survive receiver/system de-noising.

The information boundary and attacker capability are therefore part of the scientific object.

---

# 8. Treatment of prior/conference work

IS-WARS is not being used as the conference-extension exemplar, so no conference-version delta is inferred here.

Transferable observation:
the article is self-contained. It reintroduces the recognition-system and CTI background needed to understand the attack rather than requiring readers to retrieve another paper first.

---

# 9. Method exposition sequence

The exposition is deliberate:

1. explain the target sensing system;
2. formalize attacker assumptions/objectives;
3. analyze how CTI affects CSI;
4. empirically confirm the physical effect;
5. map the effect onto vulnerabilities of multiple recognition paradigms;
6. analyze whether de-noising removes the effect;
7. present the attack design;
8. formulate the optimization objective;
9. provide the iterative attack algorithm;
10. extend to an advanced/dynamic attack.

The method is justified from mechanism outward instead of presenting an algorithm first.

---

# 10. Equation / algorithm staging

Equations first establish:
- CSI representation;
- SINR behavior;
- path-loss/interference factors;
- effects on recognition quantities;
- de-noising behavior.

The design section then uses those quantities to formulate the attacker's optimization.

Algorithm 1 appears only after the optimization objective and constraints are explained.

The algorithm is not the first formal object.

---

# 11. Experimental-design exposition

Evaluation begins with a dedicated settings subsection:
- attacker setting;
- environmental setting;
- experimental settings.

Concrete context includes:
- 3 m × 5 m room;
- 1.5 m sender/receiver separation;
- Nexus 5 Wi-Fi devices with Nexmon;
- ZigBee CC26x2R LaunchPads;
- 2.4 GHz channels;
- twenty volunteers.

The physical validity boundary is visible before performance results.

---

# 12. Baseline / comparison organization

The article does not rely on one generic baseline table.

Comparisons answer specific security questions:
- clean versus varying CTI levels for network/stealth behavior;
- clean versus attacked signal/profile quantities;
- basic versus advanced attack;
- LOS versus NLOS advanced attack;
- original versus attacked learned-system accuracy;
- attacker versus benign ZigBee interference;
- de-noising before/after interference.

This produces **question-specific controls** rather than an omnibus leaderboard.

---

# 13. Metric hierarchy

No single headline metric carries the complete argument.

The evidence stack includes:
- packet reception count;
- successful transmission ratio;
- throughput;
- CSI amplitude/phase statistics;
- profile distances;
- spectrum correlation;
- learned-system accuracy;
- confusion matrices;
- de-noising distance ratios.

Those metrics correspond to distinct required properties:
- stealth;
- physical effectiveness;
- representation corruption;
- end-system impact;
- distinction from random interference.

The article validates the mechanism at multiple levels of the causal chain.

---

# 14. Figure inventory and rhetorical jobs

## Fig. 1 — IS-WARS attack overview

System/threat orientation.

Rhetorical job:
**make the security failure concrete before equations.**

It is not a complete implementation diagram.

## Fig. 2 — ratio of interfered versus clean signals

Four boxplot panels over interference level:
- mean CSI amplitudes;
- amplitude variance;
- mean CSI phases;
- phase variance.

Rhetorical job:
**empirically establish CTI's CSI perturbation while motivating stealth.**

## Fig. 3 — experimental settings

Two panels:
- room/floorplan;
- photograph of environment/hardware/human subject.

Rhetorical job:
**make the physical experiment credible and reproducible.**

## Fig. 4 — DWT coefficient distances

Gentle/vigorous activity profile comparisons.

Rhetorical job:
**show that attack changes feature geometry used by a profile-based recognizer.**

## Fig. 5 — Doppler spectrum of detected motions

Four 3-D spectrum panels:
- clean Motion 1;
- interfered Motion 1;
- clean Motion 2;
- interfered Motion 2.

Rhetorical job:
**provide intuitive evidence that interference moves one activity representation toward another.**

## Fig. 6 — invoked changes in profiles

Compares no attack, basic, advanced, and advanced-NLOS effects.

Rhetorical job:
**show that the advanced attack strengthens the mechanism and that NLOS changes but does not eliminate it.**

## Fig. 7 — effect on CLDNN-based system accuracy

Training accuracy, original test accuracy, attacked test accuracy over epochs.

Rhetorical job:
**translate signal/profile corruption into end-system ML failure.**

## Fig. 8 — confusion matrix

Separate matrices for gentle and vigorous activities.

Rhetorical job:
**expose class-specific failure structure hidden by aggregate accuracy.**

### Figure-system observation

The visual sequence follows a causal/evidentiary progression:

**threat model → physical perturbation → experiment setup → feature/profile corruption → stronger attack → learned-system failure → class-specific failure**

No aggregate chart merely redraws a table of the same numbers.

---

# 15. Table inventory and rhetorical jobs

## Table 1 — A Summary of Recognition Systems and Their Vulnerabilities

Columns:
- recognition-system category;
- representative works;
- used quantities/models;
- vulnerabilities.

Rhetorical job:
**compress the vulnerability argument across multiple sensing paradigms.**

This is especially relevant to DQNGuard: the table organizes *technical mechanism and vulnerability*, not publication history.

## Table 2 — Network Performance Under Different Levels of CTI

Rows:
- received packets;
- successful transmission ratio;
- throughput.

Columns:
multiple CTI levels plus clean.

Rhetorical job:
**show operational stealth / low disruption to normal communication while the attack remains active.**

## Table 3 — Performance Under Random ZigBee Interference

Conditions:
- clean;
- benign ZigBee;
- attacker;
- benign + attacker.

Metrics:
- successful transmission;
- activity-recognition accuracy.

Rhetorical job:
**separate adversarial effect from generic environmental interference.**

### Table-system observation

Each table exists because a matrix of exact values answers a distinct reviewer question efficiently.

---

# 16. Results progression

Evaluation proceeds from mechanism/constraint toward end effect:

1. evaluation settings and attacker constraints;
2. throughput analysis — does the attack remain operationally stealthy?
3. profile analysis — does it alter internal recognition evidence?
4. advanced attack — does the refinement improve attack power and survive NLOS?
5. real learned system — does the mechanism break a deployed-style classifier?
6. random-interference controls — is the effect specifically adversarial rather than generic noise?
7. de-noising analysis — do obvious mitigation steps recover the signal?

This is an **argument ladder**, not merely “main result, then ablations.”

---

# 17. Negative / failure-regime treatment

The paper reports weaker conditions:
- NLOS reduces advanced-attack effectiveness relative to LOS;
- vigorous activities are harder to attack than gentle activities;
- some profiles/classes remain more resistant;
- physical/network constraints limit interference injection.

These weaker cases are interpreted mechanistically instead of hidden.

---

# 18. Security / dependability argument

The article repeatedly connects each technical result to a security property:
- low throughput degradation supports stealth;
- profile corruption supports attack feasibility;
- CLDNN degradation supports end-system consequence;
- benign-interference controls support adversarial specificity;
- attacker-knowledge tiers define feasibility assumptions;
- potential defenses are organized around the system pipeline.

The security case is distributed across the manuscript rather than confined to Introduction/Discussion.

---

# 19. Limitations and deployment boundary

There is no large standalone Limitations section.

Boundaries appear through:
- attacker assumptions;
- basic versus advanced knowledge;
- room/environment specification;
- LOS/NLOS comparison;
- protocol/frequency assumptions;
- class-dependent vulnerability;
- defense discussion.

The claims stay tied to concrete conditions.

This is a useful model of **boundary-through-design/evaluation**, though later/current exemplars must determine whether newer TDSC practice favors an explicit limitations section.

---

# 20. Reproducibility

The article gives substantial experimental detail:
- device classes;
- room geometry;
- channels/frequencies;
- distances;
- sample durations;
- volunteer counts;
- learning system;
- train/test proportions.

It also references external source code for specific profile calculations.

It does not provide the modern public repository/data-release surface planned for DQNGuard.

Do not emulate that absence simply because this 2022 article was accepted.

---

# 21. Writing style

Notable properties:
- direct problem statements;
- section titles describe scientific jobs;
- attacker objectives are explicitly enumerated;
- equations are connected to concrete physical meaning;
- evaluation subsections are question-like without formal RQ labels;
- results repeatedly interpret why they matter for stealth/feasibility;
- Related Work is deferred until after the technical/security argument.

The prose is occasionally grammatically awkward and repetitive. Do not imitate sentence-level imperfections.

Editorial defect:
the Introduction roadmap says Section 7 is Related Work and Section 8 concludes, while the final article contains:
- Section 7 Potential Defenses;
- Section 8 Related Work;
- Section 9 Conclusion.

Do not emulate roadmap drift.

---

# 22. Conclusion landing

The conclusion is short.

It returns to:
- utility of wireless activity recognition;
- vulnerability to wireless attacks;
- the intelligent/stealthy attack mechanism;
- theoretical + experimental analysis;
- real-system feasibility.

It does not end with a long limitations list.

---

# 23. Do-emulate

Candidate practices for later synthesis:

1. Threat/system model before full mechanism.
2. Feasibility before algorithm.
3. Explicit attacker/objective constraints.
4. Evaluation as a causal ladder rather than a leaderboard.
5. Multiple levels of evidence from physical mechanism to end-system effect.
6. Operational cost/stealth metrics beside attack success.
7. Controls designed to answer specific alternative explanations.
8. Class-/condition-specific failure analysis.
9. Technical vulnerability table rather than historical bookkeeping table.
10. System overview figure early; experimental setup figure in evaluation.
11. Figure roles are nonredundant.
12. Security interpretation throughout the technical sections.
13. Short significance-oriented conclusion.

These remain exemplar-specific candidates only.

---

# 24. Do-not-transfer

1. Do not copy the exact section order automatically.
2. Do not infer that TDSC requires Related Work late.
3. Do not imitate sentence-level grammar/style problems.
4. Do not omit a modern reproducibility surface.
5. Do not use attack-specific metrics as DQNGuard metric templates.
6. Do not assume every DQNGuard mechanism needs a long physics derivation.
7. Do not reproduce the roadmap inconsistency.
8. Do not infer current 2026 page/format expectations from a 2022 article alone.
9. Do not turn every minor result into a figure.

---

# 25. Transferable heuristic candidates from this exemplar

These are **not final TDSC rules**.

### H-ISW-1 — Establish mechanism feasibility before optimizing it

When a proposed security mechanism depends on non-obvious physical/statistical behavior, show that dependency is real before presenting the algorithm.

### H-ISW-2 — Make attacker/information assumptions a first-class scientific object

The reader should know what the mechanism can observe and what it cannot.

For DQNGuard this maps naturally to true-unknown quarantine.

### H-ISW-3 — Build evaluation as a chain of reviewer questions

A strong evaluation may progress through:
- operating constraints;
- internal mechanism;
- system-level outcome;
- alternative explanations/controls;
- harder conditions;
- mitigation boundary.

### H-ISW-4 — Pair security benefit with operational footprint

IS-WARS interprets attack success beside throughput/stealth.

For DQNGuard, the closest analogue is unknown detection beside known rejection and evidence-retention cost.

### H-ISW-5 — Use tables to summarize technical structure, not manuscript history

Table 1 maps mechanisms to vulnerabilities.

A DQNGuard table should similarly answer a technical reader question rather than narrate paper lineage.

### H-ISW-6 — Let figures track the causal chain

Visual sequence should make the security argument easier to follow:
problem/system → mechanism evidence → experimental setup → internal effect → end-system effect → failure structure.

### H-ISW-7 — Report heterogeneous failure structure

Aggregate metrics are complemented by class/condition-specific results.

### H-ISW-8 — Reader independence can justify substantial inherited-system background

The paper gives enough CSI/CTI/recognition background to stand alone.

### H-ISW-9 — Related Work may be late when early system/threat grounding is more valuable

This remains a hypothesis until other exemplars confirm or reject it.

### H-ISW-10 — End on demonstrated significance

The final impression is the security consequence and demonstrated feasibility, not a limitations list.

---

# DQNGuard relevance questions

Without changing the manuscript yet, this exemplar raises these questions for later synthesis:

- Should DQNGuard's current Methodology be preceded by a more explicit **System / Open-World Security Model**?
- Should true-unknown quarantine be framed as an explicit information/security boundary?
- Should surrogate dependence receive a dedicated **feasibility/problem-characterization** section before geometry-adaptive selection?
- Should the 20-direction robustness matrix function like vulnerability characterization rather than simply RQ1?
- Could a technical table map candidate surrogate-selection signals to the failure modes they address, replacing the historical study-evolution Table I?
- Should DQNGuard evaluation become a causal robustness ladder rather than a four-RQ sequence?
- What is the DQNGuard analogue of IS-WARS's benign-interference control: which comparison rules out the simplest alternative explanation for geometry-adaptive gains?

These are questions, not decisions.

---

# Completed page-by-page visual audit — 2026-12-03

## Exact source identity

PDF SHA-256:
`7d8d0fd9b326cf3d13581ffa89525ca70df154e4cb5e785b632429fb2546f34f`

Mathpix Markdown SHA-256:
`6fa122c32758f2c2c04305a6b679d29e4da2a17d61e38015bc2ee04e386b0e81`

Verified published page count:
**14 pages**.

## Page-level visual pacing

- **p. 1:** title, abstract, and Introduction only. No hero figure or graphical abstract. The paper lets the security problem carry page-one framing.
- **p. 2:** Introduction closes and Preliminaries dominate; almost entirely prose.
- **p. 3:** Fig. 1 appears at the top-left as a compact attack overview while the System Overview / attacker objectives occupy the rest of the page; Feasibility Study begins on the same page.
- **pp. 4–5:** equation- and analysis-heavy feasibility pages. Table 1 enters only after the vulnerability argument has been developed.
- **pp. 6–7:** attack-design mathematics and Algorithm 1. Formal objects dominate; no decorative visualization.
- **p. 8:** Fig. 3 combines floorplan and real testbed photograph at the exact transition into Performance Evaluation; the figure authenticates the physical deployment before results.
- **p. 9:** Table 2 plus Figs. 4–5 create the first strongly evidence-dense page, combining operational stealth with feature/profile corruption.
- **p. 10:** Figs. 6–8 occupy substantial area and carry the argument from stronger attack conditions to learned-system accuracy and class-specific confusion.
- **p. 11:** Table 3 closes the main evaluation with the benign-interference control; Potential Defenses and Related Work begin immediately afterward.
- **p. 12:** Related Work dominates; Conclusion begins in the lower-right column.
- **p. 13:** references.
- **p. 14:** references and author biographies.

## Visual grammar

The article uses a sparse causal visual sequence:

**attack concept → physical feasibility → experimental credibility → internal representation corruption → stronger attack → end-system failure → class-specific failure → alternative-explanation control**

The figures are heterogeneous because the evidentiary jobs are heterogeneous:
- schematic;
- boxplots;
- floorplan/photo;
- feature-distance bars;
- Doppler surfaces;
- learned-system accuracy;
- confusion matrices.

The paper does **not** impose one chart type across every result.

## Float placement and density

The layout is conservative:
- figures are usually compact and embedded near the first paragraph that needs them;
- result pages become dense only after the mechanism and evaluation setup have been established;
- Table 2 is given a full-width top placement because exact network-performance values directly support stealth;
- the paper does not reserve large empty visual blocks or force one major float per page.

## Page-one lesson

IS-WARS provides another clear TDSC example with **no page-one hero figure**.

The first figure is delayed until p. 3, where a compact system/attack diagram becomes useful to the threat-model exposition.

Candidate transfer:
**use a hero or overview figure when it materially clarifies the technical object, not as a venue-format obligation.**

## DQNGuard visual-transfer candidate

For a signal/security article, the visual system should follow the causal security argument rather than merely enumerate metrics.

A DQNGuard analogue could be:

**open-world setting / information boundary → surrogate-dependence failure → selector mechanism → evaluation design → robustness improvement → residual failure / operating cost**

This remains provisional until exemplar synthesis.

