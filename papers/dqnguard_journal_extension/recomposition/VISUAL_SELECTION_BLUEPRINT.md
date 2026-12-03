# Recomposed Visual and Table Architecture

## Status

**FROZEN as the design basis for renderer work.**

This replaces the pre-recomposition assumption that F1–F8/T1–T4 should all survive.

The rule is one argumentative job per visual.

---

# 1. Proposed main-text sequence

1. **Hero / system-and-selection figure**
2. **DQNGuard target–surrogate robustness heatmap**
3. **Directional comparator heatmaps** — RF-adapted DQN-IDS and VarMax only
4. **Study/method summary tables**
5. **Geometry-adaptive gate mechanism**
6. **Residual-risk / per-case selector behavior**
7. **Compact regret distribution**, only if it remains non-redundant after the residual-risk visual is rendered

This is substantially leaner than the current F1–F7 main-text package.

---

# 2. Admission table

| Candidate | RQ/section | Unique reader question | Decision | Reason |
|---|---|---|---|---|
| New archival hero figure | Methodology | How does an OTA window become DQNGuard evidence, what is a surrogate, how is geometry-adaptive selection performed, and where is the true unknown quarantined? | **ADD** | Solves self-contained-reader problem and explains the genuinely new selector in one place. |
| Current F1 DQNGuard target–surrogate heatmap | RQ1 | How strongly does DQNGuard depend on surrogate identity? | **KEEP + RELABEL** | Core phenomenon and strongest direct RQ1 visual. |
| Current F2 three-method heatmaps | RQ2 | Do the alternate methods show the same directional structure? | **REBUILD** | Remove the duplicated DQNGuard panel already shown by RQ1; retain only alternate-method directional views if readable. |
| Current F3 aggregate method bars | RQ2 | What are the all-case U-F1/KR/OSR tradeoffs? | **DROP FROM MAIN** | Exact-value method table and prose carry the same information more efficiently. |
| Current T1 method summary | RQ2 | What are the exact all-case metrics and dispersion? | **KEEP + REDESIGN** | Exact values are important; use proper metric/comparator names. |
| Current F4 selector progression bar chart | RQ3 | How do selector baselines and final selector compare? | **DROP FROM MAIN** | Duplicates selector table; page budget better spent on mechanism. |
| Current T2 selector summary | RQ3/RQ4 | What are exact selector metrics, upper bounds, ranks/regret? | **KEEP + REDESIGN** | Compact exact-value reference; can absorb information currently split across F4/F7. |
| Current F5 B/C scatter | RQ3 | Why does the confidence margin support switching between geometry views? | **REBUILD SUBSTANTIALLY** | Mechanistically important but current axes/regions demand too much inference. |
| Current F6 per-target B/C/gate bars | RQ4 | Where does the adaptive selector help/fail across targets? | **REPLACE** | Six-replication means hide the exact tail cases that RQ4 discusses. |
| Current F7 regret + rank | RQ4 | How costly are selection mistakes? | **COMPACT / CONDITIONAL KEEP** | Regret distribution is useful; rank counts can move to selector table. |
| Current F8 choice grid | RQ4/supplement | Do selections change across replications? | **ABSORB OR SUPPLEMENT** | A redesigned residual-risk matrix can carry this information more directly. |
| Current T3 per-target gate table | RQ4/supplement | Exact target-level selector metrics | **SUPPLEMENT / OPTIONAL** | Keep as reproducibility asset unless main prose needs exact target values. |
| Current T4 old/current evidence table | Experimental Design | How does present work differ from original DQNGuard evidence? | **REPLACE WITH NEW STUDY-EVOLUTION TABLE** | Existing T4 uses obsolete “journal/conference” framing and conflates historical objects. |

---

# 3. Hero figure

See `HERO_FIGURE_SPEC.md`.

Recommended placement:
- after Introduction/Related Work or early Methodology;
- before selector equations;
- double-column.

It replaces part of the prose burden currently spread across inherited-method explanation and selector setup.

Because it appears before Results, it will become the first numbered figure. The primary robustness heatmap will therefore become the first **Results** figure, even if its numeric label is Fig. 2. The scientific composition benefit outweighs preserving the accidental fact that the heatmap is currently “Fig. 1.”

---

# 4. RQ1 — primary DQNGuard heatmap

Keep as a dedicated visual.

Changes:
- reader-facing names only;
- diagonal = blank / N/A;
- caption: mean Unknown F1 across six robustness replications;
- define target rows and surrogate columns;
- no “invalid” wording;
- use enough size for cell values but do not automatically span full text width if a smaller two-column width is legible.

Do **not** pair the old and current heatmaps by default.

Reason:
- old and current matrices use different backbone-training protocols;
- a side-by-side visual could invite a naïve cell-by-cell interpretation before the protocol differences are understood.

If old/current comparison is retained, prefer a compact study-evolution table and carefully chosen aggregate facts.

---

# 5. RQ2 — alternate-method directional figure

Rebuild current F2 as a **two-panel** figure:

A. RF-adapted DQN-IDS
B. VarMax

Both use:
- same target/surrogate ordering as the DQNGuard heatmap;
- same [0,1] Unknown F1 scale;
- same reader-facing names;
- blank diagonal.

Purpose:
- the reader can compare directional robustness patterns against the immediately preceding DQNGuard heatmap without duplicating it inside this figure.

If two panels are comfortably readable at one-column width, use one column; otherwise use a modest double-column figure.

---

# 6. RQ2 — method summary table

Keep table, drop aggregate bar figure.

Preferred columns:
- Method
- Unknown F1
- Known rejection
- OSR macro-F1

Rows:
- DQNGuard
- RF-adapted DQN-IDS
- VarMax

Report mean ± sample SD across the 120 directional cases.

Do not abbreviate labels unless width forces it.

This table is the exact operating-point reference. RQ2 prose interprets it; no second visual needs to redraw the same three numbers.

---

# 7. Study-evolution table

Add one compact table in Experimental Design or at the end of Introduction/Methodology if it reduces confusion.

Candidate columns:
- Original fixed-Scan evaluation
- Original Target–Surrogate Matrix
- Present robustness study

Candidate rows:
- scientific purpose;
- target/surrogate scope;
- backbone-training protocol;
- target isolation/calibration policy;
- robustness replications;
- headline role.

Do **not** present all three performance numbers as directly comparable benchmark rows.

The table's primary job is to answer:
**what materially changed from the original DQNGuard paper?**

This is a high-value anti-“reheated paper” visual/table object.

---

# 8. RQ3 — selector summary table

Replace project labels with reader-facing terms.

Candidate rows:
1. uniform random surrogate expectation;
2. surrogate-recall baseline;
3. confidence-geometry selector;
4. feature-geometry selector;
5. geometry-adaptive selector;
6. retrospective best geometry selector;
7. retrospective best surrogate.

Candidate columns:
- Unknown F1;
- Known rejection;
- OSR macro-F1;
- top-1 rate;
- top-2 rate;
- median U-F1 regret;
- worst U-F1 regret.

Use em dash / “N/A” where rank/regret is not meaningful.

The retrospective rows must be visually/typographically labeled as non-deployable upper bounds.

The final adaptive-selector row may include 95% CI in text or compact footnote rather than forcing an excessively wide table.

Frozen final-selector CIs:
- Unknown F1: [0.8696, 0.9512]
- Known rejection: [0.0539, 0.0584]
- OSR macro-F1: [0.8771, 0.9307]

---

# 9. RQ3 — redesigned gate-mechanism plot

Working visual name:
**Geometry-adaptive selector regime map**

Axes:
- x: confidence-geometry margin;
- y: `Unknown F1(feature selector) - Unknown F1(confidence selector)`

Reader-facing y-axis annotation:
- positive -> feature-space selector performed better;
- negative -> confidence-space selector performed better.

Reader-facing x-axis annotation:
- below threshold -> adaptive selector uses confidence geometry;
- at/above threshold -> adaptive selector uses feature geometry.

Correct-decision quadrants:
- lower left: confidence geometry selected and retrospectively better;
- upper right: feature geometry selected and retrospectively better.

Error quadrants:
- upper left: confidence geometry selected, feature geometry would have been better;
- lower right: feature geometry selected, confidence geometry would have been better.

Visual requirements:
- shade or label correct-decision regions subtly;
- include horizontal zero line;
- include the descriptive full-data refit threshold only if caption clearly distinguishes it from fold-specific cross-fit thresholds;
- ideally show threshold range or state fold thresholds in caption if one line might mislead;
- annotate only high-value cases.

Recommended annotations:
- Burst — training-seed replication: `delta(feature-confidence)=-0.669`, correctly chooses confidence geometry.
- Hop — training-seed replication: `-0.584`, correctly chooses confidence geometry.
- Hop — Partition 1: `+0.295`, largest residual gate miss; confidence geometry chosen although feature geometry performed better.
- one representative high-margin successful feature-geometry selection, e.g. Scan — training-seed replication: `+0.291`.

Do not print p/t IDs.

The plot explains mechanism. It is not the primary performance-summary plot.

---

# 10. RQ4 — residual-risk matrix

Replace current per-target mean bars with a case-level matrix.

Recommended layout:
- rows: Scan, Burst, Sustain, Hop, Replay targets;
- columns: Reference, Partition 1, Partition 2, Partition 3, Partition 4, Training-seed replication.

Candidate encoding:
- cell fill: adaptive-selector U-F1 regret relative to retrospective best surrogate;
- small symbol/text: selected geometry view (confidence vs feature);
- annotation/outline for the worst residual miss.

Alternative:
- cell value = regret;
- compact C/F marker = chosen geometry selector.

This single visual can answer:
- where selector decisions change across robustness replications;
- where regret is zero;
- where residual risk remains;
- whether tail failures concentrate by target.

It absorbs much of the role of current F6 and F8.

The color scale must start at zero and cannot visually imply negative regret.

---

# 11. RQ4 — compact regret distribution

Conditional keep.

If the residual-risk matrix does not make the overall distribution obvious, retain a **single-column box/violin/dot summary** of U-F1 regret for:
- surrogate-recall baseline;
- confidence-geometry selector;
- feature-geometry selector;
- geometry-adaptive selector.

Drop the separate rank-count panel.
Put top-1/top-2 counts in the selector table.

Desired visual message:
- adaptive selector median regret = 0;
- distribution substantially compressed;
- residual tail still visible.

Y-axis:
**U-F1 regret to retrospective best surrogate**

This avoids implying that regret itself is F1 or can be negative.

---

# 12. Float/layout policy

Do not use `[!b]` simply to force a visual near a paragraph.

Preferred:
- important double-column figures at page top;
- section/RQ boundaries as natural float boundaries;
- no per-RQ FloatBarrier unless a render proves it is necessary.

Hard constraints:
- all RQ3 visuals finish before RQ4 interpretation depends on them;
- all Results visuals finish before Discussion begins;
- no half-empty column created merely to preserve local float ordering;
- no figure appears a page after the prose that defines its axes.

The page-7 void in the baseline manuscript is an explicit regression test.

---

# 13. Main-text visual budget

Working target for ~12-page article:

- 1 hero figure
- 1 DQNGuard robustness heatmap
- 1 two-panel comparator heatmap figure
- 1 geometry-adaptive gate plot
- 1 residual-risk matrix
- optional 1 compact regret plot
- 3 main tables maximum:
  - study evolution
  - method summary
  - selector summary

This is enough visual evidence to support the argument without turning Results into a figure catalog.
