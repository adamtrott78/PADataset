# DQNGuard Journal Extension — Current Chat Handoff

**Task:** `mth602-final-multisurrogate-dqnguard-v1`  
**Status:** IN_PROGRESS  
**Current phase:** Phase 12 — journal manuscript construction  
**Immediate next action:** **source setup, then evidence-heavy drafting: Methodology -> Experimental Design -> Results -> Discussion**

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

**All six frozen priority exemplars are complete. Do not add another paper unless a named communication gap remains after synthesis.**

## Completed exemplar state

### Exemplar 6 — Breitenbacher et al. HADES-IoT Extended — COMPLETE

Identity:
- title: HADES-IoT: A Practical and Effective Host-Based Anomaly Detection System for IoT Devices (Extended Version)
- DOI: 10.1109/JIOT.2021.3135789
- 19-page IEEE IoT-J published PDF.
- PDF SHA-256: 7b9573e8c1fba4f7a67061a36c1721056330714e688d3f4ee0552b805c6aa65d
- Mathpix SHA-256: a56f2473fbcf4630b90b4c6ac4e03ee4012ac641e13be055d584a9729be3e3ac

Role:
- strongest direct conference-to-journal extension exemplar;
- strongest deployment/attacker-model Discussion exemplar in the current set;
- long-form systems evaluation and claim-boundary model.

Critical extracted heuristic:
- explicitly separate prior-conference contributions from journal extensions in the Introduction.
- Map each archival extension to a concrete section/evaluation/Discussion question; do not frame the journal as merely "conference paper + more experiments."
- Results establish feasibility/effectiveness/cost; Discussion stress-tests assumptions and names what the system does not cover.

Do not emulate:
- three-page Related Work / full-page comparison-table expense in our 10–12-page target;
- lengthy inherited OS/kernel preliminaries when they are not new scientific content;
- absolute "tamper-proof" or "100% effectiveness" language outside the narrow evaluated attacker/lab scope;
- estimated performance claims presented with the same force as measured results;
- proposed extensions that are not clearly separated from evaluated capabilities.

Final card:
reference_notes/papers/2022_hades_iot_extended/exemplar_card.md



### Exemplar 5 — Hussain et al. GRETEL — COMPLETE

Identity:
- title: `GRETEL: A Graph Attention Network for Low-SNR Spectrum Anomaly Detection in IoT Communications`
- DOI: `10.1109/JIOT.2026.3702837`
- 14-page IEEE IoT-J published PDF.
- PDF SHA-256: `889714dc23dd390a5beb0f57f835443fceec1b721f0f038aa989f1f9d08c1de6`
- Mathpix SHA-256: `aaa236fa824ccda932ccc820549ccbac0be506d1064973f67da3b24b4c439557`

Role:
- strongest current RF robustness / fixed-operating-point Results exemplar;
- computational/edge deployment analysis model;
- calibration, ablation, and error-analysis model;
- useful negative exemplar for reviewer-proof consistency.

Critical extracted heuristic:
- hold an explicit operating constraint fixed, then answer robustness as separate reviewer questions: severe-condition behavior, mechanism, calibration, error modes, and deployment cost.
- For DQNGuard: keep KR visible while each U-F1/selector/gate robustness claim is made.

Do not emulate:
- inconsistent anomaly-score definitions between Eq. (12) and Algorithm 2;
- undefined score-to-probability mapping for reliability analysis;
- switching from 1% false-alarm calibration to a 0.5 confusion-matrix threshold without reconciling operating conditions;
- duplicated/overlapping architecture exposition;
- lack of a dedicated Discussion/limitations section;
- claims of deployment/generalization broader than the directly shown evidence.

Final card:
`reference_notes/papers/2026_gretel_spectrum_anomaly/exemplar_card.md`



### Exemplar 4 — Zhang et al. Unauthorized Broadcasting — COMPLETE

Identity:
- title: `An Open-Set Supervised Anomaly Detection Method for Unauthorized Broadcasting Identification`
- DOI: `10.1109/JIOT.2025.3621324`
- 13-page IEEE IoT-J published PDF.
- PDF SHA-256: `ba8488a38f575b6b458644244a3fcc19c64dc922e4bfa29343e2eccb5c785570`
- Mathpix SHA-256: `27209c096826b6ac357946089b20ac7ac7f32120eddf5c54594d8b4f355900db`

Role:
- RF/open-set anomaly venue/style model;
- strongest current multi-stage RF Results-sequencing exemplar;
- useful claim-boundary and efficiency/adaptation tradeoff model.

Critical extracted heuristic:
- stage evidence from hard operating condition -> temporal/generalization shift -> component/mechanism evidence -> broader-domain validation -> adaptation/efficiency tradeoff.

Do not emulate:
- omission of a dedicated Discussion/limitations section;
- promotional extrapolation beyond directly tested settings;
- causal/mechanistic language that is stronger than the ablation evidence.

Final card:
`reference_notes/papers/2025_unauthorized_broadcast_open_set/exemplar_card.md`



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

## Phase 9/10 status — COMPLETE

All six priority exemplar cards passed the cross-paper completion audit.

The synthesized journal-specific rule set is now:
`reference_notes/JOURNAL_COMPOSITION_HEURISTICS.md`

Key frozen synthesis decisions:
- explicit conference-paper -> journal-extension boundary in the Introduction;
- four compact RQs controlling Results;
- 10–12-page working budget with Results as the largest body section;
- inherited MILCOM machinery compressed;
- KR kept visible beside unknown-detection gains;
- F1–F7 prioritized for main-text argument; F8/T3/T4 are page-pressure candidates;
- real Discussion with concrete residual failures and scope limits;
- diagnostic oracles labeled non-deployable everywhere.

No additional exemplar is currently justified.

## Phase 11 status — COMPLETE

The frozen manuscript architecture is:
`MANUSCRIPT_BLUEPRINT.md`

Key frozen decisions:
- working title: **DQNGuard: Robust Target-Blind Surrogate Selection for Open-World RF Preliminary-Action Detection**;
- four RQs;
- explicit MILCOM-to-journal extension disclosure;
- approximately 11.3–11.6-page working composition target including references;
- main Results sequence: F1 -> F2/F3/T1 -> F4/T2 -> F5 -> F6 -> F7;
- F8/T3/T4 are page-pressure candidates;
- real Discussion with ten predefined questions;
- ten-item limitations list frozen before prose drafting.

## Immediate next action — Phase 12 manuscript construction

1. **DONE:** isolated IEEE journal LaTeX source root created at `manuscript/`; MILCOM source preserved unchanged; bibliography seeded from MILCOM plus a prior-paper entry; asset/build commands defined.
2. **FIRST EVIDENCE-HEAVY DRAFT COMPLETE:** Methodology, Experimental Design, Results RQ1–RQ4, and Discussion/Limitations now contain evidence-grounded prose and F1–F7/T1–T2 wiring.
3. one provenance gap is intentionally still visible: the repository's frozen summary identifies Rule A only as the historical Rule-A selector and does not carry its exact score definition. The manuscript has a TODO rather than an inferred definition.
4. **DONE:** Rule-A provenance recovered; F8 retained in the first complete draft as the replication-level diagnostic; reproducibility statement added.
5. **DONE:** Related Work, Introduction, Conclusion, and Abstract drafted against the stable technical body.
6. next: regenerate assets in the manuscript source environment, compile the full IEEE journal PDF, repair any LaTeX/layout/citation defects, then perform the first complete three-view manuscript audit.

Scientific experimentation remains frozen unless drafting exposes a genuine evidence gap.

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
