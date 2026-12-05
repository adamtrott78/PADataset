# 23 — Figure 1 Component Review

Status: **DRAFT CANDIDATE — USER REVIEW REQUIRED**

Component:
**Figure 1 — operationally situated DQNGuard configuration and live-inference lifecycle**

Purpose:
construct Figure 1 as one reviewer-facing system:
**prose introduction → visual → caption → interpretation**.

This candidate implements the locked AR-01, AR-07, AR-09, AR-12, and AR-13 decisions.

---

# 1. Reviewer-facing job

After reading this component, a reviewer should be able to answer:

1. What happens before deployment?
2. What happens for each live RF window?
3. Where do confidence-space and feature-space geometry enter?
4. What information from the future/current target unknown is unavailable during selection?
5. What historical supervision is allowed for the cross-target switch?
6. What leaves the evaluated system and enters the broader CWoS context?

If the figure cannot answer these questions without reconstructing implementation details, it fails review.

---

# 2. Important correction to the previous hero

The previous v2 hero visually implied:

**one PA backbone → four surrogate candidates**.

The frozen experimental design is more precise:
candidate surrogate choices correspond to **candidate configurations** with the candidate surrogate withheld as proxy-open evidence and the remaining behaviors forming the closed known set for that configuration.

Figure 1 v3 therefore uses:
**Candidate surrogate configurations**
rather than routing four surrogate behaviors out of one shared backbone.

This prevents the visual from asserting a shared-backbone protocol that the experiment did not use.

---

# 3. Placement

Preferred manuscript location:
**Section III — Background and Surrogate-Selection Problem**, after the target-blind lifecycle has been defined and before the formal surrogate-selection problem is developed in detail.

The figure should not be the first place the reader learns:
- surrogate selection is pre-deployment;
- the switch is cross-target learned;
- current-target outcomes are unavailable;
- downstream cyber/EMS reasoning is contextual.

---

# 4. Prose immediately before Figure 1

Draft semantic version:

> Figure 1 separates the evaluated lifecycle into pre-deployment configuration and live RF inference. Before deployment, a finite labeled surrogate pool defines candidate configurations in which each candidate behavior is withheld from closed-set backbone training and used as proxy-open evidence, while checkpoint selection uses known-validation evidence only. Confidence-space and feature-space geometry independently nominate candidate surrogates, and a cross-target switching rule learned from other historical target behaviors determines which nomination is used. No samples, labels, or outcomes from the future target unknown influence this choice. The selected surrogate configuration is then used to calibrate DQNGuard. During live operation, incoming RF windows follow the resulting fixed backbone and DQNGuard path.

Writing obligations:
- positive semantics first;
- no “this is not X” opening;
- define historical other-target supervision explicitly;
- do not imply selector execution per live RF window.

---

# 5. Visual architecture

## Outer scope

Light/dashed frame:
**CWoS operational context**
with subordinate subtitle:
**time-sensitive cyber/EMS sensing and reasoning**.

This is context, not a computational stage.

## Inner evaluated-system frame

Label:
**Evaluated RF preliminary-action sensing and open-world decision system**

Two explicit lifecycle bands.

### A. Pre-deployment configuration

Pipeline:

**Candidate surrogate configurations**
→ complementary geometry views
→ **geometry-adaptive selector**
→ **selected deployment configuration**

The final configuration box combines the selected surrogate choice with DQNGuard calibration so the figure does not over-fragment the pre-deployment pipeline.

Candidate-configuration box explicitly states:
- finite labeled proxy-open pool;
- candidate withheld from closed-set training.

Two geometry experts:

**Confidence-space geometry**
- top-1 confidence;
- top-two gap;
- entropy.

**Feature-space geometry**
- separation from known centroids.

Cross-target switch input:
**switch θ fit on other historical targets**.

This is shown as a dashed fitting input rather than live evidence.

### Target-blind boundary

A visually separate dashed banner states:

**Future target unknown unavailable during configuration — samples, labels, and outcomes appear only after the choice is fixed.**

It is a boundary condition, not a routed signal.

### B. Live RF inference

Pipeline:

**OTA RF window**
→ **IQ / FFT / DCT / polar**
→ **configured RF decision path** (selected PA backbone + DQNGuard)
→ **Known PA evidence** OR **Unknown behavior candidate**.

A dashed configuration arrow connects the selected deployment configuration to the fixed live decision path.

This makes the configuration/live relationship visible without putting the selector in the live path.

## Downstream context

Outside the evaluated-system frame but inside CWoS context:

**Downstream cyber/EMS reasoning**
- fusion;
- interpretation;
- response support.

Both known evidence and unknown candidates feed this contextual consumer.

---

# 6. Caption draft

> **Fig. 1. DQNGuard configuration and live-inference lifecycle within the CWoS operational context.** Pre-deployment, candidate surrogate configurations are evaluated through complementary confidence-space and feature-space geometry, and a cross-target switch selects the surrogate used to calibrate DQNGuard without access to the current target unknown. Live RF windows then follow the fixed selected backbone and DQNGuard path to produce known PA evidence or unknown behavior candidates for downstream cyber/EMS reasoning.

Caption role:
- identify the two lifecycle phases;
- identify the two geometry views;
- reinforce the target-blind boundary;
- identify the two live outputs and contextual downstream consumer.

The caption does not own the first-time lifecycle explanation.

---

# 7. Prose immediately after Figure 1

Draft semantic version:

> Figure 1 separates configuration workload from the live sensing path. Geometry scoring, surrogate selection, and DQNGuard calibration are completed before deployment, while live windows use only the selected backbone and calibrated decision layer. The switching rule is learned across historical target behaviors but is applied without samples, labels, or outcomes from the current target unknown. The resulting known PA evidence and unknown behavior candidates are the evaluated outputs passed into the broader CWoS reasoning context.

This paragraph should transition directly into the formal surrogate-selection problem.

---

# 8. Figure-review checklist

A reviewer should infer from the figure itself:

- two lifecycle phases exist;
- geometry-adaptive selection belongs only to pre-deployment configuration;
- confidence and feature geometry are parallel/complementary;
- the switch has historical cross-target training input;
- the future/current target is excluded from the choice;
- the selected configuration determines the live path;
- live inference produces known evidence or an unknown candidate;
- downstream CWoS reasoning lies outside the evaluated mechanism.

A reviewer should **not** infer:

- one shared backbone was used to evaluate every candidate surrogate;
- current-target outcomes train the selector;
- the geometry selector runs per live RF window;
- DQNGuard implements downstream cyber/EMS reasoning;
- DQNGuard creates or estimates a CWoS;
- the paper evaluates an end-to-end battlefield reasoning system.

---

# 9. Open rendering questions only

The following remain visual-design decisions, not scientific architecture questions:

- exact horizontal spacing;
- whether the two geometry boxes should be centered or slightly staggered;
- whether the CWoS outer frame should use a dashed border or only a light background;
- whether the downstream consumer sits at far right or below the live outputs;
- exact color palette and typography;
- final two-column height.

No scientific semantics should change during rendering without reopening the corresponding architecture item.


---

# 10. First render self-review

The initial v3 render was inspected before user review.

Corrections already applied:
- removed the old visual implication that one backbone feeds all surrogate candidates;
- simplified the candidate-configuration box to prevent text overload;
- combined selected-surrogate choice and DQNGuard calibration into one **Selected deployment configuration** box;
- combined the selected backbone and configured DQNGuard into one **Configured RF decision path** box for live inference;
- removed dataset-specific sample-count clutter from the OTA box;
- replaced awkward automatic word breaks with explicit layout;
- retained the cross-target switch as a dashed fitting input rather than live evidence;
- retained the target-unknown boundary as a banner rather than a routed data object;
- kept downstream cyber/EMS reasoning outside the evaluated-system frame but inside the CWoS context.

Reproducible publication candidate: `figures/hero_dqnguard_geometry_pipeline_v4.tex`.

Current self-assessment:
- the lifecycle split is immediately legible;
- the two geometries dominate the pre-deployment selection story;
- the target-blind boundary is visible without becoming the main visual;
- the live path is substantially simpler than v2;
- the outer CWoS context is subordinate to the evaluated mechanism.

No component is locked until user review.


---

# 11. Reproducibility / publication asset rule

The image-generation preview used during rapid visual iteration is **not** a publication asset.

The reproducible publication candidate is:
- source: `figures/hero_dqnguard_geometry_pipeline_v4.tex`;
- output: `figures/hero_dqnguard_geometry_pipeline_v4.pdf`;
- build contract: `figures/README.md`.

This deliberately mirrors the final MILCOM hero workflow:
standalone TikZ source compiled to vector PDF, with the manuscript including the PDF through `\includegraphics`.

The target-unknown banner remains semantically required but its exact visual treatment is now also recorded as advisor question AQ-04.


---

# 12. Build verification

The authoritative Figure 1 source was compiled successfully with the documented standalone-TikZ command:

```bash
latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error \
  hero_dqnguard_geometry_pipeline_v4.tex
```

Verified outputs:
- vector PDF generated successfully;
- review PNG generated from the PDF;
- no image-generation output is required for publication.

The final MILCOM DQNGuard hero used the same publication pattern:
- standalone TikZ source: `papers/milcom2026/figures/hero_figure/hero_dqnguard_pipeline_s22_tikz.tex`;
- compiled vector asset: `hero_dqnguard_pipeline_s22_tikz.pdf`;
- manuscript inclusion: `\includegraphics[width=\textwidth]{figures/hero_figure/hero_dqnguard_pipeline_s22_tikz.pdf}`.

Therefore the TDSC Figure 1 reproducibility contract intentionally mirrors the already successful MILCOM workflow.


---

# 13. Regression correction from reproducible v4 comparison

User compared the earlier high-quality preview against the first reproducible v4 render and identified four concrete regressions.

Corrections now applied in the authoritative TikZ source:

1. **Pre-deployment label clearance**
   - expanded the overall/evaluated-system height;
   - enlarged the pre-deployment region vertically;
   - moved the internal geometry objects downward relative to the phase label.

2. **Cross-target switch → selector routing**
   - restored a real vertical gap between the switch box and geometry-adaptive selector;
   - restored the compact two-line switch label;
   - the dashed arrow now has a visible run/tail and is not overlaid on either box.

3. **Confidence/feature geometry separation**
   - confidence-space geometry moved upward;
   - feature-space geometry moved downward;
   - a visible vertical gap now separates the two expert boxes.

4. **Selected deployment configuration → live path**
   - preserved a three-segment dashed route:
     descend from deployment configuration → horizontal turn through the whitespace corridor above the live outputs → vertical descent directly into the configured RF decision path;
   - the horizontal joint is no longer crowded against the Known PA evidence box.

5. **Vertical-space economy**
   - reduced bottom margins between outer context, evaluated-system frame, and live-inference region;
   - reassigned that reclaimed space to pre-deployment configuration.

The target-unknown banner itself was deliberately **not** redesigned during this correction. Its visual treatment remains deferred under AQ-04 so immediate geometry defects can be judged independently first.

Latest standalone TikZ compile after these corrections: **PASS**.
