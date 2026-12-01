# DQNGuard Journal Extension — Current Chat Handoff

**Task:** `mth602-final-multisurrogate-dqnguard-v1`  
**Status:** IN_PROGRESS  
**Current phase:** Phase 8 — journal exemplar three-view ingestion  
**Immediate next paper:** **Exemplar 4 only — Unauthorized Broadcasting**

This file is deliberately concise. The full production authority is `PAPER_PRODUCTION_CHECKLIST.md`.

## Mandatory new-chat startup

Before doing substantive work:

1. Query durable Workspace Control task `mth602-final-multisurrogate-dqnguard-v1`.
2. Read:
   - `CONTEXT.md`
   - `PAPER_PRODUCTION_CHECKLIST.md`
   - `PAPER_GROUND_TRUTH.md`
   - `PAPER_EVIDENCE_MAP.md`
   - `reference_notes/REFERENCE_STRATEGY.md`
   - `reference_notes/MILCOM_HEURISTICS_CARRY_FORWARD.md`
   - `reference_notes/REVIEWER_CLARITY_DOCTRINE.md`
   - `reference_notes/REFERENCE_REGISTRY.md`
   - `reference_notes/CANDIDATE_SEARCH_LOG.md`
   - `reference_notes/REMAINING_EXEMPLAR_SOURCE_MANIFEST.md`
3. Verify current PADataset branch head.
4. Resume from the first unchecked Phase-8 exemplar.
5. Do not start manuscript drafting until all priority exemplar analyses and journal-specific heuristic synthesis are complete.

## Critical user instruction: ONE PAPER AT A TIME

The user explicitly requires **strict one-paper-at-a-time analysis** so reasoning depth is not diluted by batch uploads.

For one exemplar, complete ALL of the following before opening the next:

- exact PDF identity/version verification;
- SHA-256;
- page count;
- every-page render and visual audit;
- contact sheet;
- Mathpix Markdown completeness check;
- beginning/end/equation/caption/table spot checks against the PDF;
- section/page pacing;
- figure/table inventory and each item's rhetorical job;
- page-1 framing analysis;
- method exposition analysis;
- results-sequence analysis;
- Discussion/limitations analysis;
- writing-style analysis;
- explicit **do emulate** list;
- explicit **do not emulate** list;
- transferable heuristics;
- final exemplar card;
- verification manifest;
- checklist update;
- reference-registry promotion;
- candidate-log status update;
- Workspace Control progress update.

**Do not inspect Exemplar 5 while Exemplar 4 is still in progress.**

## Completed exemplar state

### Exemplar 1 — Catching Hackers by Watching Watts — COMPLETE

Role:
- strongest overall robustness-study / archival-extension structure model;
- failure-regime narrative;
- Discussion/limitations model;
- reviewer-friendly long-form results model.

Key lesson:
- conference/prior feasibility -> unresolved robustness question -> systematic characterization -> regimes/mechanism -> mitigation/implications.

Final card:
`reference_notes/papers/2026_zhou_watching_watts/exemplar_card.md`

### Exemplar 2 — Xie et al. Few-Shot Open-Set RFFI — COMPLETE

Role:
- RF/open-set terminology;
- IoT-J method/equation density;
- experiment subdivision;
- taxonomy-figure model.

Key lesson:
- use top-down formal exposition and dense visuals only when each directly supports the contribution;
- do not copy compressed prose or spend journal pages re-deriving inherited MILCOM machinery.

Final card:
`reference_notes/papers/2025_xie_fewshot_open_set_rffi/exemplar_card.md`

### Exemplar 3 — Yu et al. DQN Open-Set IIoT — COMPLETE

Identity:
- title: `Deep Q-Network-Based Open-Set Intrusion Detection Solution for Industrial Internet of Things`
- DOI: `10.1109/JIOT.2023.3333903`
- 15-page IEEE IoT-J paper.

Role:
- DQN/open-set technical lineage;
- known-vs-unknown operating-tradeoff model;
- long-form method decomposition.

Critical extracted heuristic:
- unknown-detection benefit must be evaluated against the cost paid on known traffic.
- For DQNGuard: pair U-F1 improvement with controlled KR; never allow better unknown performance to be interpreted as trivial over-rejection.

Also useful:
- operational flow -> subproblem decomposition -> equations -> training algorithm -> testing algorithm.

Do not emulate:
- lack of dedicated Discussion;
- limited replication/uncertainty emphasis relative to our six-rep study;
- re-deriving inherited machinery at excessive length.

## Immediate next action — Exemplar 4 ONLY

**Paper:** An Open-Set Supervised Anomaly Detection Method for Unauthorized Broadcasting Identification  
**DOI:** `10.1109/JIOT.2025.3621324`  
**Length:** 13 pages

The exact PDF/Mathpix identities are recorded in:
`reference_notes/REMAINING_EXEMPLAR_SOURCE_MANIFEST.md`

If the new chat does not have the original attachments, ask the user to re-upload **only Exemplar 4 PDF + MD**, verify their hashes, then perform the full-depth pass.

Expected roles:
- RF_OPEN_SET_MODEL
- JOURNAL_VENUE_STYLE_MODEL
- RESULTS_NARRATIVE_MODEL
- CLAIM_BOUNDARY_MODEL

## After Exemplar 4

Only after Exemplar 4 is fully completed and promoted:

1. Exemplar 5 — GRETEL.
2. Exemplar 6 — HADES-IoT Extended Version.
3. Phase 9 cross-paper individual-analysis completion check.
4. Phase 10 — synthesize `reference_notes/JOURNAL_COMPOSITION_HEURISTICS.md`.
5. Phase 11 — manuscript blueprint/page architecture.
6. Then manuscript drafting.

## Paper-production doctrine that must survive handoff

- Evidence first.
- Select exemplars by named communication gap.
- Extract **transferable heuristics**, not text to copy.
- Analyze PDF + page renders + Mathpix together.
- Reuse MILCOM heuristics where still applicable.
- Final paper must serve both:
  - hostile/bad-faith nitpicker;
  - good-faith but easily lost/low-effort reviewer.
- Standing test:
  > Would a lazy/rushed reviewer understand the claim without effort, and would a fair reviewer know why it matters before they get tired?
- Use **clarity improvement per added line** in final decompression.
- Page count is an information budget.
- MTH602 report = actual IEEE-style journal manuscript draft.
- MTH602 presentation = ~10-minute presentation derived from same evidence/story.
- No new experiments unless a genuine evidence gap appears.
- Synthetic/generated-surrogate work remains Future Work.

## Scientific state

Scientific experimentation is frozen. The B/C gate met the MTH602 stop rule:
- U-F1 ≈ 0.9104
- KR ≈ 0.0562
- OSR macro-F1 ≈ 0.9039
- catastrophic Rule-C failures materially suppressed.

The current job is **paper formulation**, not selector invention.
