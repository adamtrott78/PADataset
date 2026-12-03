# Recomposed Article Architecture

## Working target

Natural complete article: approximately 11–13 IEEE two-column pages including references.

Do not compress for the former IoT-J eight-page concern.

The architecture must make the development beyond the original DQNGuard paper obvious through:
- stronger self-contained exposition;
- finalized and target-quarantined training protocol;
- replicated robustness analysis;
- geometry-adaptive surrogate selection;
- leakage-safe cross-target threshold fitting;
- tail-risk analysis;
- public reproducibility/data release.

---

# Section I — Introduction

**Baseline quality: preserve.**

Targeted later edits only:
- original DQNGuard naming;
- remove “journal” adjectives;
- sharpen anti-reheated development statement using the exact original/current study comparison;
- update contributions to geometry framing;
- update RQs only if final terminology requires it.

Do not rewrite now.

---

# Section II — Related Work

**Baseline quality: preserve.**

Targeted later edits:
- rename DQN-IDS comparator professionally;
- make VarMax surrogate-all connection explicit enough to support Discussion;
- remove “present journal question” phrasing;
- venue-specific additions only if final TSP/TDSC fit requires.

---

# Section III — Methodology

This is the first section to rewrite after the reader interface is frozen.

Proposed subsections:

### A. DQNGuard RF Evidence Flow

Explain:
- PA task;
- OTA window;
- IQ/FFT/DCT/polar;
- adaptive average pooling to 16,384;
- eight-branch CNN;
- logits / confidence / 256-D embedding;
- DQNGuard known/unknown routing;
- 5% known-rejection budget.

Use hero figure here.

### B. Surrogate-Open Calibration and Target Quarantine

Plain-language definition:
- target unknown;
- candidate surrogate;
- three known classes for one candidate configuration;
- why proxy-open evidence is needed;
- target unknown unavailable during selection.

Formal target/candidate notation only after prose.

### C. Target-Blind Surrogate Evidence

#### Surrogate-recall baseline
Only if retained as baseline.

#### Confidence-space geometry
Define shift score and selector.

#### Feature-space geometry
Define centroid-margin score and selector.

Explain why the two views are complementary.

### D. Geometry-Adaptive Surrogate Selection

- confidence-geometry margin;
- low-margin -> confidence-space nomination;
- high-margin -> feature-space nomination;
- intuitive interpretation;
- equation.

### E. Cross-Target Threshold Fitting

Retain outer leave-one-target-out logic.

Use real names and six target-specific folds conceptually; do not list six replication IDs.

Explicitly state:
- all six cases for held-out target excluded from threshold fitting;
- target samples/outcomes unavailable;
- other four target behaviors provide supervised expert-choice labels;
- held-out threshold fixed before evaluation.

### F. Retrospective Upper Bounds

Define:
- retrospective best geometry selector;
- retrospective best surrogate.

One short subsection, after deployable method.

---

# Section IV — Experimental Design

This section should be substantially rebuilt.

Proposed subsections:

### A. OTA Corpus and Capture Configuration

Include:
- WiFi/Bluetooth/Zigbee;
- Scan/Burst/Sustain/Hop/Replay;
- two Ettus USRP N210 SDRs;
- capture parameters already frozen;
- 400,000 complex samples / 32 ms;
- preprocessing/transform details only as needed beyond Methodology.

### B. Original DQNGuard and Present Robustness Protocol

Use compact study-evolution table.

Explain:
- original fixed-Scan role;
- original TS matrix role;
- present finalized/tuned target-quarantined protocol;
- why present evidence is not a naïve repeat.

Do not expose historical mistake narrative.

### C. Target–Surrogate Robustness Design

- 20 ordered directions;
- four candidate surrogates per target;
- five partition realizations + one training-seed replication;
- 120 cases.

Explain replication semantics accurately.

### D. Compared Decision Heads and Surrogate Selectors

- DQNGuard;
- RF-adapted DQN-IDS;
- VarMax;
- random surrogate expectation;
- surrogate-recall baseline;
- confidence-geometry selector;
- feature-geometry selector;
- geometry-adaptive selector;
- retrospective upper bounds.

### E. Metrics and Statistical Reporting

Preserve current strong metric paragraph.

Report:
- Unknown F1;
- Known rejection;
- OSR macro-F1;
- mean/sample SD;
- 95% CIs for final selector;
- rank/regret where relevant.

---

# Section V — Results

Retain four-RQ sequence.

### RQ1 — Surrogate sensitivity

Primary visual:
- DQNGuard target–surrogate heatmap.

Narrative:
- direct answer;
- strongest/weakest pairings;
- partition/training replications show structural effect is larger than seed-only variation;
- no “journal problem” language.

### RQ2 — Method robustness and operating cost

Visual/table:
- alternate-method two-panel directional heatmaps;
- exact method summary table.

Narrative:
- U-F1 and KR co-equal;
- OSR macro-F1 joint system summary;
- no aggregate bar chart;
- explain DQN-IDS adaptation boundary compactly;
- distinguish original/current study identities only where necessary.

### RQ3 — Target-blind surrogate selection

Table:
- selector summary.

Visual:
- geometry-adaptive regime map.

Narrative:
- baseline selectors establish available target-blind signal;
- confidence and feature geometry cover complementary regimes;
- state cross-fitting before performance;
- report all three final-selector CIs:
  - U-F1 0.9104 [0.8696, 0.9512]
  - KR 0.0562 [0.0539, 0.0584]
  - OSR macro-F1 0.9039 [0.8771, 0.9307]

### RQ4 — Tail risk and residual failure

Primary visual:
- residual-risk target × replication matrix.

Optional compact visual:
- regret distribution.

Narrative:
- 7 severe feature-selector losses all avoided by switching to confidence geometry;
- Burst routes to confidence geometry under all six robustness replications;
- training-seed Hop catastrophe avoided;
- Hop Partition 1 remains largest residual adaptive-selector miss;
- typical regret low/median zero;
- selector reduces risk without claiming universal optimality.

---

# Section VI — Discussion and Limitations

Proposed subsections:

### A. Surrogate dependence as a structural RF OSR problem

Interpret RQ1/replications.

### B. Complementary confidence and feature geometry

This is the conceptual center of Discussion.

Explain:
- why confidence geometry can work when embedding centroids are messy;
- why feature geometry can rescue confidence-representation failure regimes;
- why the margin provides a target-blind switching signal.

### C. Known-Rejection Operating Cost

Preserve strong current discussion.

### D. Leakage and Deployment Boundary

Preserve/tighten current section.

### E. Relationship to VarMax Surrogate-All

Preserve, after VarMax mechanism has been adequately explained earlier.

### F. Limitations and Future Work

Consolidate current F/G.
Use plain nouns and real behavior names.
No lettered pseudo-list punctuation artifacts.

### G. Data and Code Availability

Short article-facing statement only:
- public repository URL;
- dataset/Kaggle URL when available;
- public reproduction entrypoint.

No CSV/JSON/SHA/runtime bookkeeping.

---

# Section VII — Conclusion

Approximately 2–3 substantive paragraphs.

1. exact problem and evidence;
2. geometry-adaptive solution and operating-cost result;
3. significance.

Limitations can be referenced briefly but should not be the last thought.

Target final idea:
**target-blind complementary geometry turns surrogate choice from a hidden dependency into an explicit and auditable component of open-world RF detection.**

Do not use “The result is therefore X, not Y.”

---

# Working page budget

| Content | Target pages |
|---|---:|
| Abstract + Introduction | 1.4–1.7 |
| Related Work | 0.8–1.0 |
| Methodology + hero | 2.0–2.4 |
| Experimental Design + study-evolution table | 1.5–1.8 |
| Results | 3.5–4.2 |
| Discussion / Limitations / Availability | 1.2–1.5 |
| Conclusion | 0.3–0.4 |
| References | 1.1–1.4 |
| **Total** | **11.8–14.4 before compression** |

This upper range is intentionally permissive during recomposition.

After a complete draft:
- TSP initial cap requires <=13 pages;
- TDSC fit checked against current journal-specific submission rules;
- compress redundant prose/visuals before cutting self-contained method or evidence.
