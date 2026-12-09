# DQNGuard Paper-Facing Dictionary

## Purpose

Translate internal research-system vocabulary into stable archival-paper terminology.

Status values:
- **FROZEN** — use consistently now.
- **WORKING** — semantically preferred but may receive a final naming polish before manuscript rewrite.
- **INTERNAL ONLY** — never expose as the main reader-facing label.

---

## Preliminary-action identities

| Internal | Paper-facing | Status |
|---|---|---|
| `PA1` | Scan | FROZEN |
| `PA2` | Burst | FROZEN |
| `PA3` | Sustain | FROZEN |
| `PA4` | Hop | FROZEN |
| `PA8` | Replay | FROZEN |

Never write mixed forms such as “Hop/PA4” in the main article.

---

## Core open-set roles

| Concept | Paper-facing term | Definition | Status |
|---|---|---|---|
| true held-out class | **target unknown** / **target behavior** | The PA withheld as the genuinely unseen class for evaluation. Its samples/outcomes are unavailable to surrogate selection. | FROZEN |
| external proxy open class | **surrogate behavior** / **surrogate-open behavior** | A different PA withheld from the known classes and used as proxy open evidence for DQNGuard calibration/selection. | FROZEN |
| one allowed proxy | **candidate surrogate** | One of the four non-target PAs eligible to serve as surrogate evidence for a fixed target. | FROZEN |
| remaining classes | **known classes** / **known behaviors** | The three PAs retained as the closed-set classification taxonomy for one target–surrogate configuration. | FROZEN |

First Methodology definition must state plainly:

> The target unknown is quarantined from surrogate selection. Candidate surrogates are scored using only known and surrogate-side evidence; target-unknown samples and target outcomes are revealed only after the surrogate decision is fixed for evaluation.

---

## Known-rejection operating point

| Internal/project phrase | Paper-facing | Status |
|---|---|---|
| known budget / known-budgeted | **known-rejection budget** | FROZEN |
| known-only threshold | **known-calibrated rejection threshold** when clarity requires | WORKING |
| `known_budget=0.05` | **5% known-rejection budget** | FROZEN |
| held-out observed reject fraction | **known rejection (KR)** | FROZEN |

Important distinction:
- the 5% budget is a calibration target;
- realized held-out KR is an observed test metric.

Do not imply the calibration budget guarantees exactly 5% held-out rejection.

---

## Metrics

| Internal | Paper-facing | Short form | Status |
|---|---|---|---|
| `unknown_f1` | Unknown F1 | U-F1 | FROZEN |
| `known_reject_rate` | Known rejection | KR | FROZEN |
| `osr_macro_f1` | OSR macro-F1 | OSR macro-F1 | FROZEN |

Prefer full labels in tables/axes when they fit.

---

## Replication terminology

Exact semantics are frozen in `REPLICATION_SEMANTICS.md`.

| Internal | Paper-facing | Status |
|---|---|---|
| `p0t0` | reference replication | FROZEN |
| `p1t0` | partition replication 1 | FROZEN |
| `p2t0` | partition replication 2 | FROZEN |
| `p3t0` | partition replication 3 | FROZEN |
| `p4t0` | partition replication 4 | FROZEN |
| `p0t1` | training-seed replication on the reference partition | FROZEN |
| six-rep | six robustness replications | FROZEN |
| target×rep group | target–replication case, only if a compact noun is unavoidable | WORKING |
| decision group | surrogate-selection case, after defining its four candidates | WORKING |

Preferred prose is usually more explicit than either compact noun:
> “for each target behavior under each of the six robustness replications...”

---

## Confidence-space selector

Internal project identity:
- Rule B
- `confidence_geometry_score`

Paper-facing semantics:

### **confidence-geometry shift score**
For one candidate surrogate, sum standardized changes in:
- top-1 class confidence drop;
- top-two confidence-gap drop;
- predictive entropy rise.

A larger score indicates a stronger open-like change in classifier confidence geometry.

### **confidence-geometry selector**
Chooses the candidate surrogate with the largest confidence-geometry shift score.

Status:
- semantic names **WORKING / preferred**
- implementation names **INTERNAL ONLY**

Do not print `confidence_geometry_score` in the article.

---

## Feature-space selector

Internal project identity:
- Rule C
- `sur_centroid_margin_median`

Paper-facing semantics:

### **feature-geometry margin**
Median centroid-margin of surrogate calibration samples relative to the known-class embedding geometry. Larger values indicate stronger separation from the known feature manifold.

### **feature-geometry selector**
Chooses the candidate surrogate with the largest feature-geometry margin.

Status:
- semantic names **WORKING / preferred**
- implementation names **INTERNAL ONLY**

Do not print `sur_centroid_margin_median` in the article.

---

## Adaptive selector

Internal:
- Rule-B top1-minus-top2 margin
- `Frozen_BC_margin_gate_v1`
- B/C gate

Paper-facing working names:

### **confidence-geometry margin**
Difference between the largest and second-largest confidence-geometry shift scores among the four candidate surrogates.

### **geometry-adaptive surrogate selector**
Uses the confidence-geometry margin to choose between:
- the confidence-geometry selector; and
- the feature-geometry selector.

Frozen direction from the evaluated gate:
- confidence-geometry margin **below** the fold-fit threshold -> use the confidence-geometry selector;
- margin **at or above** the threshold -> use the feature-geometry selector.

This threshold is fit without using outcomes from the held-out target.

Status: **WORKING / preferred** until the new hero/gate figure validates readability.

Avoid inventing an acronym unless it materially reduces prose.

---

## Calibration-recall baseline

Internal:
- Rule A

Exact score:
- candidate surrogate's calibration-open recall at the threshold calibrated from known samples;
- higher is better.

Plain-language interpretation:
> For each candidate surrogate, measure the fraction of its calibration samples that would be rejected as unknown at the known-calibrated threshold, then select the candidate with the highest recall.

Working paper-facing name:
**surrogate-recall baseline**

Status: **WORKING**

Policy:
- treat this as a selector baseline unless a later narrative audit establishes a methodological role;
- do not force the final method into an A/B/C naming scheme merely because this baseline exists.

---

## Retrospective upper bounds

Internal | Preferred reader-facing term | Meaning
---|---|---
`BC_retrospective_meta_oracle` | **retrospective best geometry selector** | After observing outcomes, choose whichever of the confidence-geometry or feature-geometry selectors achieved higher U-F1.
`Full_four_surrogate_oracle` | **retrospective best surrogate** | After observing outcomes, choose the highest-U-F1 candidate among all four surrogates.

Status: **WORKING / preferred**

At first use, label both as **non-deployable retrospective upper bounds**.

Avoid “meta-oracle.”

---

## DQN-IDS comparator

Internal:
- DQN-IDS-style
- RF-adapted DQN-IDS-style

Preferred first definition:

> **RF-adapted DQN-IDS decision head**, based on the confidence-state DQN formulation of Tiwari et al.

Preferred subsequent table/prose label:
**RF-adapted DQN-IDS**

Status: **WORKING / preferred**

The paper must explicitly say that this is an adaptation to the common RF backbone evidence, not a literal reproduction of the original IIoT deployment.

---

## Prior/current study naming

| Intended referent | Use | Avoid |
|---|---|---|
| prior paper as publication | **the original DQNGuard study [ref]** | conference study |
| fixed Scan result | **the original fixed-Scan evaluation** | conference result |
| old 20-cell transfer matrix | **the original Target–Surrogate Matrix** | old conference evidence |
| present 120-case analysis | **the present robustness study** / **expanded robustness study** | journal evidence |
| current selector | **geometry-adaptive surrogate selector** (working) | journal method |
| current paper | **the present study / this article** when needed | journal paper as an adjective everywhere |

---

## Data/model terms

| Internal / old wording | Paper-facing | Status |
|---|---|---|
| `cache_len=16384` | feature sequence length of 16,384 samples after adaptive average pooling | FROZEN |
| 8,192 accepted-paper wording | historical record only; not current paper truth | INTERNAL ONLY |
| `[B,8,L]` | eight-channel input tensor comprising IQ, FFT, DCT, and polar representations | FROZEN |
| `SplitOutputs.features` | 256-dimensional learned embedding | FROZEN |
| `best_model.pt` | selected backbone checkpoint | INTERNAL ONLY in article |

---

## Banned reader-facing strings

Main manuscript audit should normally return zero hits for:
- `PA1`, `PA2`, `PA3`, `PA4`, `PA8`
- `p0t0`, `p1t0`, `p2t0`, `p3t0`, `p4t0`, `p0t1`
- `confidence_geometry_score`
- `sur_centroid_margin_median`
- `Frozen_BC_margin_gate_v1`
- `target×rep`
- `six-rep`
- `B/C meta-oracle`
- `DQN-IDS-style`
- `known-budgeted`
- `journal evidence`
- `journal method`
- `journal problem`
- `journal performance claims`
