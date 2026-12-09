# Archival Hero Figure Specification

## Status

**FROZEN concept specification; renderer not yet implemented.**

The new hero figure should adapt the successful MILCOM hero infrastructure rather than start from a blank design system.

Historical source:
`papers/milcom2026/figures/hero_figure/hero_dqnguard_pipeline_s22_tikz.tex`

The old figure is an excellent evidence-flow skeleton but is scientifically incomplete for the archival paper and contains obsolete `AvgPool(8192)` wording.

---

# 1. Figure job

A reader who has never read the original DQNGuard paper should understand:

1. what enters the RF model;
2. how multi-domain evidence is constructed;
3. what the PA backbone produces;
4. what a surrogate behavior does;
5. how candidate surrogates are evaluated without the true unknown;
6. why confidence-space and feature-space geometry are complementary;
7. how the geometry-adaptive selector chooses a surrogate;
8. how DQNGuard uses the selected surrogate while retaining a 5% known-rejection budget;
9. where the true target unknown enters **only for final evaluation**.

This is a method-orientation figure, not a results figure.

---

# 2. Core story

Left-to-right main flow:

### A. OTA RF window

`OTA RF Window`

small detail:
- WiFi / Bluetooth / Zigbee
- 32 ms / 400,000 complex I/Q samples if space permits

### B. Multi-domain representation

Show four representation groups:
- IQ
- FFT
- DCT
- polar magnitude / phase

Small process label:
**adaptive average pooling -> 16,384 samples**

The eight channels may be stated compactly as:
**8 channels: I/Q + FFT + DCT + polar**

Do not reproduce every numeric tensor shape unless it is visually useful.

### C. PA backbone

One compact block:
**8-branch PA CNN**

small detail:
- independent Conv1D branches
- fused embedding
- known-class logits

Outputs:
- softmax/confidence
- logits
- 256-D learned embedding
- predicted known PA

Do not draw every convolution layer in the hero.
The text can carry exact layer dimensions.

### D. Candidate surrogate configurations

A visually distinct stage:
**Candidate surrogate behaviors**

For a fixed target:
- four non-target candidates;
- target unknown visibly excluded/quarantined.

Show candidate surrogate evidence paired with known calibration evidence.

Key callout:
**Target-unknown samples unavailable during selection**

This should be one of the most visually obvious statements in the figure.

### E. Two geometric views

Parallel sub-blocks:

**Confidence-space geometry**
- top-1 confidence drop
- top-two gap drop
- entropy rise
- outputs confidence-geometry shift score

**Feature-space geometry**
- embedding centroid separation
- outputs feature-geometry margin

Each block nominates one candidate surrogate.

### F. Geometry-adaptive selection

Inputs:
- confidence-selector nomination;
- feature-selector nomination;
- confidence-geometry margin = top candidate score minus runner-up.

Decision:
- below threshold -> confidence-geometry nomination
- at/above threshold -> feature-geometry nomination

Small label:
**threshold fit on other target behaviors during cross-validation**

Do not show target outcomes flowing into the held-out decision.

Output:
**Selected surrogate configuration**

### G. DQNGuard decision layer

Retain the strongest old-hero abstraction:
1. predicted-class calibration;
2. guard evidence;
3. 5% known-rejection budget.

The selected surrogate provides proxy-open evidence.
Known calibration samples determine the final rejection threshold.

### H. Output

Binary split:
- Known PA evidence
- Unknown RF behavior

Downstream QR-CWoS / ATT&CK/EW context is optional.

For this archival paper, downstream boxes should be removed if they compete with the new surrogate-selection story.
The method is the priority.

---

# 3. True-target quarantine visualization

Recommended structure:
- a side/bottom red-outlined box labeled **Held-out target unknown**;
- dashed line blocked before selection/calibration;
- one dashed arrow entering only at **Final evaluation** after the selected surrogate and threshold are fixed.

Text callout:
**not used for surrogate selection or threshold fitting**

Avoid security/firewall iconography that creates another jargon term.

---

# 4. Inherited vs new content

Do not label panels “conference” and “journal.”

Instead use functional grouping.

Inherited DQNGuard:
- RF representations;
- PA backbone;
- DQNGuard open-set decision layer;
- 5% known-rejection budget.

Present contribution:
- candidate-surrogate evaluation;
- confidence-space geometry;
- feature-space geometry;
- geometry-adaptive selection;
- cross-target threshold fitting.

A subtle visual grouping or bracket may distinguish:
**DQNGuard evidence flow** and **Target-blind surrogate selection**
without publication-history labels.

---

# 5. Layout

Target:
- double-column;
- approximately 7.0–7.2 inches wide;
- approximately 2.8–3.4 inches high;
- vector TikZ/PDF.

Working regions:

1. RF observation + representations — 20%
2. PA backbone — 15%
3. candidate surrogate / geometry selection — 35%
4. DQNGuard decision + outputs — 30%

The selector region should be the visual center because that is the archival contribution.

Avoid making the figure so tall that it consumes most of a page.

---

# 6. Typography and labels

Use publication-facing dictionary only.

Allowed:
- Scan / Burst / Sustain / Hop / Replay
- confidence-space geometry
- feature-space geometry
- confidence-geometry margin
- 5% known-rejection budget
- selected surrogate
- target unknown

Forbidden:
- PA1 / PA2 / ...
- Rule B / Rule C in the final rendered version unless the manuscript deliberately retains those labels
- confidence_geometry_score
- sur_centroid_margin_median
- B/C gate
- p0t0
- 8192

---

# 7. Caption requirements

Caption should state:

- OTA RF observations are transformed into complementary signal representations and encoded by the PA backbone;
- candidate surrogate behaviors are compared using confidence-space and feature-space geometry;
- the adaptive selector chooses which geometry nomination to trust using a cross-target fitted confidence margin;
- the target unknown is unavailable during selection;
- the selected surrogate supports DQNGuard calibration while the final operating threshold preserves the 5% known-rejection budget.

Do not claim the hero figure itself is an evaluated result.

---

# 8. Implementation plan

1. Fork the existing s22 TikZ layout into the journal-extension figure directory.
2. Replace the obsolete `AvgPool(8192)` label with adaptive average pooling to 16,384.
3. Remove/de-emphasize downstream QR-CWoS boxes to recover horizontal space.
4. Expand the central region for surrogate candidates + two geometry views + adaptive selector.
5. Add held-out-target quarantine/evaluation side path.
6. Compile as standalone TikZ.
7. Render at manuscript scale and audit every label at 100% page zoom.
8. Insert only after the Methodology rewrite confirms the figure and prose use identical names.
