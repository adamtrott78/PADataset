# DQNGuard journal manuscript source

This directory is the Phase-12 manuscript source root.

Authority:
- ../PAPER_GROUND_TRUTH.md
- ../PAPER_EVIDENCE_MAP.md
- ../MANUSCRIPT_BLUEPRINT.md
- ../reference_notes/JOURNAL_COMPOSITION_HEURISTICS.md

The historical MILCOM source remains unchanged under ../../milcom2026/.

Build:
- make assets        # regenerate F1-F8 and T1-T4 from tracked evidence
- make hero          # regenerate the inherited MILCOM orientation figure if used
- make manuscript    # compile main.tex
- make               # compile manuscript only

Do not manually edit generated numerical values to override tracked evidence.
