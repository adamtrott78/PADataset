# DQNGuard Journal / MTH602 Paper Production Checklist

**Purpose:** single authoritative resume checklist for every future chat working on this task.

**Task:** `mth602-final-multisurrogate-dqnguard-v1`

**Deliverables:**
1. MTH602 final report = the actual IEEE-style journal manuscript draft.
2. MTH602 final presentation = a rehearsed ~10-minute presentation derived from the same manuscript and frozen evidence package.

**Scientific rule:** no new experiments unless manuscript construction exposes a concrete evidence gap that cannot be resolved from the frozen study. Synthetic/generated surrogate unknowns remain Future Work.

---

# 0. Resume protocol for every new chat

Before doing substantive paper work:

- [ ] Read this checklist completely.
- [ ] Read `CONTEXT.md`.
- [ ] Read `PAPER_GROUND_TRUTH.md`.
- [ ] Read `PAPER_EVIDENCE_MAP.md`.
- [ ] Read `DATA_REGISTRY.md`.
- [ ] Read `PAPER_PLAN.md`.
- [ ] Read `FIGURE_PLAN.md`.
- [ ] Read `reference_notes/REFERENCE_STRATEGY.md`.
- [ ] Read `reference_notes/MILCOM_HEURISTICS_CARRY_FORWARD.md`.
- [ ] Read `reference_notes/REVIEWER_CLARITY_DOCTRINE.md`.
- [ ] Read `reference_notes/REFERENCE_REGISTRY.md`.
- [ ] Read `reference_notes/CANDIDATE_SEARCH_LOG.md`.
- [ ] Read `reference_notes/VENUE_NOTES.md`.
- [ ] Check the durable Workspace Control task status.
- [ ] Check current PADataset branch head before any write.
- [ ] Resume from the **first unchecked phase item below** unless a newer authoritative task checkpoint says otherwise.

Do **not** restart experiments, rebuild the old MILCOM composition framework, or invent a new paper workflow because a chat is new.

---

# 1. Non-negotiable writing doctrine

These rules govern every phase.

- [x] Evidence first: scientific truth and claim boundaries precede prose style.
- [x] Every numerical claim must trace to tracked evidence.
- [x] Reference relevance is not the same as exemplar value.
- [x] Exemplars are selected to fill named communication gaps, not collected randomly.
- [x] The unit of learning from an exemplar is a **transferable heuristic**.
- [x] Preserve exact scientific truth while improving explanation.
- [x] Prefer targeted section/paragraph rewrites over uncontrolled whole-paper regeneration.
- [x] Write for two reviewer models:
  - hostile / bad-faith nitpicker;
  - good-faith but easily lost / low-effort reviewer.
- [x] Use the standing reviewer test:
  > Would a lazy/rushed reviewer understand the claim without effort, and would a fair reviewer know why it matters before they get tired?
- [x] Treat page count as an information budget.
- [x] Use **clarity improvement per added line** when deciding what to decompress.
- [x] Be concise, but never compressed into ambiguity.
- [x] Keep the DQNGuard system role load-bearing but not loud:
  RF observation -> sensing/triage -> known-PA evidence OR unknown-behavior routing.
- [x] Do not claim downstream QR-CWoS / labeling / response capabilities were evaluated when they were only context.
- [x] No hype, vague generic-AI language, unsupported generalization, or copied exemplar wording.

---

# 2. Scientific evidence freeze — COMPLETE

## 2.1 Study scope

- [x] Five PA identities frozen: Scan / Burst / Sustain / Hop / Replay.
- [x] 20 ordered target-surrogate directions frozen.
- [x] Six replication settings frozen.
- [x] 120 directional cases frozen.
- [x] Three method families frozen:
  - DQNGuard;
  - RF-adapted DQN-IDS-style;
  - VarMax.
- [x] Rules A/B/C selector study frozen.
- [x] Leakage-safe B/C expert gate frozen.
- [x] Outer leave-one-target-out threshold fitting frozen.
- [x] Diagnostic B/C meta-oracle frozen.
- [x] Full four-surrogate oracle frozen.
- [x] Tail-risk / catastrophic-failure analysis frozen.
- [x] No-target-leakage claim boundary frozen.
- [x] Synthetic/generated surrogates deferred to Future Work.

## 2.2 Canonical tracked data

- [x] `canonical_final_osr_120_v1.csv`
- [x] `all_seed_l2o_cell_summary_v1.csv`
- [x] `bc_gate_explanation_v1.csv`
- [x] `selector_group_outcomes_v1.csv`
- [x] `final_method_comparison_v1.csv`
- [x] `surrogate_all_bc_gate_crossfit_v1.csv`
- [x] `surrogate_all_bc_gate_summary_v1.json`
- [x] Canonical 120-row CSV parser-wrapper defect repaired without changing scientific values.

## 2.3 Evidence boundaries

- [x] Historical MILCOM fixed-surrogate result retained as a separate evidence partition.
- [x] Historical MILCOM and expanded 120-direction results are **not** treated as naive apples-to-apples repetitions.
- [x] Known 8,192-vs-16,384 historical provenance conflict remains explicitly preserved rather than silently rewritten.
- [x] Generated figures are presentation artifacts, not authority over raw evidence.

**Definition of done:** scientific result set is frozen and can support manuscript construction without new runs.  
**Status:** DONE.

---

# 3. Shared figure/table evidence package — COMPLETE

## 3.1 Figures

- [x] F1 — DQNGuard six-rep averaged target-surrogate U-F1 heatmap.
- [x] F2 — DQNGuard / DQN-IDS-style / VarMax matching heatmaps.
- [x] F3 — overall 120-direction method comparison.
- [x] F4 — Random -> A -> B -> C -> B/C Gate -> B/C meta-oracle -> full oracle progression.
- [x] F5 — B/C gate explanation scatter.
  - [x] individual seed labels removed;
  - [x] gate-threshold label centered over the threshold line.
- [x] F6 — per-target B/C/gate comparison.
  - [x] legend moved upper-left.
- [x] F7a — selector regret boxplot.
  - [x] upper-left legend explains median, mean, outliers.
- [x] F7b — selector rank distribution.
- [x] F8 — seed-responsiveness / surrogate-choice grid.

## 3.2 Tables

- [x] T1 — all-120 method summary.
- [x] T2 — selector summary.
- [x] T3 — gate per-target summary.
- [x] T4 — MILCOM-vs-journal evidence partition / comparison framing.

## 3.3 Reproducibility

- [x] Figure/table renderers read tracked machine-readable data.
- [x] Paper-facing PA names are display mappings only.
- [x] Vector PDF + high-resolution PNG outputs produced.
- [x] Plotted-data CSVs produced where applicable.
- [x] Complete package regenerated successfully on Lambda.
- [x] Same frozen assets designated for journal manuscript, MTH602 report, and presentation.

**Definition of done:** all current scientific claims can be illustrated from tracked generated assets.  
**Status:** DONE.

---

# 4. Proven paper-composition method recovery — COMPLETE

The successful MILCOM method has been recovered and must be reused conceptually.

- [x] Establish scientific ground truth and claim boundaries first.
- [x] Build a technically complete evidence-driven draft.
- [x] Curate real papers for specific communication gaps.
- [x] Preserve exact PDF + per-page PNGs + Mathpix MMD for close-reading exemplars.
- [x] Analyze useful papers individually.
- [x] Extract transferable heuristics.
- [x] Synthesize heuristics into section-level writing rules.
- [x] Revise in targeted passes.
- [x] Perform reviewer-style quality audit.
- [x] Treat page limit as an information budget.
- [x] Perform clarity-per-line decompression/compression.
- [x] Perform hostile/low-effort-reader clarity audit.
- [x] Finish with human proofread + mechanical/reproducibility verification.

Historical warning:
- [x] Do **not** reactivate old mandatory comparative-analysis scorecards / CA rounds.
- [x] Old composition records are evidence and lessons, not the required workflow.

**Status:** DONE.

---

# 5. Reviewer-proof clarity doctrine recovery — COMPLETE

Source:
- `reference_notes/REVIEWER_CLARITY_DOCTRINE.md`

## 5.1 Hostile reviewer defense

- [x] Major claims difficult to misread.
- [x] Assumptions explicit before they matter.
- [x] Calibration/evaluation regime stated plainly.
- [x] Baselines described fairly and symmetrically.
- [x] Limitations close obvious overclaiming avenues.
- [x] Terminology stable across sections.
- [x] Figures/tables tied directly to claims.

## 5.2 Good-faith but easily lost reviewer defense

- [x] Specialized terms defined before argumentative use.
- [x] Task stated in plain language.
- [x] Method input/output explicit.
- [x] Operating constraint stated before performance interpretation.
- [x] Important figure/table question stated in prose.
- [x] Orientation sentences used at section boundaries when needed.
- [x] Compressed passages decompressed when a small line cost produces large clarity gain.
- [x] Abstract and body tell the same story.

## 5.3 Mandatory final audit later

The doctrine is recovered, but the **actual manuscript pass is not yet performed**.

- [ ] Run the full hostile/low-effort-reader audit on the completed manuscript.
- [ ] Inventory ambiguous/compressed passages.
- [ ] Rank candidate fixes by clarity improvement per added line.
- [ ] Apply highest-value decompression.
- [ ] Re-run audit after page-budget edits.

**Status:** DOCTRINE RECOVERED; APPLICATION PENDING.

---

# 6. MILCOM exemplar knowledge carry-forward — COMPLETE

Do not duplicate old analysis unless needed. Reuse existing packages and heuristics.

## Core carry-forward exemplars

- [x] Searchlight
  - practical RF failure framing;
  - pipeline exposition;
  - operating-behavior results narration.
- [x] Stitching the Spectrum
  - strongest visual/methodology model;
  - OTA realism;
  - staged pipeline exposition.
- [x] SpecForce
  - component framing;
  - claim boundaries;
  - operational consumer framing.
- [x] HyperAdv
  - constrained operating tradeoff;
  - compact baseline-vs-proposed results.
- [x] Stealth Spectrum Sensing
  - failure-mode narration;
  - harder-condition evaluation;
  - deployment-assumption exposure.
- [x] Sensing-Throughput Tradeoffs
  - operating constraint before metrics;
  - tradeoff-oriented results.
- [x] Wei multi-domain EMS
  - RF-facing multi-domain explanation;
  - venue/page economy.
- [x] Baye/Broggi varMax, Tiwari DQN-IDS, Trott RF-varMax
  - technical lineage, not primary long-form style models.
- [x] Foundational OSR/OOD/calibration references retained for technical precision.

Source:
- `reference_notes/MILCOM_HEURISTICS_CARRY_FORWARD.md`
- historical packages under `papers/milcom2026/reference_notes/`

**Status:** DONE.

---

# 7. Journal-specific exemplar library bootstrap — COMPLETE

## 7.1 Selection doctrine

Every new paper must fill at least one named gap:

- [x] JOURNAL_VENUE_STYLE_MODEL
- [x] CONFERENCE_EXTENSION_MODEL
- [x] LONG_FORM_METHOD_EXPOSITION_MODEL
- [x] ROBUSTNESS_STUDY_MODEL
- [x] FAILURE_REGIME_MODEL
- [x] MULTI_FIGURE_RESULTS_NARRATIVE_MODEL
- [x] DISCUSSION_LIMITATIONS_MODEL
- [x] PAGE_BUDGET_MODEL
- [x] FIGURE_SEQUENCE_MODEL
- [x] REPRODUCIBILITY_MODEL

## 7.2 Priority new exemplar set frozen for first pass

- [x] *Catching Hackers by Watching Watts* — robustness/failure-regime/long-form discussion model.
- [x] *A Novel Radio Frequency Fingerprint Identification Scheme for Few-Shot Open-Set Recognition* — RF/open-set IoT-J style model.
- [x] *Deep Q-Network-Based Open-Set Intrusion Detection Solution for Industrial Internet of Things* — DQN/open-set long-form method model.
- [x] *An Open-Set Supervised Anomaly Detection Method for Unauthorized Broadcasting Identification* — RF/open-set anomaly IoT-J model.
- [x] *GRETEL: A Graph Attention Network for Low-SNR Spectrum Anomaly Detection in IoT Communications* — RF robustness / computational / multi-figure results model.
- [x] *HADES-IoT: A Practical and Effective Host-Based Anomaly Detection System for IoT Devices (Extended Version)* — conference-to-journal extension model.

Secondary candidates are recorded in:
- `reference_notes/CANDIDATE_SEARCH_LOG.md`

## 7.3 Tooling

- [x] Journal-local PDF -> page PNG -> Mathpix MMD ingestion tool created:
  `tools/process_reference_papers.sh`
- [x] Registry created.
- [x] Candidate search log created.
- [x] Venue notes created.
- [x] Initial *Watching Watts* exemplar analysis created.

**Status:** BOOTSTRAP DONE.

---

# 8. Full three-view ingestion of priority journal exemplars — COMPLETE

For **each** priority exemplar:

> **Processing rule:** handle exemplars strictly one at a time. Do not open/analyze the next paper until the current paper has its exact-file verification, complete page audit, Mathpix cross-check, final exemplar card, and checklist/registry promotion finished.

- [x] Acquire the exact paper version chosen for analysis.
- [x] Store the exact PDF.
- [x] Record source URL/DOI/version/date.
- [x] Record PDF SHA-256.
- [x] Render every page to PNG at legible DPI.
- [x] Create contact sheet for orientation.
- [x] Generate real Mathpix MMD from the same PDF.
- [x] Verify MMD is not a placeholder.
- [x] Verify MMD beginning/end against PDF.
- [x] Spot-check equations, captions, tables, section headings.
- [x] Verify rendered-page count equals PDF page count.
- [x] Record manifest.
- [x] Inspect every page at readable scale, not only the contact sheet.

### 8.1 Watching Watts
- [x] exact 14-page accepted-manuscript PDF version frozen and hash-verified.
- [x] all 14 pages rendered and visually audited.
- [x] Mathpix Markdown verified complete through references; linked figure crops present.
- [x] verification manifest recorded.
- [x] final exemplar card completed after PDF + page-render + Mathpix inspection.

**Identity:** DOI `10.1109/JIOT.2026.3702795`; PDF SHA-256 `89607d8e5d38b69e43cabaecf4f4154bede205f982a37bf45c20db756402fc8a`.

### 8.2 RF few-shot open-set RFFI
- [x] exact 16-page IEEE Xplore published PDF obtained and hash-verified.
- [x] all 16 pages rendered and visually audited.
- [x] Mathpix Markdown verified complete through references/author biographies; linked figure crops present.
- [x] verification manifest recorded.
- [x] final exemplar card completed.

**Identity:** DOI `10.1109/JIOT.2025.3559183`; PDF SHA-256 `25863ea83a5f9a3648c6784304a696a88141fd1c82e5ef62847cdb4592852294`.

### 8.3 DQN open-set IIoT
- [x] exact 15-page IEEE Xplore published PDF obtained and hash-verified.
- [x] all 15 pages rendered and visually audited.
- [x] Mathpix Markdown verified complete through references/author biographies.
- [x] verification manifest recorded.
- [x] final exemplar card completed.

**Identity:** DOI `10.1109/JIOT.2023.3333903`; PDF SHA-256 `d38961bd2c5df2e2581140d602af87e3bd8d6de61578f28caae1aa3b4979fdbc`.

### 8.4 Unauthorized-broadcast open-set anomaly — COMPLETE
- [x] exact 13-page IEEE Xplore published PDF verified against `reference_notes/REMAINING_EXEMPLAR_SOURCE_MANIFEST.md`.
- [x] PDF SHA-256 verified: `ba8488a38f575b6b458644244a3fcc19c64dc922e4bfa29343e2eccb5c785570`.
- [x] all 13 pages rendered at 200 DPI and visually inspected at readable scale.
- [x] contact sheet created and used for orientation.
- [x] Mathpix MD SHA-256 verified: `27209c096826b6ac357946089b20ac7ac7f32120eddf5c54594d8b4f355900db`.
- [x] Mathpix verified complete from title/abstract/DOI through reference [40].
- [x] cross-checked 16 figure captions, 8 tables, section headings, and all numbered equations (1–21, including 14a/14b) against the PDF.
- [x] full individual exemplar analysis completed.
- [x] final exemplar card + verification manifest written.
- [x] checklist, registry, candidate log, handoff, and Workspace Control progress updated.

**Final card:** `reference_notes/papers/2025_unauthorized_broadcast_open_set/exemplar_card.md`  
**Verification:** `reference_notes/papers/2025_unauthorized_broadcast_open_set/manifest_verified.json`

**Key transfer:** stage Results from hard operating condition -> temporal/generalization shift -> component/mechanism evidence -> broader-domain validation -> efficiency/adaptation tradeoff; preserve a dedicated Discussion/limitations section even though this exemplar omits one.

### 8.5 GRETEL — COMPLETE
- [x] exact 14-page IEEE Xplore published PDF verified against `reference_notes/REMAINING_EXEMPLAR_SOURCE_MANIFEST.md`.
- [x] PDF SHA-256 verified: `889714dc23dd390a5beb0f57f835443fceec1b721f0f038aa989f1f9d08c1de6`.
- [x] all 14 pages rendered at 200 DPI and visually inspected at readable scale.
- [x] contact sheet created and used for orientation.
- [x] Mathpix MD SHA-256 verified: `aaa236fa824ccda932ccc820549ccbac0be506d1064973f67da3b24b4c439557`.
- [x] Mathpix verified complete from title/abstract/DOI through reference [48] and author biographies.
- [x] cross-checked 11 figure captions, Table I, two algorithm blocks, section headings, and numbered equations (1)–(12) against the PDF.
- [x] full individual exemplar analysis completed.
- [x] final exemplar card + verification manifest written.
- [x] checklist, registry, candidate log, handoff, and Workspace Control progress updated.

**Final card:** `reference_notes/papers/2026_gretel_spectrum_anomaly/exemplar_card.md`  
**Verification:** `reference_notes/papers/2026_gretel_spectrum_anomaly/manifest_verified.json`

**Key transfer:** hold an explicit operating constraint fixed, then decompose robustness into distinct reviewer questions: severe-condition behavior, mechanism/ablation, calibration, error modes, and computational/deployment cost. Preserve the strong question-by-question Results organization, but not GRETEL's internal score-definition and threshold inconsistencies or its lack of a dedicated Discussion/limitations section.

### 8.6 HADES-IoT extended — COMPLETE
- [x] exact 19-page IEEE Xplore published PDF verified against reference_notes/REMAINING_EXEMPLAR_SOURCE_MANIFEST.md.
- [x] PDF SHA-256 verified: 7b9573e8c1fba4f7a67061a36c1721056330714e688d3f4ee0552b805c6aa65d.
- [x] all 19 pages rendered at 200 DPI and visually inspected at readable scale.
- [x] contact sheet created and used for orientation.
- [x] Mathpix MD SHA-256 verified: a56f2473fbcf4630b90b4c6ac4e03ee4012ac641e13be055d584a9729be3e3ac.
- [x] Mathpix verified complete from title/abstract/DOI through reference [68] and all five author biographies.
- [x] cross-checked 7 figure captions, 5 tables, section headings, and the unnumbered/inline cryptographic expressions in Section VI against the PDF; no numbered equation sequence is used.
- [x] full individual exemplar analysis completed.
- [x] final exemplar card + verification manifest written.
- [x] checklist, registry, candidate log, source manifest, context, handoff, and Workspace Control progress updated.

**Final card:** reference_notes/papers/2022_hades_iot_extended/exemplar_card.md  
**Verification:** reference_notes/papers/2022_hades_iot_extended/manifest_verified.json

**Key transfer:** explicitly separate prior-conference contributions from journal extensions in the Introduction, make every extension earn its space through a corresponding section/evaluation/operational question, and use Discussion to stress-test deployment assumptions, attack coverage, and future-work boundaries.

**Stop rule:** do not add more papers merely to enlarge the library. Add another exemplar only if a named communication gap remains after this set.

---

# 9. Individual exemplar analysis — COMPLETE

For every fully ingested paper, answer independently:

- [x] Why is this paper in the library?
- [x] Which specific manuscript section/artifact does it teach?
- [x] What does it do unusually well?
- [x] What is its rendered total length?
- [x] Approximately how much page area/space does each major section consume?
- [x] How does page 1 establish the problem and contribution?
- [x] How does it transition from prior work / prior feasibility to the new archival question?
- [x] How does it explain method inputs/outputs/assumptions?
- [x] How does it stage equations relative to prose/figures?
- [x] How many figures/tables appear and where?
- [x] What job does each major figure/table perform?
- [x] How does Results progress from aggregate metrics to conditions/mechanisms/failures?
- [x] How are negative results / failure regimes treated?
- [x] What does Discussion do that Results does not?
- [x] How are limitations stated?
- [x] How is reproducibility communicated?
- [x] What prose rhythms / paragraph structures improve readability?
- [x] What should be emulated?
- [x] What should **not** transfer?
- [x] What concrete transferable heuristics emerge?
- [x] Which heuristics are specific to this paper versus repeated across exemplars?

**Output per paper:** final exemplar card under `reference_notes/papers/<slug>/exemplar_card.md`.

---

# 10. Journal heuristic synthesis — COMPLETE

Do not draft broadly until this synthesis exists.

Create one synthesized rule set covering:

## 10.1 Overall article architecture
- [x] Best conference->journal extension framing.
- [x] Best 10–12-page working manuscript pacing for the MTH602 draft.
- [x] What belongs early vs late.
- [x] Whether explicit research questions help this paper.
- [x] Related Work placement.
- [x] Discussion placement and function.
- [x] Reproducibility placement.

## 10.2 Section-specific heuristics
- [x] Abstract.
- [x] Introduction.
- [x] Background / Related Work.
- [x] Methodology.
- [x] Experimental Design.
- [x] Results.
- [x] Discussion / Limitations.
- [x] Conclusion / Future Work.

## 10.3 Visual heuristics
- [x] figure density;
- [x] table density;
- [x] single-column vs double-column roles;
- [x] caption length/style;
- [x] figure introduction order;
- [x] how much prose each visual needs;
- [x] how to sequence F1–F8 / T1–T4 without overwhelming the reader.

## 10.4 Writing-style heuristics
- [x] paragraph purpose and length;
- [x] orientation sentences;
- [x] equation setup;
- [x] claim->evidence->interpretation pattern;
- [x] mechanism explanation;
- [x] transitions;
- [x] how much repetition is helpful vs wasteful in a journal article;
- [x] terminology discipline.

## 10.5 Reviewer-proof heuristics
- [x] hostile-reviewer ambiguity traps.
- [x] low-effort-reviewer cognitive-load traps.
- [x] plain-language definitions required.
- [x] no-leakage explanation requirements.
- [x] deployable-vs-diagnostic oracle labels.
- [x] operating-point / known-rejection explanation.

**Output:** `reference_notes/JOURNAL_COMPOSITION_HEURISTICS.md` — COMPLETE.

---

# 11. Manuscript blueprint / page architecture — COMPLETE

Only after Phase 10.

- [x] Decide final working article title.
- [x] Freeze core journal narrative in 3–5 sentences.
- [x] Freeze contribution list.
- [x] Freeze section order.
- [x] Build approximate page/column budget from actual journal exemplars.
- [x] Assign F1–F8 / T1–T4 to sections.
- [x] Decide which visuals are main-text vs optional/appendix/supplement candidates.
- [x] Decide where historical MILCOM results are introduced.
- [x] Decide conference-extension disclosure language.
- [x] Decide whether explicit RQ1/RQ2/etc. improves readability.
- [x] Define what the reader must know before each equation/figure.
- [x] Define Discussion questions.
- [x] Define limitations list before prose drafting.

### Working page target

- MTH602 course draft: approximately 10–12 IEEE-style pages.
- Course hard boundary: remain under 20 pages unless absolutely necessary.
- Do **not** treat 12 pages as an official IoT-J hard limit.
- Do not prematurely compress to an assumed journal billing threshold before the science/story is stable.

**Output:** `MANUSCRIPT_BLUEPRINT.md` — COMPLETE.

---

# 12. Journal manuscript construction — PENDING

The MTH602 final report **is this manuscript**, not a separate school-only report.

## 12.1 Source setup

- [x] Create/verify IEEE journal LaTeX source root.
- [x] Preserve MILCOM paper unchanged.
- [x] Reuse MILCOM source selectively where scientific truth is unchanged.
- [x] Wire generated journal figures/tables.
- [x] Establish references.bib.
- [x] Add prior-conference-paper disclosure as appropriate.
- [x] Confirm build environment (GitHub Actions exact-head workflow `dqnguard-journal-manuscript.yml`).

## 12.2 Draft order — evidence-heavy sections first

### Methodology additions
- [x] target-blind surrogate selection problem.
- [x] Rules A/B/C.
- [x] Rule B / Rule C complementary-expert interpretation.
- [x] B-margin definition.
- [x] B/C gate.
- [x] outer leave-one-target-out threshold fit.
- [x] leakage firewall.
- [x] deployable vs diagnostic quantities.

### Experimental Design
- [x] PA/task definition needed for this journal article.
- [x] 20 ordered target-surrogate directions.
- [x] six replication settings.
- [x] 120 directional cases.
- [x] DQNGuard / DQN-IDS-style / VarMax.
- [x] selector evaluation.
- [x] random expectation.
- [x] diagnostic oracles.
- [x] metrics: U-F1, KR, OSR macro-F1.
- [x] uncertainty/statistical reporting.
- [x] exact provenance and evidence boundaries.

### Results
- [x] surrogate-transfer heterogeneity.
- [x] method-level comparison.
- [x] selector A/B/C behavior.
- [x] B/C complementarity.
- [x] gate mechanism.
- [x] cross-fitted gate performance.
- [x] catastrophic-tail suppression.
- [x] PA2/Burst story.
- [x] residual PA4/Hop miss.
- [x] regret/rank.
- [x] seed responsiveness.
- [x] oracle-gap accounting.

### Discussion / limitations / reproducibility
- [x] why surrogate identity matters.
- [x] structural vs random instability.
- [x] why direct VarMax common-threshold competition does not mechanically transfer to surrogate-specific DQNGuard scorers.
- [x] B/C gate as expert-selection adaptation of surrogate-all philosophy.
- [x] five-PA taxonomy limitation.
- [x] single dataset/capture lineage limitation.
- [x] surrogate-availability assumption.
- [x] residual failure cases.
- [x] diagnostic-oracle boundary.
- [x] generated surrogates as future work.
- [x] multiple simultaneous unknowns as future work.
- [x] broader protocols/datasets as future work.
- [x] reproducibility statement.

## 12.3 Adapt front matter after technical core stabilizes

### Introduction
- [x] operational RF problem.
- [x] fixed-surrogate MILCOM success.
- [x] unresolved robustness question.
- [x] why surrogate-transfer risk matters.
- [x] journal contribution.
- [x] explicit distinction from “conference paper + more experiments.”

### Related Work
- [x] OSR/OOD/calibration lineage.
- [x] varMax.
- [x] DQN-IDS.
- [x] RF multi-domain/open-set lineage.
- [x] targeted robustness/generalization/model-selection references.
- [x] no broad literature padding.

### Abstract — write late
- [x] 150–250 words if IoT-J remains the target.
- [x] one paragraph.
- [x] same story as body.
- [x] key result numbers verified from generated evidence.
- [x] no hidden caveats.

### Conclusion — write last
- [x] summarize answered journal question.
- [x] no new claims.
- [x] concise future-work boundary.

---

# 13. Manuscript three-view review loop — FIRST COMPLETE PASS DONE; MATHPIX VIEW PENDING

Exact reviewed manuscript source:
- PADataset commit: `cc9cb19a71b4958ee14371ea1f51c61061b52d08`
- GitHub Actions build: `46771599470`
- artifact: `dqnguard-journal-manuscript` / ID `15551113721`
- PDF SHA-256: `df1e41fb3ec77aa81e987625ffdaeb9ec668b45f75c3a0ac536aace715d78ca4`
- page count: **10**
- review record: `manuscript/REVIEW_2026-12-01.md`

After each substantial coherent revision:

- [x] Compile the intended LaTeX source.
- [x] Confirm build success, not merely PDF existence.
- [x] Record commit/diff.
- [x] Record PDF SHA-256.
- [x] Render every page to PNG at 200 DPI.
- [ ] Generate Mathpix MMD from the same PDF — current ChatGPT tool surface has no Mathpix/MMD connector.
- [x] Verify page count.
- [x] Visually inspect every page individually at readable scale.
- [ ] Inspect semantic structure/equations/captions in MMD — blocked only on the unavailable Mathpix/MMD surface; source/PDF/log semantic checks were completed but are not substituted for MMD.
- [x] Check stale-build path risk.
- [x] Review page/column breaks.
- [x] Review whitespace.
- [x] Review figure/table scale.
- [x] Review section pacing.
- [x] Review claim/evidence consistency.

Build-log result:
- no undefined citations;
- no undefined references;
- only benign underfull-box warnings and one 1.4109-pt overfull vertical box;
- generated bibliography cites the DQNGuard MILCOM paper through NSF PAR record `10720777` with no DOI.

Layout result:
- initial 11-page build had major page-7/page-9 whitespace and a mostly empty references page;
- float/bibliography-flow revision reduced the manuscript to 10 pages;
- the final 10-page render has no clipped content, stranded figures, broken columns, or major whitespace defect;
- lower-half whitespace on the final references page is intentional/acceptable.

Repeat the complete loop after any future material manuscript revision.

---

# 14. Reviewer-style manuscript audit — COMPLETE

Score diagnostically, not to maximize an artificial total.

- [x] problem framing/significance.
- [x] novelty/contribution clarity.
- [x] technical correctness.
- [x] method explanation.
- [x] experimental rigor/fairness.
- [x] results narrative.
- [x] claim/evidence alignment.
- [x] limitations/claim boundaries.
- [x] abstract quality.
- [x] figure/table usefulness/readability.
- [x] page economy.
- [x] overall readability / reviewer effort.

- [x] Identify weakest reviewer-facing dimension.
- [x] Fix that dimension next.
- [x] Re-score after targeted revision.

Primary weaknesses found and repaired:
1. float/page economy: page 7 and page 9 had large dead zones; repaired with bounded IEEE float-flow changes and final bibliography balancing;
2. internal drafting jargon leaked into manuscript prose (`manuscript blueprint`, `reproducibility package`, `page-pressure`, repeated project-state `frozen` wording); removed;
3. pooled-length provenance was sharpened to pooled feature length `L=16,384` while preserving the historical 8,192 manuscript-provenance conflict.

Remaining non-blocking presentation cost:
- F2/F3 are information-dense by design;
- final references page is only partially filled.

---

# 15. Mandatory hostile/low-effort-reader clarity pass — COMPLETE

This pass was run on the complete 10-page manuscript at `cc9cb19a...`.

## Hostile-reader pass
- [x] Search for claims that can be interpreted more broadly than intended.
- [x] Search for ambiguous subject/object references.
- [x] Search for undefined assumptions.
- [x] Search for inconsistent baseline language.
- [x] Search for hidden calibration/evaluation leakage ambiguity.
- [x] Search for places a diagnostic oracle could be mistaken as deployable.
- [x] Search for figures whose message is not stated explicitly.
- [x] Search for claims whose evidence is too far away.
- [x] Search for missing limitations that invite overclaim objections.

Key result:
- every oracle is labeled retrospective/diagnostic and non-deployable where introduced or interpreted;
- held-out-target leakage boundaries are explicit across Methodology, Experimental Design, Results, and Discussion;
- RF-adapted DQN-IDS-style is not presented as a literal reproduction;
- KR remains paired with unknown-detection gains;
- residual Hop/PA4 failure, five-PA scope, single-lineage scope, candidate-surrogate assumption, and unevaluated generated/multiple-unknown extensions remain explicit.

## Low-effort-reader pass
- [x] Can reader explain the task after Introduction?
- [x] Can reader explain method input/output without equations?
- [x] Can reader explain why a surrogate exists?
- [x] Can reader explain what Rule B measures?
- [x] Can reader explain what Rule C measures?
- [x] Can reader explain why the B-margin chooses between experts?
- [x] Can reader explain cross-fitting/no leakage?
- [x] Can reader explain U-F1 vs KR vs OSR macro-F1?
- [x] Can reader explain why random surrogate selection is a meaningful baseline?
- [x] Can reader explain why the oracle is diagnostic?
- [x] Can reader explain the PA2 catastrophic-tail result?
- [x] Can reader explain the remaining PA4/Hop weakness?
- [x] Can reader state the exact journal contribution in one sentence?

## Decompression
- [x] Inventory compressed passages.
- [x] Estimate confusion risk.
- [x] Estimate added-line cost.
- [x] Rank by clarity improvement per line.
- [x] Spend available page budget on highest-value clarity fixes.
- [x] If over budget, cut redundancy before necessary explanation.

Highest-value final edits were terminology/provenance clarification rather than adding new scientific content; the final manuscript remains 10 pages.

---

# 16. Professor/advisor feedback pass — READY

- [x] Compile stable complete draft.
- [x] Provide actual rendered PDF.
- [ ] Collect professor/advisor comments.
- [ ] Classify each comment:
  - scientific correctness;
  - missing evidence;
  - reviewer confusion;
  - scope/claim boundary;
  - prose clarity;
  - visual/layout;
  - venue/style.
- [ ] Apply targeted revisions.
- [ ] Re-run evidence checks.
- [ ] Re-run three-view review.
- [ ] Re-run hostile/low-effort-reader pass.

---

# 17. MTH602 final presentation — PENDING

Presentation requirement: ~10 minutes. Use the manuscript's frozen evidence; do not build a separate scientific story.

## 17.1 Narrative

- [ ] problem / operational significance.
- [ ] original fixed-surrogate DQNGuard result.
- [ ] new scientific question: surrogate robustness.
- [ ] experimental design: 20 directions × 6 reps.
- [ ] target-surrogate heterogeneity.
- [ ] method comparison.
- [ ] selectors A/B/C.
- [ ] B/C gate intuition.
- [ ] key gate result / tail suppression.
- [ ] limitations / future work.
- [ ] conclusion.

## 17.2 Likely slide count

Target approximately 9–11 substantive slides, then adjust by rehearsal.

- [ ] Title.
- [ ] Problem and why it matters.
- [ ] DQNGuard / prior MILCOM baseline.
- [ ] Journal/MTH602 robustness question.
- [ ] Study design.
- [ ] F1/F2 robustness evidence.
- [ ] F3/F4 method + selector progression.
- [ ] F5/F6 gate mechanism / target behavior.
- [ ] F7/F8 regret/seed responsiveness as space permits.
- [ ] Key findings.
- [ ] Limitations/future work + takeaway.

## 17.3 Course rubric

- [ ] clearly define project/goals.
- [ ] explain significance/applications.
- [ ] summarize mathematical/algorithmic details.
- [ ] mention publicly available related implementations/code.
- [ ] outline completed work/progress.
- [ ] rehearse to fit within ~10 minutes.
- [ ] slides readable at presentation scale.

---

# 18. Final mechanical / reproducibility verification — PENDING

Manuscript:

- [x] build from intended source root.
- [x] no unresolved citations.
- [x] no unresolved references.
- [x] no accidental overfull/underfull layout defects that impair reading.
- [x] all included figures/tables referenced.
- [x] all included captions match actual content.
- [x] exact experiment constants cross-checked against paper ground truth / tracked evidence.
- [x] terminology/acronyms consistent.
- [x] page count within MTH602 requirement (10 IEEE-style pages).
- [x] PDF visually reviewed page-by-page.
- [x] source commit recorded.
- [x] final reviewed PDF SHA-256 recorded.
- [x] clean CI export artifact downloaded and validated.

Presentation:

- [ ] exact same scientific numbers as manuscript.
- [ ] all slide plots trace to frozen generated assets.
- [ ] rehearsal within time.
- [ ] no unreadable figures.
- [ ] no new unsupported claim introduced for oral presentation.

---

# 19. Current resume point

**Current phase:** Phase 16 — stable manuscript ready for professor/advisor feedback; Phase 17 presentation preparation may proceed from the same frozen evidence.

**Stable manuscript source:** `cc9cb19a71b4958ee14371ea1f51c61061b52d08`.

**Stable manuscript build:** GitHub Actions run `46771599470`, 10 pages, PDF SHA-256 `df1e41fb3ec77aa81e987625ffdaeb9ec668b45f75c3a0ac536aace715d78ca4`.

**Completed:** six exemplars; cross-paper synthesis; manuscript blueprint; complete manuscript draft; exact-head CI build; page-layout repair; reviewer-style audit; hostile/low-effort-reader clarity pass; manuscript-side mechanical verification.

**Remaining manuscript tooling item:** Mathpix MMD generation + MMD semantic cross-check of the final PDF. No Mathpix/MMD connector is available in the current ChatGPT tool surface; do not falsely mark this complete.

**Do next:** obtain professor/advisor feedback on the stable rendered PDF and/or begin the ~10-minute MTH602 presentation from the frozen manuscript story. Apply only targeted manuscript revisions, then rerun the build/visual/clarity loop.

**Do not do next:** reopen selector experiments, generated-surrogate experiments, historical evidence mutation, or new exemplar collection without a concrete evidence/communication gap.

---

# 20. Source-of-truth hierarchy

When documents disagree, use this order:

1. current durable Workspace Control task capsule;
2. this checklist for paper-production phase/status;
3. `PAPER_GROUND_TRUTH.md` for scientific truth;
4. `PAPER_EVIDENCE_MAP.md` and `DATA_REGISTRY.md` for evidence/provenance;
5. generated/tracked data and renderer source;
6. `REVIEWER_CLARITY_DOCTRINE.md` for final reviewer-facing rewrite rules;
7. synthesized current-journal heuristics once created;
8. MILCOM carry-forward heuristics;
9. historical composition records only as supporting evidence.

If a historical note conflicts with current tracked evidence or this workflow, do not silently follow the historical note.
