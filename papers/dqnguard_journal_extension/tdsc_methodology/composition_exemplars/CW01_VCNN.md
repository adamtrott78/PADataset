# CW-01 — vCNN: Verifiable Convolutional Neural Network Based on zk-SNARKs

## Status

**COMPLETE — SOURCE, WRITING/COMPOSITION, AND 17/17 PAGE VISUAL AUDIT COMPLETE**

Stream:
**Composition / writing exemplar**

Primary role:
**same-journal award-level composition anchor**

Selection signal:
**2024 IEEE TDSC Best Paper Award winner** (selection signal only; prose independently evaluated below).

This card evaluates how vCNN communicates a mathematically and cryptographically difficult security mechanism. It is not a technical template for DQNGuard and does not authorize manuscript rewriting. Conference/journal-structure conclusions remain governed by the separate TDSC technical heuristic stream.

---

# 1. Bibliographic identity

**Title:** vCNN: Verifiable Convolutional Neural Network Based on zk-SNARKs

**Authors:** Seunghwa Lee, Hankyung Ko, Jihye Kim, Hyunok Oh

**Venue:** IEEE Transactions on Dependable and Secure Computing

**Volume / issue:** Vol. 21, No. 4, July/August 2024

**Published pages:** 4254–4270

**DOI:** 10.1109/TDSC.2023.3348760

**Published article length:** 17 formatted pages including references and biographies.

Visible publication record:
- received 1 May 2021;
- revised 13 October 2023;
- accepted 22 November 2023;
- publication 1 January 2024;
- current version 11 July 2024.

---

# 2. Exact source provenance

Exact source identities used from the transferred exemplar corpus:

- PDF SHA-256:
  `1e283182ddaee734077465b5913d5cd1026127a8f2272661527dcd8431c7ecd3`
- Mathpix Markdown SHA-256:
  `38e297b98c42ff3f44b365994058c6a2ead51d988e82e3d55382d2ccd67cc977`
- PDF page count: 17
- exact PDF rendered locally at 200 DPI: 17 PNG pages
- every rendered PNG page visually inspected individually: 17/17
- PDF metadata independently confirms title, TDSC 2024 issue identity, and DOI
- Mathpix hierarchy, figures, tables, equations, algorithm, proof structure, experiment, Discussion, and Conclusion cross-checked against the PDF

The exact PDF footer records download through University of Massachusetts Dartmouth IEEE Xplore access on 3 December 2026.

---

# 3. Why this is a writing/composition exemplar

vCNN is valuable because its core contribution is hard to explain.

The paper must simultaneously communicate:

- a real safety-critical verification problem;
- privacy and integrity requirements;
- zk-SNARK vocabulary;
- CNN convolution structure;
- QAP versus QPP representations;
- commitment/proof composition;
- formal zero-knowledge / knowledge-soundness arguments;
- an implementable end-to-end construction;
- large proving-time / CRS-size improvements.

The writing problem is therefore not “make a simple ML story clear.”

It is:
**keep the reader oriented while crossing several technical domains and a long formal proof block.**

The paper succeeds most strongly through:
- opening compression;
- staged vocabulary;
- local section purpose;
- visual changes of representation;
- proof/evaluation separation;
- explicit contribution navigation.

Its weaker areas are also useful:
- acronym load is high;
- the Discussion is future-work-heavy rather than interpretive;
- the Conclusion is efficient but mostly recap;
- the long formal middle is cognitively expensive despite good organization.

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
| Opening compression | 5 | Page 1 moves from CNN utility to safety-critical integrity, a concrete clinical service, the impossibility of naive re-execution, and zk-SNARK capability before the page ends. |
| Problem funnel | 5 | Each early paragraph narrows from application risk → verification → privacy-preserving proof → prover cost → convolution bottleneck. |
| Contribution visibility | 5 | “Main Idea” begins inside the Introduction; “Contributions” then enumerates five concrete technical claims. |
| Threat/information boundary clarity | 4 | Public/private statement/witness and commitment roles are localized early; no dedicated threat model, but verification/privacy roles are clear. |
| Section architecture | 5 | Introduction → Related Work → Preliminaries → Construction → Experiment → Discussion → Conclusion follows the dependency structure of the proof. |
| Paragraph function | 5 | Intro paragraphs are unusually single-purpose; method paragraphs usually introduce one representational or proof step. |
| Transitions | 4 | Section openings repeatedly state why the next object is needed; some deep proof transitions are necessarily terse. |
| Terminology discipline | 4 | QAP/QPP/CP-SNARK/cc-SNARK/vCNN names remain stable, though acronym burden is high. |
| Equation staging | 5 | Intuitive convolution diagrams and the bottleneck precede the first central identity; formal definitions precede construction/proofs. |
| Figure rhetoric | 5 | Early figures explain scenario/representation/mechanism; late figures are reserved for scaling/performance. |
| Table rhetoric | 5 | Only two tables, both highly auditable: security/performance capability comparison and real-CNN end-to-end summary. |
| Results ladder | 4 | Convolution microbehavior → small CNNs → layer scaling → real CNNs → exact summary. Strong, though less adversarial/failure-oriented than security-system exemplars. |
| Negative-result handling | 4 | Memory failures, estimated baseline results, larger proof size, and FC overhead are disclosed rather than hidden. |
| Cost coupling | 5 | Proving time, setup time, CRS size, verification time, gates, and proof size are all part of the claim. |
| Discussion quality | 3 | Scientifically relevant but mainly future optimization (recursive SNARKs, FC overhead); limited deployment/significance interpretation. |
| Limitations boundary | 3 | Boundaries appear through disclosed memory/FC overhead and future work; no strong explicit limitations synthesis. |
| Conclusion landing | 4 | Short and numerically concrete; ends with future work after restating proof/security/performance. |
| Sentence-level economy | 4 | Generally direct and specific; some repetition and awkward phrasing remain. |
| Visual pacing | 5 | Prose opening → intuitive figures → long formal slowdown → concentrated result-figure burst → concise Discussion/Conclusion. |
| Reviewer navigability | 5 | Explicit Main Idea, Contributions, Organization, Preliminaries, construction subsections, named theorems, Experiment subsections, and compact summary table. |

**Overall craft assessment:** **strong award-level composition anchor, especially for technical staging and reviewer navigation; not a universal sentence-style exemplar.**

---

# 5. Opening compression and problem funnel

The Introduction is one of the strongest parts of the paper.

Its paragraph jobs are unusually clean.

## Paragraph job 1 — establish value and consequence

CNNs are useful and broadly deployed.

The paragraph does not stop at generic popularity.
It pivots quickly to safety-critical applications where a wrong inference can cause severe harm.

Rhetorical job:
**turn model correctness into a dependable/security problem.**

## Paragraph job 2 — instantiate the problem

The paper introduces a clinical decision-support scenario.

Rhetorical job:
**convert abstract inference integrity into a concrete service relation among hospital, AI service, patient, and later third parties.**

## Paragraph job 3 — eliminate the obvious solution

Re-running the same model would verify the result, but proprietary weights make that infeasible.

Rhetorical job:
**show why the problem is nontrivial.**

## Paragraph job 4 — introduce the enabling primitive

zk-SNARKs can verify a computation without exposing private witness information.

Rhetorical job:
**introduce the relevant tool only after the need is established.**

## Paragraph job 5 — instantiate the primitive in the service

The paper maps:
- model weights;
- commitments;
- input;
- output;
- proof;
- verifier

onto the AI-doctor scenario.

Rhetorical job:
**bridge cryptographic abstraction to the service model.**

## Paragraph job 6 — widen the privacy boundary

The framework can additionally protect patient input through commitments.

Rhetorical job:
**show the verification framework can preserve both model and input confidentiality.**

## Paragraph jobs 7–9 — expose the deployability failure

The paper then pivots from “zk-SNARKs solve verification” to:
“existing zk-SNARK proving is prohibitively expensive.”

It progressively narrows:
- arithmetic-circuit multiplication count;
- CRS growth;
- convolution as the dominant CNN bottleneck;
- extreme VGG16 scale (years of proving / massive CRS).

Rhetorical job:
**create the exact technical failure the proposed relation representation must solve.**

### Craft lesson

The Introduction is not a list of background facts.

It forms a narrowing chain:

**valuable application**
→ **integrity requirement**
→ **obvious verification path fails**
→ **cryptographic path exists**
→ **cryptographic path is computationally impractical**
→ **convolution causes the impracticality**
→ **therefore optimize the convolution relation**

This is the strongest reusable writing pattern in vCNN.

---

# 6. “Main Idea” inside the Introduction

Instead of ending the Introduction immediately after identifying the bottleneck, vCNN inserts:

**A. Main Idea**

This section gives the reader the conceptual transformation before Related Work or formal preliminaries.

The explanation proceeds:

1. convolution dominates CNN proof cost;
2. standard sum-of-products representation requires many multiplications;
3. simple product-of-sums compression is unsound;
4. an indeterminate variable makes the compact relation distinguish outputs;
5. QPP can represent that polynomial relation efficiently;
6. QPP is not efficient for every CNN operation;
7. therefore QPP should be restricted to convolution and connected to QAP-based treatment of other layers.

This is highly effective because it gives the reader the **shape of the solution before the cryptographic definitions**.

The reader enters Preliminaries already knowing why QAP, QPP, CP-SNARKs, and cc-SNARKs will matter.

### Transfer candidate

When a method requires substantial prerequisites, give the reader a **conceptual preview of the mechanism before the prerequisite section**.

For DQNGuard, this does not mean inserting equations early.
It means making the selector's conceptual dependency legible before detailed formalism:
why confidence-space geometry alone can be insufficient, why feature-space geometry complements it, and why true-unknown information remains quarantined.

---

# 7. Contribution visibility

The Introduction contains a dedicated “Contributions” subsection with five explicit items.

The contribution list is effective because it separates:

1. optimized QPP relation;
2. generic vCNN construction;
3. efficient QPP-based zk-SNARK construction;
4. formal security proof;
5. implementation/performance evidence.

This ordering follows the scientific dependency:

**representation**
→ **system construction**
→ **cryptographic construction**
→ **security property**
→ **empirical performance**

It does not organize contributions by manuscript section number or publication history.

### Craft lesson

Contribution bullets are strongest when they describe **different scientific obligations** rather than five phrasings of the same novelty claim.

---

# 8. Reviewer navigability

vCNN is exceptionally easy to navigate despite technical density.

Navigation devices include:

- Introduction;
- Main Idea;
- Contributions;
- Organization;
- Related Works;
- Preliminaries;
- named definitions;
- named theorems;
- method subsections aligned with mechanism dependencies;
- a standalone Security Proofs subsection;
- Experiment;
- Convolutions;
- Convolutional Neural Networks;
- Discussion;
- Conclusion.

The paper repeatedly tells the reviewer where each obligation is discharged.

Examples of reviewer questions and destinations:

- **Why is verification needed?** → Introduction.
- **Why is existing verification impractical?** → Introduction / Main Idea.
- **What changes algebraically?** → Main Idea / IV-A.
- **How are different layer types connected?** → IV-B.
- **What is the full scheme?** → IV-C / Algorithm 1.
- **What about input privacy?** → IV-D.
- **Is it secure?** → IV-E.
- **Is it actually faster?** → V.
- **What remains inefficient?** → VI.

### Transfer candidate

For a technically complex paper, reviewer navigability is not cosmetic.
It reduces the probability that a reviewer mistakes an omitted signpost for an omitted scientific argument.

---

# 9. Section architecture

## I — Introduction

Contains:
- application/security motivation;
- concrete service scenario;
- zk-SNARK capability;
- computational failure;
- Main Idea;
- Contributions;
- roadmap.

The Introduction is long because it performs **conceptual orientation**, not because it front-loads all technical detail.

## II — Related Works

Begins only after the reader knows the proposed mechanism's shape.

It separates:
- verifiable computation;
- verifiable neural networks.

Table I appears at the top of the second Related Work page and compresses security coverage + performance differences.

## III — Preliminaries

Defines exactly the formal objects needed later:
- bilinear groups;
- QAP;
- QPP;
- zk-SNARKs;
- CP-SNARKs;
- cc-SNARKs.

The section is long and dense.

Its composition job is:
**build a formal vocabulary once so the construction can proceed without repeatedly redefining primitives.**

## IV — Verifiable Convolutional Neural Network

Subsections follow the construction dependency:

1. optimize convolution relation;
2. connect convolution to other layers;
3. assemble the full vCNN;
4. extend to privacy protection;
5. prove security.

The order is causal rather than arbitrary.

## V — Experiment

The experiment section is short relative to the formal method.

It separates:
- convolution-level scaling;
- full CNN scaling.

The paper evaluates the exact costs used to motivate the work.

## VI — Discussion

Addresses:
- recursive SNARK opportunity/tradeoff;
- fully-connected-layer overhead and average-pooling mitigation.

## VII — Conclusion

Short recap of:
- relation representation;
- performance;
- formal security;
- one future-work direction.

---

# 10. Threat / information boundary clarity

vCNN does not use a conventional adversarial Threat Model section.

Instead, the information boundary is introduced through the verification service:

- model weights are private;
- public input/output form the statement;
- private values form the witness;
- commitments bind private values;
- verification checks computation without revealing the witness;
- optional input commitment protects patient input when a third party verifies the result.

This boundary is strengthened formally in the Preliminaries and Security Proofs.

### Strength

The reader understands **why information hiding exists before seeing formal zero-knowledge definitions**.

### Limitation

The trust assumption around pre-verified commitments is comparatively brief and could be made easier to locate.

### Transfer candidate

A difficult formal boundary should first be stated in **service/user terms**, then formalized mathematically.

For DQNGuard:
state the target-blind / true-unknown quarantine in reader-facing system terms before the formal cross-fitting mechanics.

---

# 11. Terminology discipline

Strong points:

- stable mechanism name: vCNN;
- stable representations: QAP and QPP;
- stable proof-composition labels: CP-SNARKs and cc-SNARKs;
- consistent roles: statement, witness, commitment, prover, verifier;
- performance quantities remain setup/proving/verifying time and CRS size.

Weak point:

The acronym density is very high.

The paper compensates through:
- dedicated Preliminaries;
- stable reuse;
- local reminders.

### Craft lesson

A high acronym count can be tolerable if:
1. each term has one stable job;
2. prerequisites are centralized;
3. names are never casually renamed later.

DQNGuard should still prefer fewer publication-facing terms because its mechanism does not require cryptographic-level notation density.

---

# 12. Equation staging

vCNN is a strong equation-staging exemplar.

## Early stage

The paper first uses:
- service prose;
- Fig. 1;
- simple convolution representation;
- Fig. 2;
- Fig. 3.

The central polynomial identity appears only after the reader understands:
- what convolution does;
- why the naive relation is expensive;
- why an overly compressed relation would be unsound.

## Formal stage

Preliminaries define the mathematical proof systems.

## Construction stage

Equations then implement:
- optimized relation;
- QPP proof;
- CP-SNARK connection;
- full construction;
- security arguments.

The equations are dense, but they arrive after the conceptual dependency is established.

### Craft heuristic

**Need → intuitive object → compact formal relation → prerequisite definitions → full formal construction**

is preferable to:
**definition dump → equations → motivation afterward.**

---

# 13. Figure rhetoric

vCNN uses thirteen figures with two distinct visual regimes.

## Figs. 1–5 — explanatory/mechanism figures

### Fig. 1 — Verifiable AI doctor service scenario

Job:
**make the verification/privacy service concrete.**

Large, full-width, and placed on page 2 after the first-page problem setup.

### Fig. 2 — convolution in sum-of-products representation

Job:
**make the expensive representation visible.**

### Fig. 3 — convolution in product-of-sums representation

Job:
**make the compact relation visually intuitive and expose the need for dummy/head/tail handling.**

### Fig. 4 — proposed vCNN overview

Job:
**show the split construction: QPP for convolution, QAP for other layers, and proof connection.**

This is the true mechanism hero.

### Fig. 5 — example of convolution

Job:
**give a small concrete relation used before the formal optimized construction.**

## Figs. 6–13 — experimental figures

The Results visual system is intentionally repetitive in **encoding**, not in rhetorical question.

Repeated metrics:
- setup time;
- proving time;
- CRS size.

Conditions change:
- input size;
- kernel depth;
- quantization depth;
- number of layers;
- AlexNet scale;
- VGG16 scale;
- VGG16 + fully connected scale.

The repeated three-metric visual grammar reduces relearning cost.

### Craft lesson

Consistency of encoding is valuable when the independent variable changes but the reviewer question stays stable:
**does the efficiency advantage scale?**

This is different from redundant figures showing the same condition twice.

---

# 14. Table rhetoric

Only two major tables appear.

## Table I — verifiable neural-network security coverage and performance

Job:
**compress the Related Work gap into an auditable capability matrix.**

Columns include:
- privacy;
- integrity;
- activation-function support;
- proving time;
- proof size;
- verifying time.

This table does argumentative work.
It is not a bibliography inventory.

## Table II — vCNN versus Gro16 on real CNN models

Job:
**compress the end-to-end headline evidence across LeNet-5, AlexNet, VGG16, and VGG16 with FC.**

It includes:
- setup;
- prove;
- verify;
- CRS;
- gates;
- proof size.

The table makes both gains and costs visible.

### Craft lesson

Use a table when the reviewer needs to compare **several properties at once** and exact values matter.

---

# 15. Proof/evaluation separation

One of the strongest composition choices is the hard separation between:

- construction;
- formal security proof;
- experiment.

The paper does not interleave performance graphs inside the proof.

Pages 9–12 finish:
- full construction;
- privacy extension;
- Theorems 1–3;
- knowledge-soundness / zero-knowledge reasoning.

Only then does Section V begin.

### Why this works

It creates two distinct reviewer contracts:

1. **Is the scheme valid and secure?**
2. **Is the scheme practical enough to matter?**

The reader knows which kind of evidence is being evaluated at any moment.

### DQNGuard transfer

DQNGuard's analogous separation is not “proof versus experiment.”

It is:
- mechanism/information-boundary explanation;
- experimental design semantics;
- then Results evidence.

Do not mix selector-definition prose with outcome interpretation so tightly that a reviewer cannot tell what is method and what is empirical consequence.

---

# 16. Results ladder

The experimental sequence is efficient.

## Stage 1 — isolated convolution scaling

Fig. 6 examines the primitive that motivated the paper.

## Stage 2 — small CNN / controlled scaling

Figs. 7–9 vary:
- input size;
- kernel depth;
- quantization bit depth.

## Stage 3 — layer-depth scaling

Fig. 10 evaluates multi-layer MNIST CNNs.

## Stage 4 — real CNNs

Figs. 11–13 move to:
- AlexNet;
- VGG16;
- VGG16 with fully connected layers.

## Stage 5 — exact end-to-end summary

Table II consolidates:
- setup;
- prove;
- verify;
- CRS;
- gates;
- proof size.

The ladder is:

**primitive**
→ **controlled synthetic/model scaling**
→ **layered network**
→ **canonical real models**
→ **compact exact summary**

This progression increases realism without changing the claim halfway through.

---

# 17. Negative-result and weakness handling

vCNN does not present a perfectly clean win.

It discloses several unfavorable or bounded facts.

## Gro16 memory failure

Gro16 cannot generate some deeper-model proofs within the available runtime memory.

The paper estimates some comparison results rather than pretending they were directly observed.

## Proof size

vCNN's proof size is larger than Gro16's in the summary table.

The paper explains that verification time remains equivalent despite the different proof composition.

## Fully connected layers

FC layers create substantial overhead.

The Discussion explicitly identifies this as a remaining optimization target.

## Recursive SNARK tradeoff

A possible route to smaller CRS may increase proving time.

The Discussion presents it as a tradeoff rather than a free improvement.

### Craft lesson

Negative evidence is strongest when it is:
- disclosed at the point where it matters;
- given a mechanism-based explanation;
- bounded without rhetorical panic.

---

# 18. Cost coupling

The paper never reduces “performance” to one runtime number.

The evaluation repeatedly considers:

- setup time;
- proving time;
- verification time;
- CRS size;
- arithmetic-gate count;
- proof size;
- memory feasibility.

This is important because optimizing one cryptographic cost can worsen another.

### Transfer candidate

When a mechanism is defined by a tradeoff, report the cost dimensions together.

For DQNGuard:
Unknown F1 cannot be separated from Known rejection, and the selector claim cannot be separated from information leakage boundaries.

---

# 19. Discussion quality

The Discussion is **not** the strongest part of the paper.

It focuses on two future optimization directions:

1. recursive SNARKs for CRS reduction;
2. average pooling before fully connected layers to reduce FC overhead.

Strength:
- both directions are technically grounded;
- the recursive-SNARK paragraph explicitly notes a proving-time tradeoff;
- FC overhead is linked to a concrete mitigation.

Weakness:
- little broader deployment interpretation;
- limited synthesis of what the results mean for verifiable AI services;
- no strong “what remains unsafe/unsupported?” paragraph;
- reads more like future-work engineering than a full interpretive Discussion.

### Do not automatically transfer

The Best Paper signal does **not** justify copying this Discussion style.

For DQNGuard, the technical synthesis already establishes a stronger requirement:
Discussion should interpret deployment meaning, residual risk, information boundaries, and Known-rejection cost.

---

# 20. Limitations boundary

There is no explicit “Limitations” section.

Boundaries are distributed through:
- assumptions in the service model;
- formal security properties;
- estimated baseline results;
- runtime-memory limitations;
- fully connected layer overhead;
- future work.

This is adequate for vCNN's argument but not exemplary for all security papers.

### Transfer judgment

**Do not use vCNN as authority for hiding DQNGuard limitations.**

Its strongest craft contributions are elsewhere.

---

# 21. Conclusion landing

The Conclusion is concise.

It returns to:

- the new efficient zk-SNARK scheme;
- the new convolution relation representation;
- approximately 18,000× VGG16 proving/CRS improvement;
- perfect zero-knowledge and computational knowledge soundness;
- future verifiable training.

Strength:
- short;
- quantitative;
- mechanism + security property + performance all appear.

Weakness:
- the final sentence is future work;
- limited broader significance statement.

### Transfer judgment

Emulate the compression and concrete recap.
Do not necessarily emulate the future-work final sentence.

---

# 22. Sentence-level economy

The prose is generally concrete.

Strong characteristics:
- frequent explicit causal connectors;
- technical nouns rather than vague “framework improvements”;
- numeric scale used to justify urgency;
- paragraph openings usually announce the local job;
- equations are surrounded by interpretation.

Weak characteristics:
- some awkward grammar;
- repeated “we propose / we construct” formulations;
- several long sentences in cryptographic sections;
- occasional redundant explanation;
- “state-of-the-art”-style comparative language can be more promotional than necessary.

### Transfer judgment

Use the paragraph architecture, not the sentence surface.

---

# 23. Visual pacing

The 17-page article has a highly distinctive pacing profile.

## Pages 1–4 — orientation and conceptual visuals

- page 1: prose only;
- page 2: large service scenario + smaller convolution representation;
- page 3: compact transformation figure + contribution list;
- page 4: full-width vCNN overview + Related Work.

The paper becomes visually understandable before becoming formally dense.

## Pages 5–12 — deliberate technical slowdown

- Table I;
- definitions;
- equations;
- proof-system semantics;
- construction;
- Algorithm 1;
- theorems/security proofs.

Very few large visuals.

The reader is allowed to remain in one cognitive mode:
**formal reasoning.**

## Pages 13–15 — empirical acceleration

- page 13: Figs. 6–9, nearly a full page of results;
- page 14: Figs. 10–12;
- page 15: Fig. 13 + Table II + Discussion + Conclusion.

The visual density jumps only after the formal burden is discharged.

## Pages 16–17

- references;
- biographies.

### Craft heuristic

Good visual pacing does not require alternating prose and figures every page.

It can mean **grouping cognitive modes deliberately**:
orientation → formal proof → empirical evidence.

---

# 24. Page-by-page visual/composition audit

## p. 1

Title, abstract, index terms, and Introduction.

No figure.

Opening is prose-dominant and establishes the application/integrity problem.

The page ends while the concrete service protocol is still being introduced, which naturally pulls the reader into page 2.

## p. 2

Large full-width Fig. 1 occupies most of the upper half.

Fig. 2 appears mid-right.

The prose below/around them pivots from service verification to zk-SNARK cost and the Main Idea.

This is the conceptual bridge page:
**service → bottleneck → algebraic representation.**

## p. 3

Fig. 3 appears upper-left.

The rest of the page develops the product-of-sums idea, QPP motivation, connection problem, and begins the contribution list.

Dense prose/equations but still visually tied to the Intro's central transformation.

## p. 4

Full-width Fig. 4 dominates the top.

The contribution list finishes left.
Organization appears below.
Related Works begins across the bottom/right.

The mechanism overview is therefore seen before the literature taxonomy.

## p. 5

Table I spans the top.

Related Work closes left.
Preliminaries begins below with bilinear groups / QAP / QPP.

The table acts as a compact transition:
**prior capability gap → formal vocabulary.**

## p. 6

Almost entirely definitions/equations.

Preliminaries continues through zk-SNARKs, CP-SNARKs, cc-SNARKs.

Section IV begins at the lower-right edge.

This is a deliberate high-density formal page.

## p. 7

Small Fig. 5 upper-left.

The rest is equations and construction.

The figure provides one concrete convolution example before the optimized relation becomes fully formal.

## p. 8

Dense equations and proof construction in both columns.

No decorative visual relief.

The paper deliberately stays in formal mode.

## p. 9

Algorithm 1 occupies the upper-right and much of that column.

The left continues theorem/construction details.
Main Construction of vCNN begins.

The algorithm acts as a procedural compression surface.

## p. 10

Full construction continues.

Privacy extension occupies lower-left.
Security Proofs begins lower-right.

No figure.

The paper transitions from “what the scheme does” to “why the scheme is secure.”

## p. 11

Almost entirely formal proof text/equations.

This is the densest proof page.

The visual design does not attempt to disguise the mathematical burden.

## p. 12

Security proof closes on the left.

Experiment begins lower-left.
The right column moves directly into convolution/CNN evaluation structure.

This is the proof→measurement transition.

## p. 13

Nearly full-page empirical visual cluster:
Figs. 6–9.

Repeated three-metric encodings make scaling comparisons fast to scan.

Minimal prose.

## p. 14

Figs. 10–12 consume most of the page.

Bottom prose interprets layer scaling and canonical CNN behavior.

Dense visual evidence follows the proof-heavy middle.

## p. 15

Fig. 13 at top.
Table II mid-page.
Discussion lower-left.
Conclusion lower-right.
References begin.

This is an extremely compressed landing page.

The final empirical summary directly precedes Discussion/Conclusion.

## p. 16

References only.

## p. 17

Author biographies with portraits.

Large whitespace below the bios.
No scientific argument.

---

# 25. Caption design

Captions are generally concise and descriptive rather than argumentative.

Examples of caption jobs:
- identify the service scenario;
- name the convolution representation;
- identify the proposed overview;
- specify the varied kernel/model condition.

Strength:
the reader can identify the object quickly.

Weakness:
captions rarely state the result takeaway.

### Transfer judgment

For DQNGuard's reviewer-navigation goals, more interpretive captions may be preferable when a figure carries a critical claim.

Do not copy vCNN's caption minimalism mechanically.

---

# 26. Reviewer-question map

A skeptical reviewer can traverse the paper through a stable sequence.

1. **Why verify outsourced CNN inference?**
   - Intro / Fig. 1.

2. **Why not just use existing zk-SNARKs?**
   - Intro bottleneck / extreme VGG16 cost.

3. **What is the core new idea?**
   - Main Idea / Figs. 2–4.

4. **How is this different from prior verifiable neural networks?**
   - Related Work / Table I.

5. **What formal machinery is assumed?**
   - Preliminaries.

6. **How exactly is convolution represented and connected to other layers?**
   - IV-A/B.

7. **What is the full protocol?**
   - IV-C / Algorithm 1.

8. **Can inputs also remain private?**
   - IV-D.

9. **Is it actually zero-knowledge / knowledge sound?**
   - IV-E.

10. **Does the efficiency gain survive scale?**
    - V-A/B / Figs. 6–13 / Table II.

11. **What still costs too much?**
    - Discussion.

This navigability is one of the clearest reasons to retain vCNN as a craft exemplar.

---

# 27. DO EMULATE

1. **Build the Introduction as a narrowing chain rather than a background list.**
2. **Instantiate the abstract security problem with one concrete service/deployment scenario.**
3. **Eliminate the obvious/simple solution before introducing the proposed mechanism.**
4. **Expose the precise bottleneck with quantitative scale before presenting the fix.**
5. **Give the reader a conceptual “Main Idea” before a long prerequisite/formal section.**
6. **Order contributions by scientific dependency, not by manuscript chronology.**
7. **Centralize prerequisites so terminology does not drift later.**
8. **Use intuitive diagrams before dense formalism.**
9. **Let a mechanism overview explain how heterogeneous technical components connect.**
10. **Separate formal validity/security evidence from empirical performance evidence.**
11. **Use an algorithm as a compression surface when a full lifecycle/procedure is hard to hold in prose.**
12. **Increase realism progressively in evaluation rather than jumping straight to the largest case.**
13. **Keep repeated result encodings visually stable when only the experimental condition changes.**
14. **Use a compact final table to expose the complete gain/cost vector.**
15. **Disclose estimated or resource-limited comparisons explicitly.**
16. **Allow dense technical pages when the reader's cognitive task is formal reasoning; do not force decorative visuals.**
17. **Make reviewer obligations easy to locate.**

---

# 28. DO NOT EMULATE

1. Do not copy the high acronym density unless scientifically necessary.
2. Do not treat a long Preliminaries section as automatically good; vCNN earns it because the proof depends on those definitions.
3. Do not place formal prerequisites before the reader understands why they matter.
4. Do not copy the paper's occasionally awkward sentence surface.
5. Do not interpret the Best Paper award as evidence that every section is equally strong.
6. Do not use vCNN's Discussion as the model for DQNGuard's deployment/risk interpretation.
7. Do not hide limitations merely because vCNN lacks a dedicated Limitations section.
8. Do not end DQNGuard with a future-work sentence if a stronger significance landing is available.
9. Do not create a full page of plots unless a stable encoding lets the reviewer compare them quickly.
10. Do not use minimal captions when the figure needs to communicate an argumentative takeaway.
11. Do not use an “Organization” paragraph mechanically if section navigation is already obvious.
12. Do not create multiple formal theorem/proof surfaces for DQNGuard unless the scientific claim actually requires proof.

---

# 29. Provisional writing/composition heuristic candidates

These remain provisional until the full composition/writing exemplar stream is synthesized.

### CW-H1 — Opening paragraphs should narrow the problem one obligation at a time

vCNN:
application value → safety consequence → verification need → naive solution failure → cryptographic possibility → cryptographic cost → convolution bottleneck.

### CW-H2 — A concrete deployment/service scenario can make an abstract security property immediately legible

The AI-doctor example makes integrity, model privacy, input privacy, proof, and third-party verification tangible.

### CW-H3 — Give the reader the conceptual mechanism before forcing prerequisite mastery

“Main Idea” precedes the long Preliminaries section.

### CW-H4 — Contribution bullets should correspond to different scientific obligations

Representation, construction, security, implementation, and performance are distinct.

### CW-H5 — Centralize formal vocabulary

Dense terminology remains navigable because definitions live in one prerequisite block and names stay stable afterward.

### CW-H6 — Visual pacing can group cognitive modes

The paper deliberately groups:
orientation visuals → formal proof pages → empirical result pages.

Alternation is not required.

### CW-H7 — Intuitive representation diagrams can carry the transition into formal equations

Figs. 2–3 teach the algebraic transformation before the full cryptographic construction.

### CW-H8 — Separate “is it correct/secure?” from “is it practical?”

Security proofs finish before Experiment begins.

### CW-H9 — Evaluation can increase realism monotonically

Primitive convolution → controlled CNN → deeper CNN → canonical real models.

### CW-H10 — Stable result encodings reduce reader relearning cost

Repeated setup/prove/CRS visual grammar makes scaling evidence easier to compare.

### CW-H11 — A final summary table should expose gains and costs together

Table II includes verification time and proof size as well as proving/CRS improvements.

### CW-H12 — Award-level papers may still contain non-exemplary sections

The Discussion is useful but weaker than the Introduction/method staging.
Exemplar analysis must remain component-specific.

### CW-H13 — Negative evidence should be disclosed where it changes interpretation

Estimated baseline values, memory failures, proof-size differences, and FC overhead are not buried.

### CW-H14 — Dense formal pages are acceptable when the paper has already established reader orientation

Readability does not require a figure on every page.

### CW-H15 — Reviewer navigability is a technical-writing quality

Explicit section jobs reduce ambiguity about where claims are justified.

---

# 30. Specific transfer candidates for DQNGuard

These are craft candidates only, not final manuscript architecture.

## 30.1 Introduction funnel

Potential transferable pattern:

open-world RF detection value
→ fixed-surrogate feasibility from prior DQNGuard
→ deployment dependability problem created by surrogate dependence
→ why “choose a surrogate using true unknowns” is invalid
→ target-blind selection requirement
→ complementary geometry idea
→ evidence showing whether the dependence is reduced.

Exact wording/order remains unfrozen until writing-exemplar synthesis is complete.

## 30.2 Concrete scenario

vCNN's AI-doctor scenario suggests that DQNGuard may benefit from one concise deployment interpretation showing:

- candidate known behaviors;
- an unseen preliminary action;
- candidate surrogate behavior available during calibration;
- the true unknown remaining unavailable;
- operational consequence of choosing a poor surrogate.

This should be considered later, not drafted now.

## 30.3 Conceptual preview before detailed method

A short reader-facing selector overview may be valuable before formal confidence/feature geometry definitions.

The overview should answer:
- what needs to be chosen;
- what information is available;
- why two geometry views exist;
- what remains quarantined.

## 30.4 Reviewer-navigation separation

DQNGuard should make it easy to locate:
- fixed-surrogate failure evidence;
- information/quarantine contract;
- selector mechanism;
- replication/cross-fitting semantics;
- aggregate performance;
- residual failures;
- Known-rejection cost;
- generalization boundary.

## 30.5 Visual pacing

Do not force one visual every page.

A possible later rhythm could include:
- problem/architecture orientation;
- method/information-boundary prose and equations;
- concentrated Results visuals;
- interpretive Discussion.

This remains only a craft candidate.

---

# 31. Final craft verdict

**Why retain vCNN:**  
It is an excellent same-journal anchor for explaining a difficult mechanism without losing the reader. Its strongest reusable craft is the opening funnel, conceptual preview before prerequisites, scientific-dependency contribution ordering, formal-vs-empirical separation, and reviewer navigability.

**What not to overlearn:**  
Its sentence surface, acronym density, minimal captions, future-work-heavy Discussion, and weak explicit limitations treatment are not automatically exemplary.

**Best DQNGuard lesson:**  
A technically dense TDSC paper becomes readable when every block answers a prerequisite reviewer question in the right order. Clarity comes from dependency-aware sequencing, not simplification of the science.

---

# 32. Verification manifest

- exact published TDSC PDF: verified
- DOI: verified
- volume/issue/page range: verified
- PDF SHA-256: `1e283182ddaee734077465b5913d5cd1026127a8f2272661527dcd8431c7ecd3`
- Mathpix Markdown SHA-256: `38e297b98c42ff3f44b365994058c6a2ead51d988e82e3d55382d2ccd67cc977`
- PDF page count: 17
- exact PDF rendered locally at 200 DPI: verified
- every rendered page visually inspected individually: 17/17
- section hierarchy: verified
- Introduction/Main Idea/Contributions structure: verified
- Related Work / Table I rhetoric: verified
- Preliminaries structure: verified
- mechanism overview: verified
- Algorithm 1: verified
- formal theorem/security-proof block: verified
- Experiment structure: verified
- figures: 13, visually cross-checked
- tables: 2, visually cross-checked
- Discussion: verified
- Conclusion: verified
- page-by-page visual pacing: verified
- writing/composition protocol dimensions: completed

**CW-01 completion gate: PASS.**
