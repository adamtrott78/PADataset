# Dot Handoff — DQNGuard TDSC Journal Extension

## Mission

Take the initial manuscript and locked evidence package through: (1) section-by-section scientific/editorial audit, (2) figure-by-figure audit and generation, (3) IEEE LaTeX composition, and (4) page-budget refinement. Do not reopen locked scientific decisions unless the user or advisor explicitly does so.

## Bind the work

- Repository: `adamtrott78/PADataset`
- Branch: `mth602-final-multisurrogate-dqnguard-v1`
- Work from the exact handoff commit supplied by the user, not an unrecorded moving branch tip.
- Before any edit, record `git rev-parse HEAD` and verify that `tdsc_methodology/24_STEP1_AUTHORITATIVE_DECISION_REGISTER.md` and this handoff exist at that SHA.

## Read in this order

1. `papers/dqnguard_journal_extension/PACKAGE_INDEX.md`
2. `tdsc_methodology/24_STEP1_AUTHORITATIVE_DECISION_REGISTER.md`
3. `tdsc_methodology/25_STEP2_MANUSCRIPT_SKELETON.md`
4. `tdsc_methodology/26_INITIAL_DRAFT_STATUS.md`
5. `tdsc_methodology/28_FIGURE_SPECIFICATIONS.md`
6. `tdsc_methodology/29_TABLE_SPECIFICATIONS.md`
7. `manuscript/main.tex` and `manuscript/sections/tdsc/`
8. `manuscript/references.bib`

For composition heuristics and provenance, use the methodology README and the exemplar-derived files it routes to, especially `03_PRIOR_HEURISTICS_REUSE_MAP.md`, `08_TDSC_TECHNICAL_HEURISTICS.md`, `09_COMPOSITION_WRITING_HEURISTICS.md`, `11_TDSC_COMPOSITION_HEURISTICS.md`, `13_TDSC_PUBLICATION_VOCABULARY.md`, and `14_PUBLICATION_VOCABULARY_AUDIT.md`. The locked decision register prevails over any conflict.

## Section audit protocol

Audit Abstract, Introduction, Related Work, Background/Problem, Geometry Method, Experimental Design, Results, Discussion/Limitations, and Conclusion in order. For each section, settle with the user:

1. exact prose and paragraph order;
2. positive claim strength (state what the article demonstrates, not a catalog of what it does not claim);
3. locked terminology and abbreviation-first-use behavior;
4. claim-to-source and claim-to-result evidence;
5. transition into and out of the section;
6. how each referenced figure/table is introduced and interpreted.

Commit each ratified section. Preserve target quarantine, comparison units, and exact numbers. Never use internal behavior indices in the paper; use Scan, Burst, Sustain, Hop, and Replay.

## Locked scientific invariants

- Six robustness replications are five data partitions at training seed 0 plus one additional training seed on the reference partition; this is not a factorial design.
- The 5% calibration budget is the 95th percentile of known-calibration unknown scores; held-out Known rejection is measured and is not guaranteed to equal 5%.
- Fixed DQNGuard: U-F1 `0.6975 ± 0.3056`, KR `0.0557 ± 0.0090`, OSR macro-F1 `0.8037 ± 0.1375` over 120 cases.
- RF-adapted DQN-IDS confidence head: `0.3106 ± 0.3477`, `0.1782 ± 0.3042`, `0.5579 ± 0.1449`.
- VarMax Surrogate-all: `0.7184 ± 0.2099`, `0.1459 ± 0.0289`, `0.7599 ± 0.0867`.
- Geometry-adaptive DQNGuard over 30 groups: U-F1 `0.9104 ± 0.1093`, CI `[0.8696, 0.9512]`; KR `0.0562 ± 0.0060`, CI `[0.0539, 0.0584]`; OSR `0.9039 ± 0.0718`, CI `[0.8771, 0.9307]`.
- Paired Unknown-F1 gains: `0.0570` over confidence geometry, `0.0819` over feature geometry, `0.2129` over random surrogate expectation.
- Higher-performing geometric view selected in `24/30`; among nomination disagreements, `22/28`; gap closure `87.1%`; mean/median/worst regret `0.0314/0/0.2947`.
- Retire `0.7055`, `0.1864`, and `0.7060` everywhere.

## Terminology contract

Use: `confidence-space geometry`, `feature-space geometry`, `geometry-adaptive surrogate selection`, `geometry selector upper bound`, `ideal surrogate upper bound`, `RF-adapted DQN-IDS confidence head`, `VarMax Surrogate-all`, `Unknown F1`, `Known rejection`, and `OSR macro-F1`. Introduce every abbreviation in expanded form on first use. Do not use Rule A/B/C, oracle, DQN-IDS-style, or internal preliminary-action numbers.

## Figure/table work

- Figure 1 is locked. Preferred placement is top of page 2; top of page 3 is the fallback. Compile its repository TikZ source or use the accepted user-supplied PDF.
- Generate only Figures 2--4 and Tables I--II as specified in files 28 and 29. Audit each design with the user before calling it final.
- Every generated asset must have deterministic source, canonical-data inputs, assertions, vector PDF output, and a review preview. Preserve the exact plotting table.
- Do not revive redundant older comparator heatmaps, study-evolution tables, or exploratory figure sequences unless the user explicitly chooses them during audit.

## LaTeX and page-budget work

Use `manuscript/main.tex` and the `sections/tdsc/` sources. First produce a clean, evidence-complete composition. The 12-page limit includes references. Permit the first audited composition to run slightly long only when needed, target under 12.25 pages, and reject 12.5 pages or more. After advisor critique, compress strategically to 12 pages: remove repetition and consolidate presentation before shortening scientific explanations or limitations.

Run at minimum: two LaTeX passes around BibTeX, unresolved-reference/citation scan, overfull-box scan, font/vector inspection for figures, and a manual page-by-page visual audit. Record toolchain versions and exact build command.

## Advisor decisions and revision plan

The December 8 discussion closed the prior advisor gates. For the first draft, retain the existing Introduction and CWoS framing, keep Nathaniel D. Bastian on the byline, and include the MILCOM disclosure and funding acknowledgment after the Conclusion. The funding paragraph retains the supplied MILCOM agreement and grant numbers and disclaimer. NSF Grant 2234915 is UMass Dartmouth's CyberCorps Scholarship for Service award. Track later analyses, extension wording, and feedback from the first-draft read in [Second-draft additions](30_SECOND_DRAFT_ADDITIONS.md). Adam will send Bastian the near-final manuscript for review before submission.

The 12-page submission limit and Figure 1 banner remain settled. The NUWC anecdote is excluded.

## Completion condition

The handoff is complete only when every section and every figure/table has been audited with the user, the final paper compiles reproducibly, all claims trace to canonical evidence, pre-submission reviews and disclosure requirements are complete, and the PDF fits the 12-page submission limit without degrading the central argument.
