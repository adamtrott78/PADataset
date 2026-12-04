# CW-04 — Alert Alchemy: SOC Workflows and Decisions in the Management of NIDS Rules

## Status

**COMPLETE — SOURCE, WRITING/COMPOSITION, AND 15/15 PAGE VISUAL AUDIT COMPLETE**

Stream:
**Composition / writing exemplar**

Primary role:
**operational-security argument and discussion exemplar**

Selection signal:
**ACM CCS 2023 Distinguished Paper Award** (selection signal from the methodology candidate set only; writing/composition independently evaluated below).

Important boundary:
this is a conference-paper craft exemplar. Its operational-security argument, qualitative evidence handling, and Discussion/Recommendations craft are useful, but its section order and conference formatting do **not** override the separate TDSC technical heuristic system.

---

# 1. Bibliographic identity

**Title:** Alert Alchemy: SOC Workflows and Decisions in the Management of NIDS Rules

**Authors:** Mathew Vermeer, Natalia Kadenko, Michel van Eeten, Carlos Gañán, Simon Parkin

**Venue:** ACM SIGSAC Conference on Computer and Communications Security (CCS 2023)

**Published length:** 15 formatted PDF pages including references and appendices.

**DOI:** 10.1145/3576915.3616581

The PDF metadata identifies the work as a security/usability paper centered on SOCs, NIDS rules, human factors, and interviews.

---

# 2. Exact source provenance

Exact source identities used from the transferred exemplar corpus:

- PDF SHA-256:
  `9ecb02038c1420606df5c6798fa9f921f1805e29cbdb14c0f18db0f08d3800dc`
- Mathpix Markdown SHA-256:
  `9ea5cad7bf44c4476fb5f55de5fc3f2b608b96843a175375ff078880b77b71a6`
- PDF page count: 15
- exact PDF rendered locally at 200 DPI: 15 PNG pages
- every rendered PNG page visually inspected individually: 15/15
- Mathpix hierarchy, interview methodology, figures, tables, Results, Discussion, Recommendations, Conclusion, and appendices cross-checked against the PDF

The exact PDF reports 15 pages and matches the title/authors/CCS 2023 metadata.

---

# 3. Why this is a writing/composition exemplar

Alert Alchemy has a different communication problem from vCNN, VeriFi, and Invisible Finger.

It is not proving a theorem, presenting a new detector, or demonstrating a physical attack.

It must turn **qualitative practitioner evidence** into a credible security argument about:

- how NIDS rules are created and managed;
- how organizations judge rule quality;
- why false positives dominate practical decision-making;
- how coverage, specificity, workload, and resource limits interact;
- why commercial rulesets can impose negative externalities;
- how expertise and tacit knowledge enter rule decisions;
- why many proposed ML/SOC improvements treat symptoms rather than upstream causes;
- what concrete organizational changes follow from the evidence.

The strongest craft is therefore:

**operational interpretation without pretending there is one universal optimum.**

The paper repeatedly shows that:
- a metric's practical importance depends on organizational role;
- the same false-positive behavior means different things in NIDS versus NIPS settings;
- more rules or more coverage can make security worse by overwhelming analysts;
- automation is not automatically the missing solution;
- practitioner workflows are already locally optimized to constraints;
- recommendations require caveats and feedback loops rather than one-size-fits-all prescriptions.

This is unusually relevant to DQNGuard's eventual Discussion, where Known rejection, residual failure, and deployment meaning must be interpreted without inventing unsupported universal costs.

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
| Opening compression | 5 | The Introduction quickly establishes alert fatigue, the dominance of end-of-pipe ML approaches, the upstream rule-generation gap, three research questions, sample, main findings, and contributions. |
| Problem funnel | 5 | Alert overload → end-of-pipe automation → alert-flow source → rule quality → organizational rule-management knowledge gap. |
| Contribution visibility | 5 | Study object, contextual trade-offs, external-rule negative externality, missing feedback loops, and concrete recommendations are separately visible. |
| Threat/information boundary clarity | 3 | Not an adversarial-mechanism paper; study population, confidentiality, role boundaries, and interview evidence boundaries are explicit instead. |
| Section architecture | 5 | Background → methodology → theme-structured Results → interpretive Discussion → Recommendations → Conclusion. |
| Paragraph function | 5 | Results paragraphs usually perform one job: present a theme, quote evidence, explain a trade-off, or compare organizational contexts. |
| Transitions | 5 | Section openings repeatedly explain why the next layer moves from raw practice to interpretation or recommendation. |
| Terminology discipline | 5 | rule, ruleset, alert, alarm, NIDS/NIPS, SOC, specificity, false positives, coverage, feedback loop remain stable and are explicitly disambiguated. |
| Equation staging | N/A | No mathematical mechanism; methodological/operational definitions replace equations. |
| Figure rhetoric | 5 | Only two figures, both explanatory: actual rule anatomy and organizational NIDS/NIPS pipeline. No decorative plotting. |
| Table rhetoric | 5 | Participant table makes sample auditable; rule-quality criteria table compresses frequency/consensus into one surface. |
| Results ladder | 5 | workflow → rule evaluation → ruleset evaluation → collaboration → improvement points → Discussion trade-offs → Recommendations. |
| Negative-result handling | 5 | No consensus on a single critical improvement; automation rarely requested; false negatives are often not top operational concern; more coverage/resources are not always better. |
| Cost coupling | 5 | detection benefit is repeatedly coupled with false positives, analyst workload, resource intensity, business continuity, rule volume, threat severity, and coverage. |
| Discussion quality | 5 | The strongest part of the paper: findings are converted into trade-offs, organizational meaning, wider implications, and bounded recommendations. |
| Limitations boundary | 4 | Methodological/sample boundaries are explicit through recruitment, role mix, confidentiality, contextual dependence, and the absence of universal recommendations; no standalone Limitations heading. |
| Conclusion landing | 5 | Returns to the root-cause framing and closes on improving earlier stages rather than adding downstream filters. |
| Sentence-level economy | 4 | Prose is direct and concrete; participant quotes lengthen Results but generally earn their space. Some repetition and long sentences remain. |
| Visual pacing | 5 | Prose-led opening → two explanatory visuals/tables → long quote-rich Results → prose-dominant Discussion/Recommendations → appendices. |
| Reviewer navigability | 5 | Research questions, methodology, thematic Results, trade-offs, recommendations, and raw interview protocol/sample rules are easy to locate. |

**Overall craft assessment:** **exceptional operational-security Discussion and qualitative-evidence exemplar; strong model for interpreting metrics and trade-offs in organizational context.**

---

# 5. Opening compression and problem funnel

The Introduction performs a sharp reframing.

## Job 1 — start from a known operational pain

SOC analysts face a deluge of mostly false-positive alerts.

Alert fatigue and burnout are already well known.

## Job 2 — summarize the dominant solution direction

Much academic work attacks this problem using:
- automation;
- ML;
- alert prioritization;
- false-positive classification;
- human-centered alarm design.

## Job 3 — identify the shared assumption

These are described as **“end-of-pipe”** approaches.

They accept the alert stream as given and try to make it manageable downstream.

## Job 4 — invert the question

The paper asks:
**Where do the alerts come from?**

Answer:
they are generated by rules/signatures upstream.

This creates the central conceptual pivot.

## Job 5 — expose the knowledge gap

Rule-based detection remains widespread despite repeated predictions of its demise.

Yet the field knows relatively little about:
- how rules are created;
- how rule quality is judged;
- how rulesets are managed;
- how practitioners balance competing criteria.

## Job 6 — freeze the study questions

The paper states three explicit questions:

1. What does organizational ruleset management look like?
2. What factors and success criteria govern rule/ruleset management and evaluation?
3. How can practitioners improve rule management and incident-monitoring workflows?

## Job 7 — preview the empirical answer before contribution bullets

The Introduction gives the sample:
17 professionals across MSSPs/government/other organizations.

It then previews:
- production deployment as the real quality test;
- alert count and false positives as dominant criteria;
- analyst workload as a major practical objective;
- delicate organizational equilibrium;
- lack of one universal improvement;
- little practitioner interest in replacing rules with ML/anomaly detection.

### Craft lesson

The Introduction does not hide the interesting result until Section 4.

It gives enough of the empirical answer to establish:
**why this study changes how the reader should conceptualize the problem.**

---

# 6. Root-cause reframing as writing craft

The strongest rhetorical device is the upstream/downstream contrast.

Prior direction:
**low-quality alerts → filter/prioritize downstream.**

Alert Alchemy:
**low-quality rules → improve the source of alert quality upstream.**

The paper repeatedly returns to:
- “end-of-pipe” versus source;
- symptom versus cause;
- downstream automation versus rule creation/evaluation.

### Why this works

The framing is:
- simple enough to remember;
- directly tied to workflow architecture;
- supported by interview evidence;
- carried consistently into Recommendations and Conclusion.

### Transfer candidate for DQNGuard

A strong paper can gain clarity by identifying **where in the decision pipeline the failure originates**, rather than merely improving the final metric.

For DQNGuard, the analogous principle may be:
do not treat poor open-world behavior only as a threshold/output problem if the evidence shows surrogate selection is an upstream source of dependence.

This remains a craft candidate, not final wording.

---

# 7. Research questions and Results mapping

The Introduction's questions are broad rather than one-to-one subsection titles.

The methodology's thematic analysis yields five Results themes:

1. organization services and workflow;
2. rule evaluation;
3. ruleset evaluation;
4. collaboration;
5. desired improvement points.

This works because the themes are **empirically derived** from the interview coding process rather than forced into the Introduction's wording.

### Craft lesson

RQ-to-Results mapping can be:
- direct, as in VeriFi;
or
- mediated by an empirical coding structure, as here.

The requirement is that the reader can still see how the evidence answers the promised questions.

---

# 8. Terminology discipline

The paper explicitly distinguishes **alert** from **alarm**.

It states that:
- “alert” means notification generated by NIDS/NIPS rules;
- “alarm” is a term used by related literature for SIEM/event-management outputs produced by correlating alerts.

This is a small but exemplary writing move.

### Why it matters

The paper discusses:
- NIDS;
- NIPS;
- SIEM;
- rules;
- rulesets;
- alerts;
- alarms;
- SOC analysts;
- rule developers.

Without explicit terminology control, the operational pipeline would become ambiguous.

### Transfer candidate

DQNGuard should similarly freeze publication-facing meanings for:
- known behavior;
- true unknown;
- target unknown;
- surrogate unknown;
- candidate surrogate;
- selection;
- calibration;
- rejection;
- information quarantine.

---

# 9. Figure rhetoric

Alert Alchemy uses only **two figures**.

## Fig. 1 — annotated NIDS rule

Shows:
- protocol;
- origin/destination networks;
- alert message;
- detection options;
- documentation.

Rhetorical job:
**make the practitioner object concrete before discussing what makes it high quality.**

This is an excellent choice because many security readers know NIDS conceptually but may not think in terms of rule-maintenance details.

## Fig. 2 — simplified NIDS/NIPS operational pipeline

Shows:
- threat-intelligence/data sources;
- in-house rules;
- commercial rules;
- NIDS/NIPS;
- alerts;
- SIEM;
- analyst decision.

Rhetorical job:
**locate rule development upstream of alert triage and make the paper's root-cause framing visible.**

### Visual-system lesson

The paper uses figures only for:
1. the object being managed;
2. the process in which that object creates downstream consequences.

There are no result charts because the empirical evidence is qualitative and theme-based.

---

# 10. Table rhetoric

Two main tables perform different audit functions.

## Table 1 — participant overview

Columns include:
- participant ID;
- organization;
- sector;
- role;
- experience.

Rhetorical job:
**make the qualitative sample auditable and show role/sector heterogeneity.**

## Table 2 — criteria used to determine rule quality

Organizes:
- rule-design criteria;
- rule-performance criteria;
- ruleset-evaluation criteria;
- participant counts;
- percentages.

Examples:
- specificity: 17/17;
- number of alerts: 17/17;
- false positives: 16/17;
- ruleset volume/resource intensity: 17/17;
- legacy rules: 17/17;
- coverage: 15/17.

Rhetorical job:
**compress qualitative consensus into an auditable quantitative summary without pretending the study is a statistical prevalence survey.**

### Craft lesson

A qualitative paper can use counts/tables to orient the reader while still preserving the contextual nuance in prose/quotes.

---

# 11. Methodology writing

Section 3 is concise and trust-building.

It explicitly covers:

- overarching study question;
- interview information targets;
- pilot interviews;
- recruitment;
- snowball sampling;
- recruitment difficulty;
- participant role skew toward senior professionals;
- ethics/data handling;
- thematic analysis;
- multiple coders;
- codebook review;
- reverse-identification checks;
- five emergent themes.

### Strength

The paper states a real sampling weakness:
later participants skewed more senior because analysts were difficult to recruit given workload/time constraints.

It does not disguise the sample as perfectly balanced.

### Transfer craft lesson

Methodological limitations should be disclosed **where they affect how evidence should be interpreted**, not only at the end.

---

# 12. Quote-evidence cadence

The Results use participant quotes heavily, but not randomly.

A recurring paragraph structure is:

1. state a thematic finding;
2. explain its operational meaning;
3. insert one or more quotes;
4. compare organizations/roles;
5. interpret why differences occur.

Example:
rule specificity is desirable because it reduces false positives, but excessive specificity can reduce coverage.

The paper then gives practitioner language describing the balancing act.

### Why quotes work

The quotes:
- preserve practitioner reasoning;
- show concrete organizational consequences;
- make trade-offs legible;
- prevent the authors from turning contextual judgments into universal claims.

### Do-not-transfer warning

DQNGuard should not imitate quote-heavy prose.
The transferable pattern is:
**claim → evidence → contextual interpretation.**

---

# 13. Context-dependent metrics

One of the paper's strongest contributions is showing that the same metric has different practical meaning depending on context.

## False positives

For NIDS:
- burden analysts;
- create alert fatigue;
- consume attention.

For NIPS:
- can cause legitimate traffic to be dropped;
- directly threaten business continuity.

## False negatives

Only a few participants name false negatives as their main concern.

The paper does not treat this as proof that false negatives are unimportant.

It interprets the result through role:
- incident-response staff may experience false negatives directly;
- SOC operations staff experience alert burden continuously.

## Coverage

More coverage is not always better.

Organizations optimize:
- broad/global threat coverage;
or
- environment-specific coverage.

More rules can add processing cost or analyst burden without improving meaningful security.

### Craft heuristic

Do not interpret a security metric independently of:
- actor;
- workflow;
- decision authority;
- deployment mode;
- threat severity;
- resource constraint.

This is one of the most valuable writing lessons for DQNGuard.

---

# 14. Negative and non-intuitive findings

Alert Alchemy is particularly good at refusing simplistic conclusions.

## No common critical improvement

Participants do not converge on a single urgent process problem.

This is interpreted as evidence that workflows are highly context-dependent and locally optimized.

## More resources may not improve the outcome

SOC teams operate in a delicate equilibrium.

Additional technology/resources may disrupt an already calibrated process.

## Automation is not the dominant practitioner recommendation

Only limited support appears for more automation.

The authors do not force the field's ML enthusiasm onto participant evidence.

## Signature/rule-based systems remain relevant

Despite repeated predictions that rule-based NIDS would disappear, practitioners still rely heavily on them.

## False-positive reduction is not a cure-all

High-severity/novel threats may justify more noise.

Specificity can reduce false positives but also reduce coverage.

### Craft lesson

Strong operational-security writing should be willing to report:
**“the obvious improvement is not universally an improvement.”**

---

# 15. Results progression

The Results follow the operational decision process.

## 4.1 — Organization services and workflow

Establish:
- onboarding;
- external vs. in-house rules;
- NIDS vs. NIPS;
- local operating constraints.

Question:
**What environment are rule decisions made inside?**

## 4.2 — Rule evaluation

Establish:
- rule design;
- specificity;
- syntax/structure;
- blocklists;
- alert volume;
- false positives;
- false negatives;
- resource intensity.

Question:
**What makes one rule good or bad in practice?**

## 4.3 — Ruleset evaluation

Establish:
- coverage;
- legacy rules;
- ruleset volume;
- resource intensity.

Question:
**How do individual-rule criteria scale into a whole detection portfolio?**

## 4.4 — Collaboration

Establish:
- client feedback;
- peer review;
- tacit knowledge;
- external expertise.

Question:
**How are decisions actually made and checked?**

## 4.5 — Improvement points

Establish:
- documentation;
- client feedback;
- deployment/testing flow;
- integrity checks;
- limited automation interest;
- no universal pain point.

Question:
**What do practitioners themselves want improved?**

### Craft lesson

The Results progression moves:
**environment → object quality → portfolio quality → human decision process → improvement priorities.**

That is a coherent operational ladder.

---

# 16. Discussion architecture

Section 5 is the craft centerpiece.

The Discussion does not summarize each Result subsection mechanically.

It reorganizes the findings around broader implications.

## Opening Discussion paragraph

Reasserts:
many rule factors are continuously weighed against each other.

Then contrasts:
- prior conceptual/high-level optimization;
with
- empirical lower-level rule-management evidence.

Rhetorical job:
**restate the paper's contribution at a higher level of abstraction.**

## 5.1 — Creating quality rules and rulesets

The paper identifies three central factors:

1. specificity;
2. alerts / false positives;
3. coverage.

It then explains how they interact.

The point is **not** to maximize all three.

The point is:
organizations find a context-specific balance.

## 5.1.1 — Internal and external feedback loops

Moves from static quality factors to learning/adaptation.

Rule quality depends on:
- real traffic;
- true/false-positive feedback;
- analyst intuition;
- threat intelligence;
- horizon scanning.

It also identifies a missing feedback loop:
false negatives/breaches rarely feed back into detection because they are precisely what may remain unseen.

This is a subtle and high-value observation.

## 5.1.2 — External rulesets

Interprets commercial rulesets as a negative externality:
vendors provide broad coverage, while customers bear the cost of noise and fine-tuning.

## 5.1.3 — Intrusion detection vs. prevention

Shows the deployment mode changes what “quality” means.

False positives have higher direct consequence under NIPS because traffic can be dropped.

## 5.2 — Wider implications

The paper explicitly challenges:
- assumptions that SOCs simply need more resources;
- claims that rule-based NIDS is obsolete;
- claims that ML is the obvious replacement.

It distinguishes practitioner reality from common academic framing.

## 5.3 — Recommendations

Turns findings into three recommendation families:
- rule specificity / false-positive reduction;
- stronger feedback loops;
- documentation of intuition / tacit knowledge.

### Craft lesson

The Discussion moves through:
**finding → interaction/trade-off → organizational meaning → broader field implication → recommendation.**

This is exemplary.

---

# 17. Recommendation writing with caveats

The recommendations are not written as universal prescriptions.

## Rule specificity

Recommendation:
make rules more targeted/specific.

Immediate caveats:
- threat severity can justify noise;
- specificity can reduce coverage;
- generic rules can be useful for broad malware families;
- not every false positive should be engineered away.

## Feedback loops

Recommendation:
increase feedback from testing/detection back into rule development.

Caveats:
- writing exceptions for every corner case is too costly;
- no magic rule works everywhere;
- feedback can also come from broader threat-community discovery.

## Tacit knowledge

Recommendation:
document experience and improve collaboration:
- playbooks;
- pair-style development;
- four-eyes review;
- peer review.

Rationale:
quality currently depends heavily on analyst intuition/experience.

### Craft heuristic

Recommendations are stronger when each includes:
- what to do;
- why the evidence supports it;
- where it stops;
- what trade-off it creates.

---

# 18. Cost coupling and operational meaning

This paper is an outstanding exemplar for **operational cost coupling**.

Security quality is repeatedly interpreted through:

- analyst workload;
- number of alerts;
- false-positive burden;
- true-positive rarity;
- false-negative invisibility;
- rule specificity;
- threat coverage;
- ruleset size;
- sensor/backend resource cost;
- analyst expertise;
- client expectations;
- business continuity;
- threat severity.

The paper resists a single scalar notion of “better security.”

### DQNGuard transfer

Known rejection should be discussed as an operational cost to legitimate known behavior.

But, following Alert Alchemy, the paper should avoid claiming one universal acceptable burden unless the evidence actually defines one.

The right question is:
**what trade-off does the metric represent, and what deployment assumptions make that trade-off important?**

---

# 19. Discussion quality versus Results quality

The paper shows a useful separation.

## Results

Mostly:
- participant evidence;
- organizational examples;
- quotes;
- empirical themes.

## Discussion

Mostly:
- cross-theme interactions;
- theory/previous-work comparison;
- structural interpretation;
- policy/process implications;
- recommendations.

The paper does not overload Results with field-level claims that belong in Discussion.

### Transfer candidate

For DQNGuard:
Results should answer the evidence questions.
Discussion should explain:
- what those results mean for deployment;
- what Known rejection costs;
- what true-unknown quarantine protects;
- what residual target-surrogate dependence remains;
- what operational assumptions remain.

---

# 20. Limitation and boundary handling

There is no standalone Limitations section.

However, boundaries are visible through the methodology and interpretation.

## Sample/recruitment boundary

- 17 participants;
- nine organizations;
- five sectors;
- senior-professional skew after recruitment difficulty;
- confidentiality limits organization detail.

## Context dependence

The authors repeatedly reject universal conclusions:
- different SOCs optimize different criteria;
- NIDS versus NIPS changes quality priorities;
- threat severity changes tolerance for false positives;
- environment-specific coverage may be better than broad coverage.

## Measurement boundary

False negatives can remain invisible.

Rule quality is often judged through observable alerts/false positives because true detection completeness cannot be known continuously.

## Recommendation boundary

The recommendations are explicitly preliminary and conditional.

### Craft judgment

This is strong **distributed boundary setting**.

For DQNGuard, a more explicit Limitations section may still be preferable because the scientific boundary is technically complex.

---

# 21. Conclusion landing

The Conclusion is strong and concise.

It returns to:

- rule specificity;
- alert volume;
- false positives;
- organizational calibration;
- limitations of downstream noise filtering;
- concrete upstream recommendations;
- root cause rather than symptom.

The final substantive sentence states that the proposed path aims to:
**address a root cause of potential SOC ineffectiveness while leveraging current resources and technologies.**

### Strength

The conclusion lands on the paper's central reframing.

It does not end with a generic future-work list.

This is a stronger conclusion model than several earlier craft exemplars.

---

# 22. Sentence-level economy

Alert Alchemy is generally readable but not minimalist.

Strengths:
- operational nouns;
- strong signposting;
- quotes preserve practitioner language;
- paragraph topics are explicit;
- limited jargon;
- concrete trade-offs.

Weaknesses:
- some long paragraphs;
- repeated explanation of false positives/noise;
- lengthy quotations;
- occasional awkward phrasing;
- some discussion claims could be compressed.

### Transfer judgment

The paper is a stronger model for:
**paragraph-level argument structure and Discussion reasoning**
than for sentence-level brevity.

---

# 23. Visual pacing

The 15-page paper has a distinctive low-visual, text-led rhythm.

## p. 1

Title, abstract, Introduction.

No figure.

Alert fatigue and end-of-pipe automation are established.

## p. 2

Introduction continues.

Research questions, study sample, high-level findings, contribution bullets.

Background begins at the bottom.

No major visual.

## p. 3

Fig. 1 occupies the upper-left:
annotated example NIDS rule.

Background/Related Work fill the rest.

The first visual teaches the object being managed.

## p. 4

Methodology page:
- study design;
- recruitment;
- ethics;
- thematic analysis;
- Results begins at lower-right.

No figure/table.

The paper slows down to establish qualitative evidence credibility.

## p. 5

Table 1 spans the top:
participant sample.

Fig. 2 sits mid-left:
simplified NIDS/NIPS pipeline.

Results 4.1 begins.

This page transitions:
**who was interviewed + what process are they describing → empirical workflow findings.**

## p. 6

Table 2 occupies the upper-right:
rule-quality criteria.

Results transition from organization workflow into rule evaluation.

The table gives the reader a consensus map before several dense pages of qualitative detail.

## pp. 7–9

Almost entirely prose and participant quotes.

Topics:
- specificity;
- syntax;
- alert flood;
- false positives;
- false negatives;
- coverage;
- legacy rules;
- collaboration;
- improvement points.

This is a deliberate evidence-density block.

## p. 10

Results finish at upper-left.

Discussion starts lower-left and dominates the right.

The paper moves from raw themes into cross-theme interpretation.

## pp. 11–12

Discussion-only, prose-dominant.

Trade-offs, feedback loops, external rulesets, NIDS/NIPS distinctions, wider implications, recommendations.

No visual interruption.

This is an interpretive slowdown/abstraction phase.

## p. 13

Recommendations finish left.

Conclusion lower-left.
Acknowledgments/references begin right.

The scientific argument ends before references.

## p. 14

References left.
Appendix 1 and Appendix 2 begin right.

## p. 15

Interview questions and three sample rules.

No main-paper scientific argument.

### Visual-pacing lesson

A high-quality security paper does not require visual density.

For qualitative/operational evidence, **long prose blocks can be appropriate when the reader needs contextual interpretation rather than spatial comparison.**

---

# 24. Caption design

Captions are unusually explanatory.

Fig. 1's caption explains:
- what parts of the rule mean;
- where purpose/background are documented;
- which block performs detection.

Fig. 2's caption explains:
- rule sources;
- NIDS/NIPS;
- alerts;
- SIEM;
- analyst decisions;
- data sources used for in-house rules.

### Craft heuristic

When a figure teaches a workflow/object unfamiliar to part of the audience, the caption should perform part of the explanation rather than simply repeat the title.

---

# 25. Reviewer-question map

A skeptical reviewer can navigate the paper as follows.

1. **Why is alert fatigue not enough of a framing?**
   - Introduction.

2. **What is the proposed alternative framing?**
   - Introduction's end-of-pipe versus source-of-alerts argument.

3. **What exactly is a rule/ruleset and where does it sit?**
   - Section 2 / Fig. 1 / Fig. 2.

4. **Who was interviewed and how credible is the qualitative method?**
   - Section 3 / Table 1.

5. **What makes a rule good or bad?**
   - Section 4.2 / Table 2.

6. **What makes a ruleset good or bad?**
   - Section 4.3.

7. **How are decisions checked and knowledge shared?**
   - Section 4.4.

8. **What improvements do practitioners actually request?**
   - Section 4.5.

9. **What are the central trade-offs?**
   - Section 5.1.

10. **How do feedback loops and external rules change interpretation?**
    - Sections 5.1.1–5.1.3.

11. **What do these findings imply for claims that SOCs need more automation/resources?**
    - Section 5.2.

12. **What should organizations actually do?**
    - Section 5.3.

13. **Can the study's raw interview instrument be audited?**
    - Appendices 1–3.

This is excellent reviewer navigability.

---

# 26. DO EMULATE

1. **Reframe a familiar problem by locating its upstream cause in the system/process.**
2. **Use one memorable pipeline distinction consistently from Introduction through Conclusion.**
3. **State research questions after the reader understands the practical gap.**
4. **Preview meaningful empirical findings in the Introduction rather than hiding all interpretation until Results.**
5. **Freeze terminology when closely related operational objects could be confused.**
6. **Use a visual of the actual practitioner/system object before discussing its quality dimensions.**
7. **Use workflow diagrams to locate where the claimed problem enters the system.**
8. **Disclose methodological sampling/recruitment weaknesses where they arise.**
9. **Use qualitative quotes as evidence, then interpret them rather than letting them stand alone.**
10. **Compare the same metric across different organizational roles/deployment modes before claiming universal meaning.**
11. **Treat negative/non-consensus findings as evidence rather than failed hypotheses.**
12. **Explain why a locally optimized workflow may resist an apparently obvious technology intervention.**
13. **Separate raw empirical Results from cross-theme Discussion.**
14. **Use Discussion to surface interactions/trade-offs rather than summarize subsections.**
15. **Convert findings into recommendations only after identifying trade-offs and exceptions.**
16. **Write recommendations with built-in scope conditions.**
17. **Translate technical metrics into workload/business/security consequences without inventing unsupported universal thresholds.**
18. **End on the central conceptual reframing/significance, not a limitations or future-work dump.**
19. **Use appendices to expose the full qualitative instrument/sample objects for auditability.**
20. **Allow prose-dominant pages when context is the evidence.**

---

# 27. DO NOT EMULATE

1. Do not copy conference section order into TDSC.
2. Do not copy interview-heavy evidence style into a quantitative DQNGuard paper.
3. Do not overuse long quotations or long paragraphs.
4. Do not treat practitioner preference as ground truth about security effectiveness.
5. Do not generalize from organizational context beyond the data.
6. Do not claim “fewer false positives is always better.”
7. Do not claim “more coverage is always better.”
8. Do not assume automation/ML is inherently the correct improvement.
9. Do not convert qualitative frequency counts into population prevalence claims.
10. Do not use Alert Alchemy's distributed limitation style as reason to omit a clear DQNGuard limitations boundary if one is needed.
11. Do not invent operational cost conversions for DQNGuard that were not measured.
12. Do not replace mechanism evidence with workflow anecdotes.
13. Do not let a memorable “root cause” framing oversimplify the actual scientific evidence.
14. Do not transfer CCS page/layout conventions into TDSC.

---

# 28. Provisional writing/composition heuristic candidates

These remain provisional until the writing/composition exemplar stream is mature.

### CW-H46 — Operational metrics need actor and workflow context

A false positive has different consequences for an NIDS analyst queue versus an NIPS blocking legitimate traffic.

### CW-H47 — Upstream-versus-downstream reframing can make a mature problem newly legible

Alert Alchemy's “end-of-pipe” versus rule-source distinction organizes the entire paper.

### CW-H48 — Qualitative Results and Discussion should perform different jobs

Results establish what practitioners report.
Discussion interprets cross-theme trade-offs and implications.

### CW-H49 — Non-consensus can be a substantive finding

The absence of one common desired improvement supports the conclusion that SOC processes are locally calibrated and context-dependent.

### CW-H50 — Recommendations should carry their own exceptions

Specificity is recommended, but not as a universal rule because coverage and threat severity create countervailing costs.

### CW-H51 — Security/process trade-offs should be described as coupled variables, not isolated objectives

Specificity, false positives, alerts, coverage, ruleset size, and analyst workload move together.

### CW-H52 — A metric's practical meaning can change with deployment mode

NIDS versus NIPS changes the cost of false positives.

### CW-H53 — Negative evidence can challenge the field's default solution narrative

Practitioners did not generally ask for more automation or ML replacement.

### CW-H54 — Explain why observed preferences arise from organizational role

Incident-response personnel and SOC operations staff experience different consequences from false negatives/false positives.

### CW-H55 — Practitioner/process papers benefit from an actual-object visual

The annotated rule grounds later discussion of rule quality.

### CW-H56 — A workflow figure can make the location of a root cause obvious

The rules → NIDS/NIPS → alerts → SIEM → analyst pipeline makes upstream rule quality visible.

### CW-H57 — Counts can orient qualitative evidence without replacing context

Table 2 summarizes consensus; prose/quotes explain why criteria matter differently.

### CW-H58 — Discussion can be organized around interactions rather than Results headings

Specificity, alert burden, coverage, feedback loops, external rulesets, and deployment mode cross-cut the Results taxonomy.

### CW-H59 — Operational recommendations are strongest when they leverage existing workflow rather than assuming wholesale replacement

The paper proposes better rules, feedback, documentation, and collaboration before new technology.

### CW-H60 — A strong conclusion can return to the paper's conceptual inversion

The paper closes on “root cause rather than symptom.”

---

# 29. Specific transfer candidates for DQNGuard

These remain craft candidates, not final manuscript architecture.

## 29.1 Interpret Known rejection operationally, but not universally

Alert Alchemy strongly supports explaining a cost metric through its deployment consequence.

For DQNGuard:
Known rejection represents legitimate known preliminary-action evidence that is refused/misclassified by the open-world mechanism.

The paper should state this meaning clearly.

It should **not** invent a universal acceptable rejection cost unless the study supports one.

## 29.2 Explain trade-offs as coupled

Potential DQNGuard coupled variables include:
- Unknown F1;
- Known rejection;
- OSR macro-F1;
- surrogate identity;
- selector behavior;
- residual regret/failure.

The paper should avoid writing as if any one of these can be maximized independently.

## 29.3 Do not treat target-blind selection as “more automation”

The contribution should be framed as solving a specific upstream dependability problem:
surrogate identity materially changes the operating point, and true unknowns cannot be used to select the favorable surrogate.

This is closer to Alert Alchemy's root-cause logic than to “add another model after the output.”

## 29.4 Discussion should make context visible

Possible later questions:
- What does Known rejection mean for legitimate behaviors?
- Why might different deployments tolerate different operating points?
- Which difficult target-surrogate directions remain?
- What assumptions about candidate surrogates are required?
- What would change if the protocol/action corpus differs?

Only evidence-supported claims should be made.

## 29.5 Recommendation/implication style

If DQNGuard offers deployment implications, they should follow Alert Alchemy's pattern:

**finding → practical implication → trade-off/caveat → boundary.**

Do not write generic advice such as “deploy adaptive selection in all RF systems.”

---

# 30. Comparison with CW-01, CW-02, and CW-03

The four completed craft exemplars now cover different communication modes.

## CW-01 vCNN

Strongest at:
- technical bottleneck funnel;
- Main Idea before prerequisites;
- formal proof versus experiment separation;
- dense technical reviewer navigation.

## CW-02 VeriFi

Strongest at:
- explicit question-to-evidence contract;
- taxonomy compression;
- negative-result structure;
- cost/security coupling;
- explicit Limitations.

## CW-03 Invisible Finger

Strongest at:
- physical mechanism → exploit causal chain;
- operational threat model;
- monotonic realism ladder;
- practical obstacle decomposition;
- mechanism-based failure interpretation.

## CW-04 Alert Alchemy

Strongest at:
- operational root-cause reframing;
- qualitative evidence → trade-off interpretation;
- actor/deployment-dependent metric meaning;
- cross-theme Discussion;
- recommendations with exceptions;
- root-cause conclusion landing.

## Shared convergence

All four:
- establish why the problem matters before detailing the method/evidence;
- use a small number of stable organizing questions/objects;
- make reviewer navigation explicit;
- surface unfavorable or nontrivial evidence;
- connect technical outputs to consequences;
- avoid treating one headline metric as sufficient.

---

# 31. Final craft verdict

**Why retain Alert Alchemy:**  
It is an exceptional model for operational-security reasoning. Its strongest craft is turning qualitative evidence into coupled trade-offs, resisting one-size-fits-all claims, interpreting metrics through organizational/deployment context, and converting findings into recommendations that include their own exceptions.

**What not to overlearn:**  
Its interview-heavy prose, conference organization, long quotations, and distributed limitations are not direct templates for a quantitative TDSC article.

**Best DQNGuard lesson:**  
A metric becomes meaningful only when the paper explains what decision/process it changes, what cost it represents, and which assumptions make that cost matter. Strong Discussion writing interprets those trade-offs without pretending there is one universal operating optimum.

---

# 32. Verification manifest

- exact CCS PDF: verified
- DOI: verified
- PDF SHA-256: `9ecb02038c1420606df5c6798fa9f921f1805e29cbdb14c0f18db0f08d3800dc`
- Mathpix Markdown SHA-256: `9ea5cad7bf44c4476fb5f55de5fc3f2b608b96843a175375ff078880b77b71a6`
- PDF page count: 15
- exact PDF rendered locally at 200 DPI: verified
- every rendered page visually inspected individually: 15/15
- Introduction/RQs/contributions: verified
- Background/Related Work: verified
- Methodology: verified
- participant/recruitment/ethics/thematic-analysis details: verified
- Figure 1: verified
- Figure 2: verified
- Table 1: verified
- Table 2: verified
- Results themes 4.1–4.5: verified
- Discussion 5.1–5.3: verified
- recommendations: verified
- Conclusion: verified
- Appendices 1–3: verified
- all 20 composition/writing protocol dimensions scored

**CW-04 completion gate: PASS.**
