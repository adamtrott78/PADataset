# DQNGuard Journal Extension — Current Chat Handoff

**Task:** `mth602-final-multisurrogate-dqnguard-v1`  
**Status:** IN_PROGRESS  
**Current phase:** Phase 16 — stable manuscript ready for advisor feedback; presentation preparation is next  
**Scientific experiments:** FROZEN

## Stable manuscript

- PADataset manuscript source commit: `cc9cb19a71b4958ee14371ea1f51c61061b52d08`
- CI workflow: `DQNGuard Journal Manuscript Build`
- successful run: `46771599470`
- artifact ID: `15551113721`
- page count: **10**
- PDF SHA-256: `df1e41fb3ec77aa81e987625ffdaeb9ec668b45f75c3a0ac536aace715d78ca4`
- review record: `manuscript/REVIEW_2026-12-01.md`

The final build has no undefined citations or references. All 10 pages were rendered at 200 DPI and inspected individually. The earlier page-7/page-9 float voids were repaired. The final references page is intentionally only partially filled.

## Bibliographic correction

The prior DQNGuard MILCOM paper currently has **no DOI**. The manuscript bibliography uses the NSF Public Access Repository record:

`https://par.nsf.gov/biblio/10720777`

Do not invent or infer a DOI.

## Final claim boundary

Supported central claim:

> Surrogate identity is a major source of DQNGuard transfer risk, but complementary target-blind surrogate selectors can be combined with a single outer-cross-fitted confidence-margin gate to recover much of the retrospective oracle opportunity while preserving a low known-rejection operating point and suppressing catastrophic selector failures.

Keep explicit:
- U-F1 `0.9104`
- KR `0.0562`
- OSR macro-F1 `0.9039`
- Rule-C large-loss cases demoted: `7/7`
- residual Hop/PA4 p1t0 regret: `0.2947`
- full oracle and B/C meta-oracle are diagnostic/non-deployable
- five-PA, one-capture-lineage, candidate-surrogate, and one-held-out-unknown limitations
- generated surrogates / multiple simultaneous unknowns / broader independent datasets are Future Work

Do not claim universal robustness, oracle deployment, generated-surrogate evaluation, or equivalence between the historical MILCOM partition and the 120-direction journal study.

## Review state

Completed:
- six exemplar analyses;
- journal-composition synthesis;
- manuscript blueprint;
- full technical/front-matter draft;
- exact-head CI build;
- page-layout repair;
- claim/evidence audit;
- reviewer-style audit;
- hostile-reader audit;
- low-effort-reader audit;
- manuscript-side mechanical/reproducibility checks.

One tooling item remains:
- final-PDF Mathpix MMD generation and MMD semantic cross-check. Current ChatGPT tools expose no Mathpix/MMD connector; source/PDF/log checks are complete but are not a substitute.

## Immediate next action

1. Obtain professor/advisor feedback on the stable 10-page PDF **and/or** begin the ~10-minute MTH602 presentation using the same frozen story and generated evidence.
2. Apply only targeted manuscript revisions from concrete feedback.
3. After any material manuscript change, rerun exact-head CI, PDF hash/page render audit, reviewer/clarity checks, and final mechanical verification.
4. Do not reopen scientific experiments unless a genuine manuscript evidence gap is identified.

## Authority note

The last accepted live Workspace Shell/front-door synchronization was for the earlier manuscript checkpoint `b7d40dc7f5cc4e217a66ac17f7fbeb5c377a0f52` under Workspace Control authority `93c1eebea4bf1ffdbe35fc15ee9f570e25bba555`.

The manuscript branch has advanced since then through layout/prose review. Before using Workspace Shell against the newer final paper checkpoint, perform one bounded task-state/authority refresh to the final PADataset branch head. Do not weaken or bypass the SHA gate.

## Resume doctrine

- Evidence first.
- No new experiments by default.
- Preserve exact claim/evidence boundaries.
- Pair unknown-detection gains with KR.
- Keep diagnostic vs deployable quantities explicit.
- Write for both hostile nitpickers and rushed good-faith reviewers.
- Page count is an information budget.
