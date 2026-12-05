# 17 — AR-01 Reconciliation Candidate: CWoS Operational Framing

Status: **LOCKED / CLOSED — AR-01 COMPLETE — 2026-12-04**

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

## 8. Figure 1 decision — RESOLVED

Do **not** add the full CWoS / battlefield hierarchy to Fig. 1.

Use nested visual scope rather than another process node:

1. **Outer contextual frame / light background region**
   - label: **CWoS operational context**
   - optional subtitle: **time-sensitive cyber/EMS sensing and reasoning**
   - visually subordinate: light fill or thin/dashed boundary.

2. **Inner evaluated-system frame**
   - label: **RF preliminary-action sensing and open-world decision configuration**
   - contains two explicitly separated phases:

   **Pre-deployment configuration**
   - trained backbone / candidate-surrogate evidence;
   - confidence-space geometry + feature-space geometry;
   - geometry-adaptive surrogate selection;
   - selected surrogate;
   - DQNGuard calibration/configuration.

   **Live RF inference**
   - OTA RF window;
   - configured backbone + DQNGuard decision path;
   - known PA evidence or unknown behavior candidate.

   The geometry-adaptive selector is not part of the per-window live inference path.

3. **Downstream consumer**
   - one terminal box outside the inner evaluated-system frame but inside the outer operational-context frame:
     **downstream cyber/EMS reasoning**
   - receives known PA evidence / unknown behavior candidates.

This is the operational sandwich:
**CWoS context → pre-deployment configuration + live RF sensing → downstream cyber/EMS reasoning**.

The context frame must not look like a computational stage. A large ordinary process box labeled “CWoS” would incorrectly imply that DQNGuard directly computes or estimates a CWoS.

Panel A/B labels remain internal to the evaluated mechanism:
- Panel A: RF sensing / evidence origins;
- Panel B: geometry-adaptive surrogate selection / target-blind boundary.

### Prose / figure / caption division of labor

The **prose immediately before Fig. 1** owns the timing and scope semantics.

Preferred semantic form:
> After model training, surrogate selection is performed once as a pre-deployment configuration step. The selected surrogate determines the DQNGuard configuration used during live operation; incoming RF windows then follow the fixed calibrated inference path, without rerunning surrogate selection online.

The **figure** reinforces this by visibly separating:
- **Pre-deployment configuration**;
- **Live RF inference**.

The **caption** remains descriptive:
> Operationally situated DQNGuard workflow, separating pre-deployment surrogate configuration from live RF inference within the wider CWoS context. Known PA evidence and unknown behavior candidates feed downstream cyber/EMS reasoning.

Do not use the caption as the first place the reader learns:
- that surrogate selection is pre-deployment;
- that downstream reasoning is contextual;
- that the selector is not executed per live RF window.

Those semantics must already be established in prose.

## 9. QR-CWoS terminology caution

The final MILCOM paper uses **Quantifiable and Resilient Cyberspace Windows of Superiority (QR-CWoS)** as the project setting.

Current public Army/ARL sources independently verify the broader **Cyberspace Window of Superiority (CWoS)** concept and its tactical requirements.

Before publication prose treats “Quantifiable and Resilient” as an official doctrinal expansion, verify the source that owns that exact QR-CWoS formulation.

Until then:
- CWoS can be supported directly by Army/ARL sources;
- QR-CWoS can be presented as the research/project framing already used by the original DQNGuard study.

## 10. AR-01 disposition

**RESOLVED: ACCEPT WITH BOUNDED AMENDMENT**

Strengthen operational framing across Introduction, one compact Section II bridge, Discussion, and Conclusion.

Do not:
- add a new top-level section;
- broaden the evaluated system claim;
- clutter Fig. 1 by default;
- require new experiments.

This amendment reinforces the frozen architecture rather than replacing it.


## 11. Exemplar basis for the final figure/caption decision

The final treatment follows the analyzed exemplars rather than a generic diagram convention:

- **vCNN:** uses a service-scenario figure to make the larger application relation concrete, while information/privacy boundaries are established in nearby prose and formal sections. Its captions are concise; our writing audit explicitly concluded that DQNGuard may need a somewhat more interpretive caption because Fig. 1 carries a critical claim boundary.
- **Alert Alchemy:** its simplified NIDS/NIPS pipeline locates the focal object upstream of downstream consequences. The pipeline communicates operational placement visually without turning every contextual component into the study object.
- **RearView:** establishes operational threat context first, then gives the mechanism hero its own focused architecture figure. Security/design boundaries remain localized in text rather than overloaded into the architecture caption.
- **KARMA:** keeps its framework figure to the evaluated training-to-deployment lifecycle and places unevaluated interface/operational possibilities in Discussion, explicitly marking interface design outside scope there.
- **Invisible Finger:** distinguishes experimental instrumentation from actual attacker access through the threat-model/prose boundary rather than silently letting evaluation apparatus imply deployable capability.

Synthesis: use visual hierarchy to distinguish context from mechanism, one compact caption clause where misinterpretation is plausible, and full scope explanation in prose.


## 12. Final timing clarification

The figure and manuscript must never imply that geometry-adaptive surrogate selection is executed for every live RF window.

Frozen interpretation:
- backbone training occurs first;
- candidate-surrogate evidence is evaluated during pre-deployment configuration;
- the geometry-adaptive selector chooses which surrogate configuration to use;
- DQNGuard is calibrated/configured using that choice;
- deployment then runs the already configured RF inference path.

This distinction matters for operational interpretation:
the article currently makes **no measured claim** about the computational or energy cost of surrogate selection. Because selection is a pre-deployment configuration step, its cost must not be presented or interpreted as a per-window live inference cost.

Any future runtime/energy analysis should separately measure:
1. pre-deployment selector/configuration cost;
2. live per-window inference cost.

AR-01 is now fully closed at the architecture level.


## 13. Final exemplar-backed communication rule

AR-01 closes with the following hierarchy:

1. **Prose defines semantics.**
   - timing, information access, and evaluated scope are stated before the figure.
2. **Figure visualizes semantics.**
   - nested operational context plus explicit pre-deployment/live phases.
3. **Caption identifies the figure and reinforces the visible distinction.**
   - no legalistic disclaimer;
   - no first-time methodological clarification.

Exemplar basis:
- RearView and Perception-Aware localize security/design assumptions before method details;
- KARMA carries unevaluated operational/interface boundaries in prose/Discussion;
- vCNN uses concise descriptive captions and introduces service semantics in prose;
- Alert Alchemy uses system-context diagrams to show upstream/downstream relation without turning the caption into a scope statement.

This is the final AR-01 communication policy.


## 14. Heuristic promoted from AR-01

AR-01 produced a reusable cross-paper rule now frozen in:
- `09_COMPOSITION_WRITING_HEURISTICS.md` as **CW-S25 — Define semantics affirmatively before corrective negation**;
- `PROSE_STYLE_HEURISTICS.md` as **Define the positive system semantics before negating a misreading**;
- `11_TDSC_COMPOSITION_HEURISTICS.md` as **Semantic ownership across prose, figures, and captions**.

The final policy is:

**positive semantic definition in prose → visual reinforcement → concise caption → corrective negation only if a real ambiguity remains.**

This directly addresses both:
- the Fig. 1 pre-deployment/live-inference ambiguity;
- the prior manuscript's overuse of “this is not X; it is Y” rhetoric.

AR-01 is closed. Reopen only if later figure review reveals a concrete communication failure in the rendered artifact.
