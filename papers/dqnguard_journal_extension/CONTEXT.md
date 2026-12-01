# DQNGuard journal extension context

> **Resume authority:** before substantive work, read `HANDOFF_CURRENT.md` and `PAPER_PRODUCTION_CHECKLIST.md`; resume from the exact current paper specified there. The checklist supersedes stale historical "next action" text in older notes.

This workspace is the paper-production owner for the post-MILCOM DQNGuard robustness and target-blind surrogate-selection extension.

Venue is currently expected to be an IEEE journal in the IoT/RF-security space; final venue/template details are intentionally not frozen here yet.

## Governing methodology

Use the repository's proven paper-composition workflow:

1. scientific ground truth and claim boundaries first;
2. evidence map tying every numerical claim to exact tracked data/provenance;
3. generated figures/tables from reviewed machine-readable inputs;
4. technically complete evidence-driven draft;
5. targeted revision using suitable IEEE/MILCOM/journal exemplars;
6. reviewer-style audit, page-budget review, and final three-view verification.

Primary methodology owner:
- `papers/CONTEXT.md`

Historical manuscript/source model:
- `papers/milcom2026/`

Do **not** overwrite the MILCOM paper. Reuse its technical exposition and composition methodology only where scientific truth is unchanged.

## Scientific scope

The journal extension uses **existing completed data only**. No new training or synthetic-surrogate generation is required for the current contribution.

Core additions beyond MILCOM:

- complete 20-direction Target--Surrogate / leave-two-out robustness matrix;
- six replication settings per direction (120 directional cases);
- DQNGuard, RF-adapted DQN-IDS-style, and VarMax comparison;
- Rules A/B/C surrogate-selection study;
- leakage-safe B/C expert gate;
- tail-risk/catastrophic-failure analysis;
- target-blind oracle-gap accounting.

Synthetic/generated surrogate unknowns remain Future Work.

## Shared deliverables

The same canonical data/figures feed:

1. MTH602 final report = the actual IEEE-style journal manuscript draft;
2. MTH602 final presentation;
3. eventual journal submission candidate.

Do not create a separate course-only scientific story. Do not manually re-enter numerical values when generated assets/tables can be reused.

## Current production state

Completed:
- scientific evidence freeze;
- F1–F8 / T1–T4 shared evidence package;
- MILCOM composition-method recovery;
- transferable-heuristic workflow recovery;
- hostile/low-effort-reader clarity doctrine recovery;
- journal exemplar strategy / registry / search log setup.

Current phase:
- priority three-view exemplar ingestion is complete for Exemplars 1–6;
- Phase 9 cross-paper completion audit is complete;
- Phase 10 journal-specific heuristic synthesis is complete at `reference_notes/JOURNAL_COMPOSITION_HEURISTICS.md`;
- Phase 11 manuscript blueprint/page architecture is complete at `MANUSCRIPT_BLUEPRINT.md`;
- next: Phase 12 journal manuscript construction, beginning with source setup and evidence-heavy sections.

Authoritative phase/status:
- `PAPER_PRODUCTION_CHECKLIST.md`

Do not start broad manuscript drafting until the journal-specific heuristic synthesis is complete.
