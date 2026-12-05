# DQNGuard journal exemplar strategy

## Purpose

Build the IEEE IoT-J manuscript using the same evidence-grounded, exemplar-guided method that produced the MILCOM paper, while adapting the exemplar library to a longer archival journal article.

The unit of learning is a **transferable heuristic**: a concrete structural, rhetorical, visual, or evidentiary rule that improves this manuscript without importing another paper's scientific assumptions.

## Method inherited from the MILCOM workflow

1. Freeze scientific ground truth and claim boundaries.
2. Build the technically complete evidence-driven draft.
3. Curate real papers for specific communication gaps.
4. Analyze each useful paper individually.
5. Extract transferable heuristics and explicit do-not-transfer boundaries.
6. Synthesize repeated lessons into section-level rules for this manuscript.
7. Revise in targeted passes.
8. Audit the whole paper as a reviewer would.
9. Spend page budget where it buys the most clarity.
10. Rebuild and review the actual rendered PDF before submission.

Reference relevance is not exemplar value. Technical-lineage papers control definitions and comparisons; strong writing exemplars may be technically more distant.

## Three-view ingestion requirement

For every paper admitted for close analysis, preserve:

- exact source PDF;
- one legible PNG per PDF page plus a contact sheet;
- Mathpix Markdown/MMD from the same PDF.

Use page images/PDF for layout, visual hierarchy, figure/table density, whitespace, section pacing, and page economy. Use MMD for semantic structure, equations, paragraph function, and information density. Do not approve a paper from a contact sheet or OCR alone.

The same three-view workflow applies to every important compiled revision of our own journal manuscript.

## Journal-specific gaps

The MILCOM library taught six-page conference economy. The journal library must additionally teach:

- JOURNAL_VENUE_STYLE_MODEL
- CONFERENCE_EXTENSION_MODEL
- LONG_FORM_METHOD_EXPOSITION_MODEL
- ROBUSTNESS_STUDY_MODEL
- FAILURE_REGIME_MODEL
- MULTI_FIGURE_RESULTS_NARRATIVE_MODEL
- DISCUSSION_LIMITATIONS_MODEL
- PAGE_BUDGET_MODEL
- FIGURE_SEQUENCE_MODEL
- REPRODUCIBILITY_MODEL

A candidate is not ingested unless at least one concrete gap can be named.

## Current paper-specific communication problem

The journal story is not “DQNGuard again, with more experiments.”

The archival extension must communicate:

1. MILCOM established strong fixed-surrogate feasibility.
2. The journal asks whether that behavior is robust to surrogate identity, target identity, and replication.
3. The 20-direction × six-rep study reveals structured transfer risk rather than mere random noise.
4. Rules A/B/C expose complementary target-blind evidence.
5. A leakage-safe B/C gate recovers most of the oracle gap while preserving the known-rejection operating point.
6. The result is a robustness/selection characterization with explicit residual failure modes, not a claim that surrogate dependence is solved universally.

## Analysis questions for each exemplar

- Why is this paper in the library?
- Which manuscript section/artifact does it teach?
- What does it do unusually well?
- How much rendered space does each major section consume?
- How does it transition from prior result/problem to the new journal question?
- How are figures/tables sequenced and introduced?
- How does results prose move from aggregate metrics to mechanisms/failure cases?
- What does the discussion do that the results section does not?
- What concrete heuristic transfers?
- What must not transfer because domain, evaluation, or page budget differs?

The output is a small set of transferable heuristics, not a large comparison matrix.
