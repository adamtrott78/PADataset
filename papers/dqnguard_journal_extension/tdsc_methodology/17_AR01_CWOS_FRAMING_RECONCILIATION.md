# 17 — AR-01 Reconciliation Candidate: CWoS Operational Framing

Status: **PROPOSED — AWAITING USER REVIEW**

This note reconciles AR-01 against:
- the frozen TDSC architecture baseline;
- the final MILCOM DQNGuard framing;
- official/current Army and ARL CWoS definitions and tactical constraints;
- the user's expanded operational explanation.

No manuscript prose is rewritten by this file.

## 1. Core reconciliation

The user's expanded battlefield framing should **strengthen the article's motivation and significance**, but it should not turn the paper into an end-to-end autonomous-warfare architecture paper.

The correct abstraction is:

**time-sensitive cyber/EMS mission context**
→ **distributed RF sensing / preliminary-action evidence**
→ **edge classifier produces known evidence or explicit unknown**
→ **downstream reasoning/fusion can use or preserve that evidence**
→ **DQNGuard improves the trustworthiness of this sensing/triage layer**
→ **this article improves DQNGuard's reliability by removing dependence on a lucky fixed surrogate**.

This retains the user's core motivation while preserving the established scientific claim boundary.

## 2. What official CWoS sources support

Use the official concept:
a CWoS is limited in time and scope and permits secure/reliable friendly mission execution without prohibitive interference from the cyberspace domain.

Operationally relevant properties supported by current Army/ARL sources:
- tactical commanders need to identify/predict/create or exploit such windows;
- useful estimates must be updated rapidly;
- uncertainty must be explicit;
- different information sources must be fused defensibly;
- methods must be modular;
- methods must be feasible with limited analytic resources at the tactical edge.

These points strongly support DQNGuard's role as an upstream, uncertainty-preserving RF evidence source.

## 3. What should NOT be claimed

Do not state that a CWoS guarantees:
- no eavesdropping;
- no interception;
- no alteration;
- no adversary observation;
- perfect confidentiality/integrity.

Do not state that DQNGuard:
- creates a CWoS by itself;
- performs complete battlefield reasoning;
- selects military courses of action;
- implements an autonomous command hierarchy;
- performs final semantic ATT&CK/EW labeling;
- validates an LLM-based battlefield reasoning architecture.

Those may be plausible downstream contexts, but they are not evaluated capabilities.

## 4. How much of the user's hierarchical-AI framing should enter the article

### Preserve the functional idea

Use a generic, defensible architecture:
- resource-constrained edge sensing;
- local low-latency inference;
- evidence passed to downstream fusion/reasoning systems;
- higher-level reasoning may combine many heterogeneous evidence sources.

### Do not over-specify the implementation

Avoid unsupported claims that:
- the high-level model is necessarily an LLM;
- the hierarchy has one exact tree structure;
- autonomous vehicles or torpedoes are the evaluated deployment;
- the system executes fully autonomous battlefield operations.

Those details can distract reviewers and create citation/evidence obligations unrelated to the paper.

## 5. Strongest operational argument for DQNGuard

The article should explicitly distinguish two harmful upstream errors.

### False known assignment of novel behavior

A closed-set classifier forces an unseen RF behavior into the known taxonomy.

Operational consequence:
downstream systems receive a semantically specific piece of evidence that the edge model did not actually know.

The key problem is **information corruption**, not merely local classification error.

### Excessive unknown rejection of known behavior

An open-set mechanism can avoid false known assignment by rejecting aggressively, but excessive rejection removes legitimate known evidence from the downstream channel.

Operational consequence:
downstream reasoning loses useful precursor evidence.

Therefore:
- Unknown F1 measures the ability to identify unseen behavior;
- Known rejection measures the cost paid in lost known evidence;
- OSR macro-F1 summarizes joint behavior.

This gives Known rejection a direct CWoS/mission-information interpretation without inventing new metrics.

## 6. Extension-specific framing

The original MILCOM paper already established:
- DQNGuard as an RF sensing/triage layer for QR-CWoS;
- explicit known/unknown routing;
- the claim boundary that it is not the entire response system;
- target-dependent surrogate calibration;
- principled surrogate selection as future work.

The TDSC article should therefore **not simply repeat the same CWoS motivation at greater length**.

The archival extension should sharpen the chain:

1. CWoS makes time-sensitive, trustworthy edge evidence valuable.
2. Original DQNGuard provided an explicit unknown channel under a known-rejection budget.
3. The original Target–Surrogate Matrix exposed a reliability dependency in that channel.
4. The present article turns that unresolved dependency into a target-blind surrogate-selection problem.
5. Confidence-space and feature-space geometry provide complementary evidence for solving it.
6. Geometry-adaptive selection makes the DQNGuard sensing layer less dependent on a favorable surrogate while preserving known evidence.

This makes the wider framing support the **new contribution**, rather than compete with it.

## 7. Architecture amendments proposed

No new top-level section.

### Section I — Introduction
Strengthen the first 2–3 paragraphs:
- cyber/EMS operations depend on timely trustworthy evidence;
- CWoS are limited and time-sensitive;
- tactical/edge reasoning requires rapid, resource-conscious evidence generation;
- RF preliminary actions are one low-level evidence stream;
- forced closed-set labeling can inject false semantics upstream;
- explicit unknown routing preserves ambiguity.

Then transition to original DQNGuard and the surrogate-dependence problem.

### Section II — Background and Surrogate-Selection Problem
Add a compact **operational role / information flow** paragraph:
- DQNGuard sits at the sensing/triage layer;
- known PA evidence moves downstream;
- unknown windows are preserved for later analysis/label-making;
- the article evaluates this layer, not downstream reasoning.

Do not create a long battlefield-AI architecture subsection unless later evidence shows it is needed.

### Section VII — Discussion
Add operational interpretation:
- low Known rejection preserves useful upstream evidence;
- target-blind selection is compatible with deployment because the true unknown is unavailable by definition;
- geometry selection occurs before live target-unknown evaluation, so the new selection logic does not require observing future unknown behavior.

Do not claim measured runtime/energy advantages without data.

### Section VIII — Conclusion
Return explicitly to the CWoS motivation:
more dependable unknown handling and preservation of known evidence improve the quality of RF evidence available to time-sensitive downstream cyber/EMS reasoning.

## 8. Figure 1 decision

Baseline recommendation:
**do not add the full CWoS / battlefield hierarchy to Fig. 1.**

Fig. 1's primary job is already difficult:
- evidence origin;
- two geometries;
- adaptive switching;
- target-blind information boundary.

Possible minimal contextual cue during figure review:
one small terminal box such as
**“downstream cyber/EMS reasoning”**
after known/unknown outputs.

Do not add:
- commander hierarchy;
- LLM blocks;
- autonomous vehicle tree;
- CWoS estimation pipeline;
unless the figure remains immediately legible and the cue has a unique job.

## 9. QR-CWoS terminology caution

The final MILCOM paper uses **Quantifiable and Resilient Cyberspace Windows of Superiority (QR-CWoS)** as the project setting.

Current public Army/ARL sources independently verify the broader **Cyberspace Window of Superiority (CWoS)** concept and its tactical requirements.

Before publication prose treats “Quantifiable and Resilient” as an official doctrinal expansion, verify the source that owns that exact QR-CWoS formulation.

Until then:
- CWoS can be supported directly by Army/ARL sources;
- QR-CWoS can be presented as the research/project framing already used by the original DQNGuard study.

## 10. Recommended AR-01 disposition

**ACCEPT WITH BOUNDED AMENDMENT**

Strengthen operational framing across Introduction, one compact Section II bridge, Discussion, and Conclusion.

Do not:
- add a new top-level section;
- broaden the evaluated system claim;
- clutter Fig. 1 by default;
- require new experiments.

This amendment reinforces the frozen architecture rather than replacing it.
