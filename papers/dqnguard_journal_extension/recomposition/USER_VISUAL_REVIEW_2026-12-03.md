# User Visual Review — 2026-12-03

## Context

This review follows the first full heuristics-driven recomposition.

Stable recomposed manuscript source:
`58e3ae229022a64773595983ecf4060c90bff50b`

Stable recomposed PDF:
- 11 pages
- SHA-256 `16997e5754950f108a98dba8d733c0e753e1f3ac527e9e73611bdefec5eb846f`
- build run `47006628252` SUCCESS

The user explicitly does **not** want another one-shot visual redesign pass. Work should proceed artifact-by-artifact with user review between major visual changes.

---

# Overall assessment

The vocabulary and paper composition are materially improved relative to the earlier reviewed draft. The most visible previous composition defect---large unused whitespace---is resolved.

The remaining major weakness is the **visual system**, especially the newly invented figures/tables. The paper prose is now stronger than several of its visuals.

The next phase is therefore:
1. preserve existing reviewed manuscript versions;
2. revise visual artifacts one at a time;
3. validate each artifact at manuscript scale before moving on.

---

# Artifact 1 — Hero figure

## Current assessment

**Major redesign required.**

Problems observed:
- arrows cross other arrows and boxes;
- callouts/bubbles extend awkwardly outside the main rectangular flow;
- some boxes visually cover or collide with neighboring content;
- several arrows travel across unrelated blocks;
- some arrows are so short that arrowheads/tails become visually malformed or perpendicular;
- information flow is harder to follow than the scientific story warrants;
- the figure is trying to show too much routing with literal arrows.

## Required direction

Preserve the scientific content:
- RF observation;
- multi-domain representation;
- PA backbone;
- candidate surrogate behaviors;
- confidence-space geometry;
- feature-space geometry;
- geometry-adaptive selection;
- DQNGuard decision;
- target-unknown quarantine.

Redesign the geometry:
- strict grid/alignment;
- no crossing arrows;
- no long diagonal arrows through unrelated regions;
- no callout bubbles floating above/beyond the main frame unless structurally necessary;
- use grouped containers and short orthogonal connectors;
- represent target quarantine as a visually separate lane/boundary instead of a long path crossing the figure;
- reduce arrow count by letting containment/grouping communicate relationships where possible;
- keep all labels readable at final two-column manuscript scale.

The hero should be reviewed independently before insertion into a new full-paper checkpoint.

---

# Artifact 2 — Study-evolution Table I

## Current assessment

**Concept and format should both be reconsidered.**

Problems:
- the wide table format works for small tables but becomes visually weak for a dense multi-column comparison;
- comparing the original fixed-Scan experiment, original Target--Surrogate Matrix, and present robustness study side-by-side feels forced;
- the table overemphasizes historical experiment bookkeeping rather than the paper's main scientific argument;
- long wrapped prose makes the table difficult to scan.

## Required direction

Before redesign:
- reconsider whether this information belongs in a table at all;
- if retained, simplify its purpose to a small number of genuinely useful extension distinctions;
- do not force three historical experiment objects into equal visual columns simply because they exist;
- use conventional cells/lines and compact wording;
- possibly replace with a short “what changed in the present study” table or prose + small summary.

Do not preserve the current structure by default.

---

# Artifact 3 — Comparator heatmap figure

## Current assessment

Concept is acceptable and inherited from a figure style that already worked.

Concrete defect:
- the Unknown-F1 colorbar intrudes over the right-hand matrix;
- it should sit fully beside the heatmaps, consistent with earlier Target--Surrogate matrix figures.

Required change:
- move colorbar outside the VarMax matrix;
- preserve readable cell values and common [0,1] scale;
- no other conceptual redesign required unless the corrected layout exposes another issue.

---

# Artifact 4 — Selector Table III

## Current assessment

Content is useful, formatting is too compressed.

Problems:
- horizontal layout is difficult to scan;
- mean/median/worst regret are compressed into one slash-delimited cell;
- table lacks strong vertical/cell structure.

Required direction:
- use conventional table cells;
- separate mean, median, and worst regret into individual columns;
- use vertical grouping/column structure where it improves reading;
- preserve exact values;
- consider whether Top-1/Top-2 should remain as adjacent columns or a grouped “rank” region;
- prioritize scanability over squeezing every statistic into one line.

---

# Artifact 5 — Geometry-adaptive regime plot

## Current assessment

**Good concept; still visually clunky.**

Problems:
- quadrant/regime indicators are verbose;
- labels occupy useful data space;
- some text competes with the points;
- the reader has to parse too much prose inside the axes.

Required direction:
- preserve the plot concept and threshold semantics;
- reduce in-plot prose;
- use concise region labels, background shading, arrows, or margin annotations rather than sentence-like quadrant text;
- no annotation should obscure data;
- retain the intuitive mapping:
  - left/below-threshold side selects confidence geometry;
  - right/at-or-above-threshold side selects feature geometry;
  - positive y favors feature geometry;
  - negative y favors confidence geometry;
- make correct/incorrect switching visually obvious with minimal text.

Return to this after the simpler hero/table/heatmap fixes.

---

# Artifact 6 — Residual-risk matrix

## Current assessment

**Strong figure idea; weak execution.**

Problems:
- repeating “Conf.” / “Feat.” in every cell creates visual noise;
- black text on dark purple cells is unreadable;
- cell annotations dominate the matrix;
- rectangular cells fit the page but make the matrix feel less like a matrix;
- current design asks text to carry information that should be encoded visually.

Required direction:
- keep the target × robustness-replication matrix concept;
- replace repeated words with compact encoding:
  - `C` / `F`, or
  - symbol/marker, border, corner glyph, or shape;
- automatically choose text color for contrast if text remains;
- consider square or near-square cells;
- if rectangular cells are retained for page composition, do so intentionally and keep them visually balanced;
- make regret the primary quantitative encoding;
- make geometry choice a secondary compact encoding;
- the Hop / Partition 1 worst miss must remain obvious without overwhelming the rest of the matrix.

---

# Working order

Proceed one artifact at a time:

1. Hero figure
2. Table I / study-evolution concept
3. Comparator heatmap colorbar
4. Selector Table III
5. Geometry-adaptive regime map
6. Residual-risk matrix
7. full-paper render review

Do not redesign all six simultaneously.

---

# Version-control requirement

Preserve all existing reviewed paper states.

The earlier manually reviewed pre-recomposition draft and the first full recomposed draft are separate reference checkpoints. Future visual revisions must be additive Git history; do not overwrite or rewrite those checkpoints.

See `VERSION_HISTORY.md`.

---

# Scientific boundary

This visual-review pass changes presentation and composition only.

No new experiments.
No metric changes.
No scientific-result changes.
No reopening of surrogate-selection evidence.
