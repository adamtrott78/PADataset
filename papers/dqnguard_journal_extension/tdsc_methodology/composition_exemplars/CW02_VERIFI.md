# CW-02 — VeriFi: Towards Verifiable Federated Unlearning

## Status

**COMPLETE — SOURCE, WRITING/COMPOSITION, AND 17/17 PAGE VISUAL AUDIT COMPLETE**

Stream:
**Composition / writing exemplar**

Primary role:
**same-journal award-level composition anchor**

Selection signal:
**2024 IEEE TDSC Best Paper Award runner-up** (selection signal only; writing/composition independently evaluated below).

This card evaluates how VeriFi communicates a broad empirical security study with multiple methods, verification strategies, cost dimensions, adversarial settings, and explicit limitations. It is a composition/writing exemplar, not a technical template for DQNGuard. Final TDSC structure remains governed by the separate technical-heuristic stream and later cross-stream synthesis.

---

# 1. Bibliographic identity

**Title:** VeriFi: Towards Verifiable Federated Unlearning

**Authors:** Xiangshan Gao, Xingjun Ma, Jingyi Wang, Youcheng Sun, Bo Li, Shouling Ji, Peng Cheng, Jiming Chen

**Venue:** IEEE Transactions on Dependable and Secure Computing

**Volume / issue:** Vol. 21, No. 6, November/December 2024

**Published pages:** 5720–5736

**DOI:** 10.1109/TDSC.2024.3382321

**Published article length:** 17 formatted pages including references and biographies.

Visible publication record:
- received 30 September 2023;
- revised 1 March 2024;
- accepted 16 March 2024;
- publication 28 March 2024;
- current version 13 November 2024.

---

# 2. Exact source provenance

Exact source identities used from the transferred exemplar corpus:

- PDF SHA-256:
  `8a1fb0119fbcb756fc4da17175ebd5a91bdd1fb9ec978e01bdc609ea7f702caa`
- Mathpix Markdown SHA-256:
  `ec37ed042ace5c7536709d531c287d7d388296b8ab079029bf284c555afdabdf`
- PDF page count: 17
- exact PDF rendered locally at 200 DPI: 17 PNG pages
- every rendered PNG page visually inspected individually: 17/17
- PDF metadata confirms title, TDSC 2024 issue identity, and DOI
- Mathpix hierarchy, equations, algorithms, figures, tables, experimental questions, More Explorations, Limitations, Related Work, and Conclusion cross-checked against the PDF

The exact PDF footer records download through University of Massachusetts Dartmouth IEEE Xplore access on 3 December 2026.

---

# 3. Why this is a writing/composition exemplar

VeriFi has a difficult communication problem.

It is simultaneously:

- a conceptual reframing of federated unlearning;
- a unified evaluation framework;
- a comparison of six unlearning methods;
- a comparison of five verification/marking methods;
- a study of four checking metrics;
- a proposal of one new unlearning method;
- a proposal of two new verification methods;
- a seven-dataset study;
- a cross-model study;
- a cost analysis;
- an adversarial robustness study;
- a multi-leaver / Non-IID study;
- an interpretability visualization study;
- an explicit limitations analysis.

The paper remains navigable because it gives the reader a stable organizing spine:

**three fundamental questions**
→ **one unified framework**
→ **method taxonomy**
→ **experiments answering those questions**
→ **additional stress/exploration**
→ **limitations**
→ **literature positioning**
→ **conclusion**

Its strongest craft contribution is therefore **question-to-evidence traceability**.

Its weaker craft is sentence-level economy:
the prose contains repetition, heavy notation prefixes, long explanatory sentences, and some awkward grammar.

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
| Opening compression | 5 | Within two pages, the paper establishes RTBF, why federated unlearning is harder, why unlearning alone is insufficient, why existing verification is weak/risky, and three explicit research questions. |
| Problem funnel | 5 | The Introduction narrows from legal/privacy right → machine unlearning → FL-specific challenge → verification gap → three unresolved questions. |
| Contribution visibility | 5 | Framework, new methods, and systematic study are separately enumerated; contributions map to later sections. |
| Threat/information boundary clarity | 4 | Server/leaver roles, marker visibility, secure aggregation, anonymity, malicious-server/participant settings are explicit, though some assumptions are distributed across Section III rather than centralized. |
| Section architecture | 5 | Research questions drive Experiments; stress conditions are separated into More Explorations; Limitations are explicit and easy to locate. |
| Paragraph function | 4 | Most paragraphs have clear jobs, but some are long and combine explanation with advocacy. |
| Transitions | 5 | The paper repeatedly states why the next question, marker, metric, cost analysis, or adversarial setting is needed. |
| Terminology discipline | 4 | “unlearning,” “verification,” “marking,” “checking,” “markers,” “RTV,” and method roles remain stable; superscript u/v notation is systematic but cognitively expensive. |
| Equation staging | 4 | Framework and timeline precede method equations; formulas are generally introduced after concept explanation. Some method density remains high. |
| Figure rhetoric | 5 | Framework/timeline figures explain mechanism; radar/heatmap figures expose verification structure; adversarial figures answer distinct stress questions. |
| Table rhetoric | 5 | Tables carry taxonomy, exact costs, datasets/models, robustness, and visualization evidence without decorative duplication. |
| Results ladder | 5 | Core research questions first → combination choice → adversarial/multi-leaver/Non-IID stress → security-risk visualization → limitations. |
| Negative-result handling | 5 | Natural forgetting fails; generic metrics fail; invasive markers fail under robust aggregation; some methods are costly/harmful; limitations are explicit. |
| Cost coupling | 5 | Unlearning effectiveness is coupled with time, storage, original-task performance, verification overhead, and security risk. |
| Discussion quality | 5 | Although there is no generic “Discussion” heading, More Explorations + Limitations perform strong interpretive and boundary-setting work. |
| Limitations boundary | 5 | Dedicated Section VI names evolving data, number of leavers, adversarial robustness, multi-verification, and domain extension. |
| Conclusion landing | 4 | Strong synthesis of framework/method/cost/security findings; however, the final paragraph pivots heavily to future opportunities. |
| Sentence-level economy | 3 | Clear ideas but frequent repetition, long sentences, notation load, and awkward phrasing reduce elegance. |
| Visual pacing | 5 | Text-led opening → framework/timeline → method taxonomies → concentrated empirical visuals/tables → stress tests → limits/conclusion. |
| Reviewer navigability | 5 | Three questions are promised, answered under matching experiment subsections, then stress-tested and bounded. |

**Overall craft assessment:** **excellent award-level composition anchor for question-driven evidence architecture, reviewer navigation, explicit limitations, and multi-dimensional cost/security interpretation; weaker as a sentence-style model.**

---

# 5. Opening compression and problem funnel

VeriFi's Introduction is long, but it is not directionless.

Its paragraph jobs form a clear narrowing sequence.

## Paragraph job 1 — establish the governing right

Federated learning preserves local data sharing boundaries, but participants also require the **right to be forgotten (RTBF)**.

Rhetorical job:
**turn data deletion into a trustworthy-FL requirement, not merely an optimization problem.**

## Paragraph job 2 — introduce machine unlearning and FL-specific difficulty

The paper summarizes machine unlearning and then explains why federated unlearning is harder:

- global updates are aggregated;
- many participants may contribute;
- participant data may overlap/be similar;
- gradient subtraction may harm the original task or create privacy risks.

Rhetorical job:
**show why standard unlearning ideas do not transfer cleanly into FL.**

## Paragraph job 3 — expose the deeper gap

The pivotal move is:

**unlearning is only one side of RTBF.**

The user/participant must be able to determine whether its data was actually forgotten.

The paper then eliminates obvious verification routes:

- raw accuracy/loss may barely move because other participants contribute similar information;
- backdoor-based verification can itself poison the model;
- encryption-based approaches can be computationally expensive.

Rhetorical job:
**reframe the field from “how to unlearn” to “how to unlearn and independently verify.”**

## Paragraph job 4 — freeze the paper's questions

The Introduction explicitly states three unresolved questions:

1. **Federated Unlearning:** Is active unlearning actually necessary, or can natural forgetting suffice?
2. **Unlearning Verification:** Are specialized verification methods necessary?
3. **Practical Choice:** Which combinations of unlearning and verification work well while minimizing harm to the original task?

Rhetorical job:
**turn the remainder of the paper into an answerable contract.**

## Paragraph job 5 — introduce the conceptual response

The paper introduces:
- verifiable federated unlearning;
- right to verify (RTV);
- VeriFi;
- unlearning module;
- marking + checking verification module;
- unlearning-verification mechanism.

Rhetorical job:
**provide a framework capable of answering all three questions.**

### Craft lesson

This is a strong alternative to vCNN's bottleneck funnel.

vCNN narrows to a technical bottleneck.
VeriFi narrows to a **small set of explicit research questions**.

Both are valid when the questions correspond directly to the evaluation architecture.

---

# 6. Research questions as a manuscript spine

VeriFi is especially strong because the Introduction's three questions reappear almost literally as the first three Experiment subsections.

Introduction:
- Is federated unlearning necessary?
- Are specialized verification methods necessary?
- What combinations are practical/effective?

Section IV:
- **A. Is Federated Unlearning Necessary?**
- **B. Are Markers Necessary for Verification?**
- **C. Federated Unlearning Verification With Markers**
- **D. Unlearning-Verification: The Combinations**

This creates extremely high traceability.

A reviewer can immediately ask:
**Where is Question 1 answered?**
and the section title answers them.

### Craft heuristic

If a paper uses RQs or explicit research questions, the Results architecture should preserve their identity strongly enough that a reviewer can map:

**question → evidence → finding → boundary**

without reconstructing the mapping manually.

This strongly reinforces the existing DQNGuard preference for RQ-driven Results.

---

# 7. Contribution visibility

The paper has three main contribution classes.

## Contribution 1 — framework / conceptual object

VeriFi:
- introduces RTV;
- unifies unlearning + verification;
- specifies a quantitative mechanism for combinations.

## Contribution 2 — method improvements

- proposed Scale-to-Unlearn (S2U);
- proposed Forgettable Memory (FM);
- proposed Erroneous Memory (EM);
- empirical comparison against existing/adapted methods.

## Contribution 3 — systematic evidence

- six unlearning methods;
- five verification methods;
- four checking metrics;
- CNNs and RNNs;
- seven datasets;
- multiple data domains.

This organization is strong because:
**framework, method, and evidence are distinct obligations.**

The contribution bullets do not simply restate “we are first” in multiple ways.

---

# 8. Conceptual framework before method detail

Fig. 1 appears at the top of page 3.

It shows:

- I. Unlearning;
- standard Federated Learning in the center;
- II. Verification;
- III. Unlearning-Verification Mechanism above the complete pipeline.

The figure also separates verification into:
- Marking;
- Checking.

This is important compositionally.

The paper does **not** begin Section III with equations for S2U or marker selection.

The reader first receives a **systems map of roles and flow**.

### Transfer candidate

For DQNGuard, a conceptual selector/quarantine diagram should make the information flow legible before detailed scoring/geometry equations.

---

# 9. Preliminaries and Related Work placement

VeriFi uses an unusual split.

## Preliminaries — early

Section II defines:
- Federated Learning;
- Federated Unlearning;
- Unlearning Verification.

This gives enough formal/domain context before VeriFi itself.

## Related Work — late

Section VII appears after Limitations.

This is not accidental:
the paper uses early space for the problem, framework, method, experiments, and limits rather than pausing for a conventional literature taxonomy.

### Craft judgment

This is a useful reminder that:
**Preliminaries and Related Work perform different jobs.**

Preliminaries:
what the reader must know.

Related Work:
how the completed contribution fits prior literature.

DQNGuard should preserve that distinction even if final section placement differs.

---

# 10. Threat / information boundary clarity

VeriFi's boundary is distributed but concrete.

Roles:
- central server;
- ordinary participants;
- leaver;
- potentially malicious server;
- potentially malicious participant.

Important information/security conditions:
- leaver chooses markers;
- server may not know marker identity/content;
- anonymous identity protects the checking phase;
- secure aggregation keeps individual updates inaccessible;
- Byzantine-robust aggregation can exclude malicious updates;
- verification may occur for several rounds;
- server is assumed to have an unlearning method, but its faithful execution is not trusted blindly.

This is excellent conceptually because:
**verification exists precisely because the server cannot simply be trusted to say unlearning occurred.**

### Weakness

Some core assumptions are explained on page 5 rather than centralized in a single threat-model block.

### Transfer candidate

DQNGuard's true-unknown quarantine should be even more centralized than VeriFi's boundary because target blindness is part of the validity claim itself.

---

# 11. Algorithm staging

VeriFi uses two algorithms.

## Algorithm 1 — Federated Unlearning-Verification Mechanism

Appears immediately after Fig. 2.

It compresses:
- free stage;
- marking;
- unlearning;
- checking;
- leaving.

The surrounding prose explains timing and actors before/after the pseudocode.

Rhetorical job:
**make the complete protocol lifecycle auditable.**

## Algorithm 2 — Erroneous Memory Marking

Appears while the proposed EM marker is being explained.

Rhetorical job:
**make one proposed marker-construction procedure concrete without converting all five verification methods into pseudocode.**

### Craft lesson

Use pseudocode selectively:
- one algorithm for the global lifecycle;
- another only where a novel local procedure benefits from stepwise representation.

---

# 12. Taxonomy tables as compression devices

VeriFi has a broad method space.
Instead of explaining every method from scratch in prose before comparison, it creates compact taxonomies.

## Table I — unlearning methods

Organizes:
- mechanism family;
- method;
- source (existing/adapted/proposed);
- description.

It makes:
- multi-step versus one-step;
- retraining;
- gradient subtraction;
- differential privacy;
- proposed scaling

auditable in one surface.

## Table II — marking methods

Organizes:
- category;
- method;
- source;
- invasive/non-invasive type;
- marker;
- checking method;
- training controllability;
- external data;
- white-box access.

This table performs a particularly strong rhetorical job:
it converts **security/invasiveness drawbacks** into visible comparison dimensions.

### Craft heuristic

A taxonomy table is valuable when the paper's method space contains **orthogonal properties that would be difficult to remember in prose**.

For DQNGuard:
a technical comparison table should exist only if it similarly reduces a real cognitive burden.

---

# 13. Terminology discipline

VeriFi has stable high-level terminology:

- unlearning;
- verification;
- right to verify;
- marking;
- checking;
- marker;
- leaver;
- unlearning-verification mechanism.

The method notation is systematic:
- superscript `u` for unlearning methods;
- superscript `v` for verification methods.

This prevents ambiguity between identically named concepts.

### Cost

The notation creates visual/cognitive load:
- uRT;
- uCGS;
- uGGS;
- uIGS;
- uDP;
- uS2U;
- vBN;
- vME;
- vBF;
- vFM;
- vEM.

The paper partially compensates through:
- Tables I–II;
- stable prefixes;
- repeated category references.

### Transfer judgment

The principle is useful:
**distinguish mechanism families consistently.**

The surface is not ideal for DQNGuard:
publication-facing names should remain more natural-language and less code-like where possible.

---

# 14. Figure rhetoric

VeriFi uses thirteen figures.

They fall into clear rhetorical categories.

## Framework / timing figures

### Fig. 1 — complete VeriFi framework

Job:
**make unlearning, federated learning, marking, checking, and the integrated mechanism visible in one system view.**

### Fig. 2 — timeline / unlearning-verification mechanism

Job:
**make timing, actor responsibility, and free versus unlearning-enabled stages visible.**

These two figures are related but not redundant:
Fig. 1 is architectural;
Fig. 2 is temporal/procedural.

## Marker intuition figures

### Fig. 3 — Forgettable Memory examples

Job:
**show what “forgettable” markers look like.**

### Fig. 4 — Erroneous Memory examples

Job:
**show what “erroneous” markers look like.**

## Core verification evidence

### Fig. 5 — verification using only generic metrics on leaving data

Large radar-grid figure.

Job:
**visually demonstrate why ordinary checking metrics are inadequate for several unlearning methods.**

This answers the Introduction's verification question.

### Fig. 6 — verification using dedicated marker types

Large radar-grid figure.

Job:
**show that specialized markers produce stronger, more discriminative verification behavior.**

This is the visual answer to Fig. 5.

### Fig. 7 — marker/leaving-data correlation

Heatmap.

Job:
**test whether marker behavior actually reflects unlearning on the full leaving data.**

### Fig. 8 — unlearning × verification combinations

Heatmaps.

Job:
**turn the practical-choice question into a combination-ranking surface.**

## Stress/adversarial figures

### Fig. 9 — malicious server

Job:
**show that continued use of historical leaver knowledge becomes visible during checking.**

### Fig. 10 — malicious participant

Job:
**show verification disruption under malicious gradients and mitigation by robust aggregation.**

### Fig. 11 — multi-leaver and Non-IID

Job:
**test whether the preferred strategy survives two important FL complications.**

## Security-risk / interpretability figures

### Fig. 12 — backdoor markers

Job:
**make the invasive marker/security problem concrete.**

### Fig. 13 — backdoor attack success / mitigation

Job:
**quantify the security risk introduced by the verification technique itself.**

### Figure-system lesson

The visual sequence is exceptionally coherent:

**framework**
→ **timeline**
→ **marker intuition**
→ **prove generic verification is inadequate**
→ **prove marker-based verification is better**
→ **validate markers represent leaving data**
→ **rank combinations**
→ **stress adversaries / multi-leaver / Non-IID**
→ **expose security risk of invasive verification**

This is a genuine argument, not a figure catalog.

---

# 15. Table rhetoric

VeriFi uses eight major tables.

## Table I — unlearning taxonomy

Job:
compress method families and provenance.

## Table II — marking/verification taxonomy

Job:
compress invasive/non-invasive properties and access requirements.

## Table III — datasets/models

Job:
make seven-dataset/four-model breadth auditable.

## Table IV — Natural Forgetting versus Natural Training

Job:
answer whether unlearning is necessary.

## Table V — marker robustness under aggregation rules

Job:
show how invasive/non-invasive verification reacts to robust aggregation.

## Table VI — unlearning costs

Job:
couple effectiveness with time, storage, accuracy impact, and loss impact.

## Table VII — verification costs

Job:
couple verification quality with time, storage, and original-task impact.

## Table VIII — Grad-CAM visualization table

Job:
show how model attention changes before/after unlearning under different methods.

### Craft lesson

The paper assigns tables to **auditability and multi-axis exact comparison**.

This is especially strong in Tables VI–VII:
cost is not buried in prose after the main result.

---

# 16. Results architecture

Section IV is one of the strongest Results structures in the writing exemplar set so far.

## A — Is Federated Unlearning Necessary?

The paper tests Natural Forgetting.

Finding:
passive/no active unlearning does not adequately remove memorization.

Rhetorical job:
**validate the premise that an active unlearning mechanism is necessary.**

## B — Are Markers Necessary for Verification?

The paper tests ordinary metrics on the leaving data.

Finding:
generic performance metrics cannot reliably distinguish several unlearning effects.

Rhetorical job:
**validate the need for specialized verification evidence.**

## C — Federated Unlearning Verification With Markers

The paper compares marker types and metrics.

Sub-questions include:
- which verification methods are most effective?
- which unlearning methods are most effective?
- do robust aggregation rules change results?
- what is the cost?
- do markers correlate with the full leaving data?

Rhetorical job:
**establish the practical behavior of the method space.**

## D — Unlearning-Verification: The Combinations

The paper combines the two axes.

Rhetorical job:
**answer the practical-choice question promised in the Introduction.**

### Craft heuristic

The Results section is almost a proof tree for the Introduction:

**premise 1 needed?**
→ **premise 2 needed?**
→ **which mechanisms work?**
→ **which combination should be preferred?**

This is exemplary reviewer navigation.

---

# 17. “More Explorations” as a stress-test layer

Section V deliberately separates secondary/harder conditions from the core answers.

Subsections:

- malicious server;
- malicious participant;
- multiple leavers;
- Non-IID data;
- security risk of backdoor verification;
- unlearning-verification visualization.

This structure avoids cluttering the primary Results with every robustness dimension.

### Why it works

The paper first establishes:
**what works under the primary study contract.**

Only then asks:
**does the claim survive harder assumptions and what new risks appear?**

### Transfer candidate

DQNGuard may benefit from a similar structural distinction between:
- core RQ answers;
- residual/harder-condition/failure interpretation.

The exact section heading should not be copied mechanically.

---

# 18. Negative-result handling

VeriFi is unusually strong at publishing results that weaken simple narratives.

Examples:

## Natural Forgetting fails

This validates the need for active unlearning.

## Generic metrics fail

Accuracy/loss/KL/IF on leaving data often cannot verify several unlearning methods.

This validates the need for markers.

## Strong unlearning can still have undesirable cost

Retraining is effective but expensive.

Differential privacy can be effective but harms original-task behavior.

## Invasive verification can create security risk

Backdoor-based markers introduce a threat to all participants.

## Some marker methods fail under robust aggregation

The paper does not hide that a verification method can become ineffective when the system is made more secure in another way.

## Multi-leaver support is limited

The framework conceptually supports multiple leavers, but practical scale remains limited.

### Craft lesson

Negative findings are not treated as embarrassments.

They are used to:
- eliminate naive alternatives;
- justify the proposed method;
- define the boundary;
- identify the next research problem.

---

# 19. Cost coupling

VeriFi is excellent at coupling security benefit with cost.

For unlearning:
- time;
- storage;
- accuracy change;
- loss change.

For verification:
- time;
- storage;
- accuracy change;
- loss change.

For security:
- invasive/non-invasive status;
- training controllability;
- external-data requirement;
- white-box access;
- backdoor risk.

The paper therefore prevents the reader from ranking methods using verification effectiveness alone.

### Transfer candidate

For DQNGuard:
the preferred selector should not be described only by Unknown F1.
Known rejection and residual failure must remain in the decision frame.

---

# 20. Explicit Limitations section

Section VI is a major craft strength.

It names five limitation/future directions.

## 1. Evolving data

Current framework assumes static data.

## 2. Unlimited number of leavers

Scaling to large numbers of simultaneous/overall leavers remains limited.

## 3. Adversarial robust verification

Additional defenses help, but robust verification without auxiliary defensive schemes remains unsolved.

## 4. Multi-verification fusion

Combining multiple verification mechanisms may improve reliability.

## 5. Extension to other domains

Current study covers image/speech; other domains remain future work.

### Why this works

The section appears **after** the paper has already established the main findings and stress-tested them.

It therefore narrows the claim without collapsing it.

### Transfer heuristic

Limitations are strongest when they are:
- specific;
- mechanism-bound;
- already motivated by evidence;
- explicit about what has not been solved.

This is a substantially better limitations model for DQNGuard than vCNN's distributed/future-work-heavy treatment.

---

# 21. Related Work placement

Related Work is Section VII—after Limitations.

This is unconventional by common paper templates but compositionally coherent.

By the time Related Work appears, the reader already knows:

- the problem;
- the framework;
- the method space;
- the experimental findings;
- the harder conditions;
- the limitations.

The literature can then be discussed relative to a fully formed contribution.

### Strength

The section is concise and focused around:
- federated unlearning;
- unlearning verification.

### Warning

Do not infer that DQNGuard should automatically move Related Work late.

The useful lesson is:
**position literature according to argument flow, not convention alone.**

---

# 22. Conclusion landing

The Conclusion and Future Work section performs two jobs.

## First paragraph — synthesis

It returns to:
- unified framework;
- systematic study;
- S2U;
- FM/EM;
- cost;
- security risk;
- preferred combinations.

This is concrete and evidence-aligned.

## Second paragraph — field-building future work

It positions VeriFi as a test bed for future federated-unlearning verification research.

### Strength

The paper closes on:
**trustworthy federated unlearning verification as a research direction**, not merely on one metric.

### Weakness

The final impression is still future-work-heavy.
The heading also contains an editorial typo: “Future Wok.”

### Transfer judgment

Emulate the broad significance framing.
Do not copy the final editorial/polish defect or allow future-work inventory to dominate DQNGuard's last sentence.

---

# 23. Sentence-level economy

VeriFi is **not** the strongest sentence-level exemplar.

Weaknesses include:

- repeated “with VeriFi” constructions;
- repeated claims of systematic/holistic analysis;
- long sentences with several subordinate clauses;
- notation-heavy method names;
- occasional awkward grammar;
- promotional adjectives such as “holistic,” “all-round,” or “most promising” used repeatedly.

Strengths include:

- concrete research questions;
- frequent explicit interpretation;
- strong local labels (“Discussion,” “Remark,” named questions);
- stable conceptual vocabulary;
- findings usually stated directly after evidence.

### Transfer judgment

Use its **information architecture**, not its sentence surface.

---

# 24. Visual pacing

The article has a clear visual rhythm.

## Pages 1–2 — prose-led problem and questions

No major figure.

The reader receives the RTBF/verifiability problem and three core research questions first.

## Page 3 — framework reveal

Fig. 1 dominates the top.
Contributions finish.
Preliminaries begins.

## Pages 4–8 — mechanism/taxonomy block

- Fig. 2 timeline;
- Algorithm 1;
- Table I;
- Table II;
- Figs. 3–4;
- Algorithm 2;
- equations/checking metrics.

The visual system mixes:
**process → taxonomy → examples → local procedure.**

## Pages 9–12 — core empirical block

- Tables III–IV;
- giant radar-grid Fig. 5;
- giant radar-grid Fig. 6;
- Tables V–VII;
- heatmaps Figs. 7–8.

This is the highest evidence density.

## Pages 13–14 — stress/security block

- malicious-server plot;
- malicious-participant radar charts;
- multi-leaver/Non-IID bars;
- visualization/security-risk Table VIII;
- Figs. 12–13.

The paper moves from core evidence to harder conditions.

## Pages 14–16 — deliberate slowdown

- Limitations;
- Related Work;
- Conclusion;
- references.

The paper gives the reader interpretive prose after visual saturation.

### Craft heuristic

Dense empirical clusters benefit from an **interpretive slowdown afterward**.

That is a useful visual-pacing lesson for DQNGuard.

---

# 25. Page-by-page visual/composition audit

## p. 1

Title, abstract, index terms, Introduction.

No figure.

The abstract is unusually dense and previews:
- RTBF problem;
- verification gap;
- framework;
- proposed S2U/FM/EM;
- seven datasets / four model types.

The Introduction establishes RTBF and starts the federated-unlearning difficulty.

## p. 2

Entirely prose/bullets.

The verification gap is established.
Three fundamental questions are listed.
VeriFi/RTV is introduced.
Contributions begin.

No figure.

The paper earns its framework visual before showing it.

## p. 3

Full-width Fig. 1 dominates the top.

Contribution bullets finish below left.
Section II Preliminaries begins below.

This is the visual answer to the first two pages.

## p. 4

Preliminaries continues on the left.

Section III Proposed VeriFi Framework begins in the right column.

No large figure.

The page transitions domain background → proposed framework.

## p. 5

Full-width Fig. 2 timeline across the top.

Algorithm 1 occupies most of the left column.

Practical considerations and system assumptions occupy the right.

This page makes the protocol lifecycle and actor timing auditable.

## p. 6

Table I spans the top.

The rest is dense Unlearning method prose/equations.

The table reduces the cognitive burden before detailed method comparison.

## p. 7

Table II spans the top.

Figs. 3–4 appear on the upper/middle right.

Verification text fills the rest.

This page combines:
taxonomy + intuitive examples.

## p. 8

Algorithm 2 dominates upper-left.

Verification metrics/equations fill both columns.

Section IV Experiments begins at lower-right.

The method-to-evaluation transition is compact.

## p. 9

Tables III and IV occupy the top.

Experiment Setup and first two research-question subsections fill the page.

The paper starts answering its Introduction contract immediately.

## p. 10

Fig. 5 occupies most of the upper half.

Dense interpretation below explains why generic metrics fail and why dedicated markers are needed.

The visual is complex but has one job:
**show verification inadequacy without markers.**

## p. 11

Fig. 6 dominates the upper half.

Tables V and VI occupy the lower-middle/right.

The page shifts from:
**which markers work?**
to:
**how robust/costly are the methods?**

## p. 12

Table VII upper-left.
Fig. 7 middle-left.
Fig. 8 upper-right.

Combination-ranking prose fills lower/right.
Section V More Explorations begins at the bottom-right.

The paper closes the primary question set before entering stress tests.

## p. 13

Figs. 9–11 create a multi-object stress-test page.

Text covers:
- malicious server;
- malicious participant;
- multi-leavers;
- Non-IID.

Each graphic maps directly to one harder condition.

## p. 14

Table VIII spans the top.

Figs. 12–13 occupy the left/middle.

Security-risk and interpretability text fills the center/right.

Section VI Limitation begins lower-right.

This page visually transitions from:
**stress/security evidence**
to
**claim boundary.**

## p. 15

Limitations dominate the upper-left.

Related Work begins lower-left and continues right.

Conclusion begins at lower-right.

No result figures.

This is an intentional interpretive slowdown.

## p. 16

Conclusion completes at upper-left.

References occupy the remainder.

## p. 17

References finish upper-left.

Author biographies and portraits fill the rest.

No scientific argument.

---

# 26. Caption design

VeriFi's captions are more argumentative than vCNN's.

Examples:
- Fig. 5 explains what each radar dimension means and defines failure.
- Fig. 6 explains row/column semantics and identifies which metrics are used for different markers.
- Fig. 13 explicitly states the security threat shown and what the right-side comparison demonstrates.

This helps because several figures are visually dense.

### Craft heuristic

When a figure requires decoding:
**caption semantics are part of reviewer navigation.**

DQNGuard's heatmaps/regime figures should similarly make axes, empty diagonal, operating interpretation, and the key comparison explicit.

---

# 27. Reviewer-question map

A skeptical reviewer can navigate VeriFi as follows.

1. **Why is ordinary federated unlearning insufficient for RTBF?**
   - Introduction.

2. **Why is verification difficult in FL?**
   - Introduction / Preliminaries.

3. **What exact questions does this paper answer?**
   - Introduction's three-question list.

4. **What is VeriFi?**
   - Fig. 1 / Section III.

5. **When does marking/unlearning/checking occur and who does what?**
   - Fig. 2 / Algorithm 1.

6. **What unlearning methods are compared?**
   - Table I / Section III-B.

7. **What verification strategies are compared and what do they require?**
   - Table II / Section III-C.

8. **Is active unlearning necessary?**
   - Section IV-A / Table IV.

9. **Are generic metrics sufficient?**
   - Section IV-B / Fig. 5.

10. **Do specialized markers work?**
    - Section IV-C / Fig. 6.

11. **Which combination is preferable?**
    - Section IV-D / Fig. 8.

12. **What does it cost?**
    - Tables VI–VII.

13. **What happens under malicious or harder FL settings?**
    - Section V / Figs. 9–11.

14. **Can verification itself introduce security risk?**
    - Section V-E / Figs. 12–13.

15. **What remains unsolved?**
    - Section VI.

This is exceptional reviewer navigability.

---

# 28. DO EMULATE

1. **State a small number of fundamental questions when they genuinely organize the study.**
2. **Make Results section titles preserve those questions.**
3. **Use a unified framework figure after the reader understands why the framework is needed.**
4. **Use a second timeline/procedure figure when architecture and temporal responsibility are different reader questions.**
5. **Use taxonomy tables to compress a broad method space.**
6. **Expose security/invasiveness requirements as explicit comparison dimensions.**
7. **Use algorithms selectively for the global lifecycle and genuinely novel local procedures.**
8. **Organize core Results before secondary stress/exploration conditions.**
9. **Let negative results eliminate naive alternatives and justify the mechanism.**
10. **Couple effectiveness with time, storage, original-task cost, and security risk.**
11. **Use dedicated figures to demonstrate why simpler metrics/verification fail.**
12. **Use a correlation/representativeness test when a proxy/marker is supposed to stand in for a broader object.**
13. **Make captions explain dense visual semantics, not merely name the plot.**
14. **Use an explicit Limitations section when the boundary is complex and important.**
15. **Place Limitations after the supported claim has been demonstrated.**
16. **Separate core evidence from adversarial/harder-condition explorations when this improves navigation.**
17. **Slow the visual pace after a dense Results cluster so the reader can interpret the claim boundary.**
18. **Make every major reviewer question have an obvious destination.**

---

# 29. DO NOT EMULATE

1. Do not copy the superscript-heavy u/v naming scheme for DQNGuard.
2. Do not repeat “systematic,” “holistic,” or similar novelty adjectives when the evidence already demonstrates breadth.
3. Do not let long sentences combine problem, method, result, and advocacy.
4. Do not use radar charts merely because VeriFi uses them; several are visually demanding.
5. Do not create multiple dense result grids unless the row/column semantics answer a unique reviewer question.
6. Do not postpone critical assumptions so far into method prose that the reader must reconstruct the validity boundary.
7. Do not infer that Related Work should be late merely because it works here.
8. Do not let future-work inventory dominate the final sentence/paragraph.
9. Do not use award status as evidence that the prose is sentence-level exemplary.
10. Do not copy the editorial typo/polish defects.
11. Do not introduce a large taxonomy if DQNGuard does not actually have a reader-memory problem requiring one.
12. Do not create a “More Explorations” section unless the distinction between core claim and stress conditions is scientifically real.

---

# 30. Provisional writing/composition heuristic candidates

These remain provisional until the writing/composition exemplar stream is mature.

### CW-H16 — Research questions should create a visible question-to-evidence contract

VeriFi's Introduction questions reappear as Experiment subsection titles.

### CW-H17 — A framework paper benefits from separating architecture from timing/procedure

Fig. 1 answers “what components exist?”
Fig. 2 answers “when/where/by whom do actions occur?”

### CW-H18 — Broad method spaces should be compressed before detailed prose

Tables I–II make six unlearning and five verification methods cognitively manageable.

### CW-H19 — Comparison dimensions can encode security cost, not just performance

Training controllability, external data, white-box access, and backdoor risk are part of the method comparison.

### CW-H20 — Core results should answer the promised questions before robustness extensions

Section IV resolves the three fundamental questions; Section V then stress-tests them.

### CW-H21 — Negative evidence can be structural

Natural forgetting fails.
Generic metrics fail.
Some invasive markers fail under robust aggregation.
These failures make the final preferred method more credible.

### CW-H22 — Cost needs its own evidence surface

Unlearning and verification costs receive dedicated tables rather than parenthetical prose.

### CW-H23 — A proxy/marker should be validated against the thing it claims to represent

Fig. 7 tests correlation between marker behavior and leaving-data behavior.

### CW-H24 — Explicit Limitations can strengthen a complex security paper

VeriFi's Section VI names specific unsupported conditions without undermining the demonstrated contribution.

### CW-H25 — Dense empirical figures need semantic captions

Radar/heatmap captions define row/column/dimension meaning and the failure criterion.

### CW-H26 — Stress conditions can be separated from the core answer set

“More Explorations” protects the main Results ladder from becoming a robustness catalog.

### CW-H27 — Reviewer navigability improves when section titles are answerable questions

A reviewer can map claims to sections with minimal effort.

### CW-H28 — Sentence-level elegance and information architecture are separable

VeriFi is highly navigable despite prose that is occasionally repetitive or awkward.

### CW-H29 — Visual pacing can move from question-setting to mechanism to evidence saturation to interpretive slowdown

The paper's final pages deliberately reduce graphic density before Limitations/Related Work/Conclusion.

### CW-H30 — Limitations should emerge from observed boundaries

Multi-leaver scaling, adversarial robustness, dynamic data, and domain breadth all connect to conditions examined or exposed earlier.

---

# 31. Specific transfer candidates for DQNGuard

These remain craft candidates, not final architecture.

## 31.1 Preserve the existing RQ strength

The current DQNGuard RQ-driven Results architecture should remain a strong prior.

VeriFi reinforces that the best version should make the mapping almost mechanical:

**RQ → evidence objects → direct answer → residual boundary.**

## 31.2 Separate core answers from residual/failure analysis if useful

A later DQNGuard architecture could distinguish:

- core RQ evidence;
- selector failure/regret cases;
- residual target-surrogate dependence;
- deployment/generalization boundaries.

This should be decided after the full writing synthesis.

## 31.3 Use a framework + information-boundary distinction

VeriFi's architecture/timeline pair suggests a possible DQNGuard distinction between:

- **mechanism view:** DQNGuard + candidate surrogate + confidence/feature geometry + selection;
- **information-boundary view:** what is available, fitted, quarantined, and held out.

These could be one excellent figure or two distinct figures depending on later visual synthesis.
Do not freeze the count now.

## 31.4 Treat comparison tables as audit tools

If DQNGuard retains a selector/comparator table, columns should answer scientific questions such as:

- target-blind?
- confidence-space evidence?
- feature-space evidence?
- cross-fitted?
- true-unknown used?
- Unknown F1;
- Known rejection;
- OSR macro-F1.

Do not create a table merely to inventory method names.

## 31.5 Explicit limitation handling

VeriFi is strong evidence that DQNGuard should state supported boundaries directly once the Results are established.

Likely topics include:
- evaluated PA/protocol corpus;
- surrogate dependence not fully eliminated;
- selector residual failures;
- deployment assumptions;
- what has not been evaluated.

Exact content remains evidence-bound and later-stage.

---

# 32. Comparison with CW-01 vCNN

The two same-journal award exemplars already teach complementary lessons.

## vCNN is strongest at:

- narrowing technical bottleneck funnel;
- concrete deployment scenario;
- Main Idea before prerequisites;
- formal-definition staging;
- proof versus experiment separation;
- cognitive-mode visual pacing.

## VeriFi is strongest at:

- explicit research-question contract;
- broad-method taxonomy;
- question-driven Results architecture;
- negative-result interpretation;
- cost/security coupling;
- robustness/stress separation;
- explicit Limitations;
- dense-figure semantic captions.

## Shared lesson

Both papers:
- establish the problem before detailed method;
- provide a conceptual visual before dense technical detail;
- keep terminology stable;
- use tables for multi-axis auditability;
- make the reader's route through the argument explicit.

This convergence is already useful, but writing-heuristic synthesis remains deferred until the remaining selected craft exemplars are analyzed.

---

# 33. Final craft verdict

**Why retain VeriFi:**  
It is an exceptional same-journal model for turning a broad multi-method empirical security study into a reviewer-navigable sequence. Its best craft is the explicit question-to-evidence contract, taxonomy compression, negative-result use, cost/security coupling, stress-test separation, and explicit limitations.

**What not to overlearn:**  
Its sentence economy, heavy notation, repeated “systematic/holistic” language, visually demanding radar grids, and future-work-heavy final landing are not universal models.

**Best DQNGuard lesson:**  
When a study has many conditions and metrics, clarity comes from preserving the reader's questions as the organizing spine. Every evidence object should make it easier to answer a promised question or bound the answer.

---

# 34. Verification manifest

- exact published TDSC PDF: verified
- DOI: verified
- volume/issue/page range: verified
- PDF SHA-256: `8a1fb0119fbcb756fc4da17175ebd5a91bdd1fb9ec978e01bdc609ea7f702caa`
- Mathpix Markdown SHA-256: `ec37ed042ace5c7536709d531c287d7d388296b8ab079029bf284c555afdabdf`
- PDF page count: 17
- exact PDF rendered locally at 200 DPI: verified
- every rendered page visually inspected individually: 17/17
- section hierarchy: verified
- three Introduction research questions: verified
- framework architecture: verified
- timeline/procedure architecture: verified
- Algorithm 1: verified
- Algorithm 2: verified
- figures: 13, visually cross-checked
- tables: 8, visually cross-checked
- Section IV question-driven Results: verified
- Section V More Explorations: verified
- Section VI Limitations: verified
- Section VII Related Work: verified
- Conclusion/Future Work: verified
- page-by-page visual pacing: verified
- all 20 composition/writing protocol dimensions scored

**CW-02 completion gate: PASS.**
