# TDSC Initial-Draft Package

## Status

This package completes the initial prose draft, the figure/table design specification, and the handoff needed for final figure generation and IEEE LaTeX composition. It is intentionally **not** the final audited manuscript: the next pass must audit every section for exact prose, claim strength, terminology, citations/evidence, transitions, and figure/table interpretation.

## Authority order

1. `tdsc_methodology/24_STEP1_AUTHORITATIVE_DECISION_REGISTER.md` — locked scientific and editorial decisions.
2. `tdsc_methodology/25_STEP2_MANUSCRIPT_SKELETON.md` — locked article architecture and argument/evidence map.
3. `tdsc_methodology/28_FIGURE_SPECIFICATIONS.md` and `29_TABLE_SPECIFICATIONS.md` — build contracts for the remaining visual assets.
4. `manuscript/sections/tdsc/` — current initial prose draft.
5. Older manuscript sections and older figure scripts — provenance only when they conflict with items 1--4.

## Manuscript entry points

- `manuscript/main.tex`
- `manuscript/references.bib`
- `manuscript/sections/tdsc/00_abstract.tex` through `08_conclusion.tex`

The older numbered files directly under `manuscript/sections/` are retained for provenance. They are not input by the new `main.tex` and are not composition authority.

## Completion documents

- `tdsc_methodology/26_INITIAL_DRAFT_STATUS.md`
- [Second-draft additions and advisor follow-up](tdsc_methodology/30_SECOND_DRAFT_ADDITIONS.md)
- `tdsc_methodology/27_DOT_HANDOFF.md`
- `tdsc_methodology/28_FIGURE_SPECIFICATIONS.md`
- `tdsc_methodology/29_TABLE_SPECIFICATIONS.md`

## Canonical evidence

Use only the canonical result files under `docs/experiments/multisurrogate_dqnguard/results/` named in the figure and table specifications. Never restore retired headline values `0.7055`, `0.1864`, or `0.7060`.
