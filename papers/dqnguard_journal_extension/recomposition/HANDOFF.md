# DQNGuard Archival Recomposition — Fresh-Chat Handoff

## Durable authority

Workspace Control task:
`tasks/active/dqnguard-archival-recomposition-v1.json`

Parent:
`tasks/active/mth602-final-multisurrogate-dqnguard-v1.json`

Parallel infrastructure task:
`tasks/active/padataset-public-reproducibility-release-v1.json`

Paper branch:
`mth602-final-multisurrogate-dqnguard-v1`

Public-release branch:
`padataset-public-reproducibility-release-v1`

Scientific experiments are **FROZEN**.

---

# 1. Pre-recomposition baseline

PADataset stable review checkpoint:
`ff8446b43bfa8a550845a9e3be24f9d2287a1a82`

Stable pre-recomposition manuscript source:
`cc9cb19a71b4958ee14371ea1f51c61061b52d08`

Reviewed pre-recomposition PDF:
- 10 pages
- SHA-256 `df1e41fb3ec77aa81e987625ffdaeb9ec668b45f75c3a0ac536aace715d78ca4`
- build run `46771599470` SUCCESS

That baseline must remain recoverable.

---

# 2. Why the recomposition exists

The scientific story was strong, but the middle of the draft exposed internal experiment vocabulary and a figure set created before the manuscript-composition heuristics were mature.

User review verdict:
- Sections I–II: strong; targeted edits only.
- Section III: strong basis; needed self-contained inherited-method explanation and terminology cleanup.
- Sections IV–V and visual system: primary rebuild target.
- Discussion/Conclusion: needed new geometry framing, public-facing limitations, and significance-first ending.

The central repair is to treat the repository's experiment vocabulary as an internal interface and create a separate publication-facing interface.

---

# 3. New scientific framing

The old Rule B / Rule C framing has been replaced in reader-facing prose by two complementary geometric views:

- **confidence-space geometry**: top-1 confidence drop, top-two gap drop, entropy rise;
- **feature-space geometry**: surrogate separation in the learned embedding.

Working public names:
- confidence-geometry shift score;
- confidence-geometry selector;
- feature-geometry margin;
- feature-geometry selector;
- confidence-geometry margin;
- geometry-adaptive surrogate selector.

Frozen gate direction:
- confidence-geometry margin below threshold -> confidence-geometry selector;
- margin at/above threshold -> feature-geometry selector.

Critical claim:
**samples, labels, and outcomes from the true held-out target unknown are unavailable during surrogate selection and threshold fitting.**

Rule A is no longer part of the main method. It is retained only as the **surrogate-recall baseline** in selector comparisons.

---

# 4. Exact replication semantics

Recovered from accepted robustness execution provenance.

Internal IDs:
- p0t0 = reference replication;
- p1t0 = partition replication 1;
- p2t0 = partition replication 2;
- p3t0 = partition replication 3;
- p4t0 = partition replication 4;
- p0t1 = training-seed replication on the reference partition.

Exact ownership:
- partition seed changes train/validation/test partitioning, open-set partitioning, and deterministic calibration subsampling;
- training seed changes backbone parameter initialization, Python/NumPy/PyTorch/CUDA RNG, dropout/stochastic training behavior, and DataLoader ordering;
- DQNGuard evaluator seed remains fixed at 42.

The final study is **not** a full factorial:
- five partition realizations at training seed 0;
- one extra retraining of the reference partition at training seed 1.

Do not print p#t# IDs in the paper.

Primary durable source:
`REPLICATION_SEMANTICS.md`

---

# 5. Original-versus-current evidence reconciliation

There are three distinct evidence objects.

## Original fixed-Scan evaluation
- U-F1 0.8646
- KR 0.0500
- OSR macro-F1 0.8806
- four target folds
- fixed Scan surrogate
- historical operating-point reference

## Original one-realization Target–Surrogate Matrix
- all 20 ordered directions
- mean U-F1 0.4114
- Scan-surrogate column mean 0.7908
- preliminary pairwise leave-two-out backbones
- representative config used one epoch

## Present robustness study
- 20 directions × six replications = 120 cases
- U-F1 0.6975 ± 0.3056
- KR 0.0557 ± 0.0090
- OSR macro-F1 0.8037 ± 0.1375
- reference-replication 20-direction mean U-F1 0.6656
- six-replication Scan-surrogate mean 0.8178
- finalized HPO-selected t007 backbone recipe
- target quarantined from model selection
- known-validation checkpoint selection
- five partitions + one training-seed replication

Do not claim:
- the new matrix improved solely because training was longer;
- Scan degraded solely because of a seed;
- the old fixed-Scan 0.865 and old matrix Scan 0.791 are the same experimental baseline.

Primary durable source:
`ORIGINAL_VS_CURRENT_EXPERIMENTS.md`

---

# 6. Durable recomposition artifacts

All are under:
`papers/dqnguard_journal_extension/recomposition/`

Core:
- `USER_REVIEW_2026-12-02.md`
- `TERMINOLOGY_AND_LABEL_HEURISTICS.md`
- `FIGURE_TABLE_HEURISTICS.md`
- `EXTENSION_RETREADING_HEURISTICS.md`
- `PROSE_STYLE_HEURISTICS.md`
- `VENUE_CONSTRAINTS_2026-12-02.md`
- `REPLICATION_SEMANTICS.md`
- `PAPER_FACING_DICTIONARY.md`
- `ORIGINAL_VS_CURRENT_EXPERIMENTS.md`
- `VISUAL_SELECTION_BLUEPRINT.md`
- `HERO_FIGURE_SPEC.md`
- `RECOMPOSED_ARTICLE_ARCHITECTURE.md`

These files contain the reasoning behind the manuscript and must be read before making new structural decisions.

---

# 7. Completed recomposition commits

1. `df9b6a56c88992fbf863ad92c96a3d9d46380077`
   - full user-review digest;
   - terminology, figure/table, extension, and style heuristics;
   - venue constraints.

2. `f2f345bf6811a9acdb0c9bf15677db293fd4ee2c`
   - exact replication semantics;
   - paper-facing dictionary;
   - original-versus-current experiment reconciliation.

3. `39a0c503a19590c5ef186205ff315edaf8cc6ced`
   - new visual-selection blueprint;
   - hero figure spec;
   - recomposed article architecture.

4. `a306999b3f8cab4df0d46991457063093534b9ce`
   - Section III rewritten around complementary geometry and explicit target quarantine.

5. `d64d189a7c9ea630ed076dc9eaaffacb865d5c55`
   - Section IV rebuilt;
   - study-evolution table added.

6. `de655e6ff7d385bbf8d09e7314f0b92492feb590`
   - reader-facing figure/table renderer package;
   - duplicate aggregate bar charts removed from build.

7. `b42b239efafb953494104abdbaa997675f754f2c`
   - Section V rewritten RQ-by-RQ against new visuals;
   - this exact head compiled SUCCESS and produced an 11-page layout-probe PDF.

8. `6adf9738a5b030eec95d025514c68ec9ed213b54`
   - Discussion/Limitations and Conclusion rebuilt around complementary geometry;
   - internal CSV/SHA provenance subsection removed.

9. `092f6d8a191d0318f8fe58bf92409c1be76d3b0d`
   - Abstract/Introduction/Related Work harmonized to new terminology.

10. `0722b72016ea2e7a17f3aae4e03729d538325df1`
    - new archival hero TikZ added and inserted into Methodology;
    - build failed only because a Makefile shell-variable loop was malformed before renderer execution.

11. `557d46be4fc60d8c0de4d2c37518b0a397801eca`
    - geometry regime-map labels/corner semantics polished;
    - study-evolution header hyphenation repaired.

12. `1d265be8c5f6b96e818411d0671b4a071e5fbe9d`
    - Makefile asset generation made explicit/deterministic after CI exposed the malformed loop.

Current branch head when this handoff was written:
`1d265be8c5f6b96e818411d0671b4a071e5fbe9d`

Always query the branch before resuming; it may have advanced.

---

# 8. Current manuscript state

Front matter:
- terminology harmonized;
- no A/B/C gate vocabulary;
- no DQN-IDS-style label;
- Abstract is ~198 words;
- Introduction preserves strong original structure but now describes the replicated protocol and geometry-adaptive contribution.

Methodology:
- self-contained RF transformations/CNN/DQNGuard explanation;
- adaptive average pooling to 16,384;
- explicit surrogate definition;
- explicit true-target quarantine;
- confidence/feature geometry;
- geometry-adaptive rule;
- outer leave-one-target-out fitting;
- retrospective upper bounds.

Experimental Design:
- exact OTA/capture description;
- original/current study evolution;
- exact replication design;
- finalized training regime;
- target quarantine;
- professional comparator labels;
- metrics/statistics.

Results:
- RQ1: DQNGuard heatmap;
- RQ2: two-panel alternate-method heatmaps + exact table;
- RQ3: selector table + geometry regime map + all three final-selector CIs;
- RQ4: residual target×replication regret matrix + compact regret distribution.

Discussion:
- structured surrogate dependence;
- confidence/feature geometry synergy;
- operating cost;
- leakage/deployment boundary;
- VarMax surrogate-all relationship;
- consolidated limitations/future work.

Conclusion:
- ends on significance, not a limitations list.

Title is **not frozen**; user explicitly wants to workshop the name later.

---

# 9. Visual-system state

Main intended figures:
1. new hero — `hero_dqnguard_geometry_pipeline.tex`;
2. DQNGuard target-surrogate heatmap;
3. RF-adapted DQN-IDS + VarMax two-panel comparator heatmap;
4. geometry-adaptive regime map;
5. residual-risk matrix;
6. compact regret distribution.

Main tables:
1. study evolution;
2. method summary;
3. selector summary.

Removed from main build:
- old aggregate method bars;
- old selector progression bars;
- old seed-choice grid.

Layout-probe findings from successful `b42b239e...` 11-page PDF:
- old page-7 right-column void is gone;
- Results pages are much denser and better organized;
- residual-risk matrix is effective;
- regret plot no longer implies negative F1;
- gate regime map needed annotation cleanup; fixed after the probe;
- study-evolution table header hyphenation needed cleanup; fixed after the probe.

The final hero-inclusive PDF still requires page-by-page visual audit.

---

# 10. Current immediate action

1. Wait for/check exact-head manuscript CI after `1d265be8...`.
2. If asset/hero/LaTeX build fails, repair only the exact failure.
3. Download the exact successful hero-inclusive PDF artifact.
4. Render every page at 200 DPI.
5. Inspect:
   - hero readability at print scale;
   - page count;
   - float order;
   - white-space regressions;
   - gate plot annotations;
   - study-evolution table;
   - Results->Discussion boundary;
   - conclusion/reference balance.
6. Apply only layout/readability repairs discovered by that render.
7. Update this handoff again with the successful PDF SHA/build run.
8. Update the Workspace Control child task stage from early heuristics to manuscript-render review only after the stable build exists.

Do not start presentation work.
Do not create the Overleaf ZIP until this recomposed article is stable enough for advisor review.
Do not reopen experiments.

---

# 11. Parallel public-release lane

The separate infrastructure worker should use:

Workspace Control:
`tasks/active/padataset-public-reproducibility-release-v1.json`

PADataset branch:
`padataset-public-reproducibility-release-v1`

That task owns:
- public repository cleanup/hygiene;
- reproducibility packaging;
- README/license/citation/dependency work;
- Kaggle-ready dataset staging;
- secret/path/link audits.

It must not compositionally edit this manuscript.

When it returns final public repository/data URLs, insert them into a short Data and Code Availability subsection.

---

# 12. Fresh-chat starter

Use:

`@GitHub https://github.com/adamtrott78/workspace-control Continue durable task tasks/active/dqnguard-archival-recomposition-v1.json. Then read papers/dqnguard_journal_extension/recomposition/HANDOFF.md and every referenced recomposition artifact before making structural decisions. Query the current PADataset paper branch head. Do not reopen experiments. Continue from the current exact-head manuscript build/layout audit.`

The user may be mostly offline. Continue objectively verifiable work without asking low-value questions.


---

# 13. Stable recomposed manuscript checkpoint — 2026-12-02

The first full heuristics-driven recomposition is now **STABLE FOR THE NEXT PHASE**.

Exact manuscript source commit:
`58e3ae229022a64773595983ecf4060c90bff50b`

Exact validation:
- GitHub Actions run: `47006628252`
- DQNGuard Journal Manuscript Build: **SUCCESS**
- asset regeneration: PASS
- archival hero TikZ compilation: PASS
- LaTeX build: PASS
- unresolved TODO check: PASS
- reference verification: PASS
- artifact upload: PASS

Exact PDF:
- pages: **11**
- SHA-256: `16997e5754950f108a98dba8d733c0e753e1f3ac527e9e73611bdefec5eb846f`

Final 200-DPI page audit:
- all 11 pages rendered and inspected;
- hero center heading no longer collides with the held-out-target callout;
- geometry regime map no longer has case-label collisions;
- target--surrogate heatmaps remain readable at page scale;
- residual-risk matrix is readable and exposes the Hop / Partition 1 miss;
- previous page-7 right-column whitespace defect is gone;
- redundant regret boxplot was removed after it created an almost-empty standalone page;
- Results now flows directly into Discussion on page 9;
- Discussion/Limitations and Conclusion/References fit cleanly on pages 10--11;
- no clipped text, broken glyphs, unresolved references, or figure overlap observed.

The current 11-page length is intentional. It leaves natural space for:
- a concise Data and Code Availability subsection once the public-release task returns final GitHub/Kaggle URLs;
- any advisor-directed clarification;
- venue-specific front/back-matter requirements.

Do not pad the article merely to reach 12 pages.

## Next composition work

1. Wait for the parallel public-release task to return final public repository/data URLs.
2. Insert a short Data and Code Availability subsection using those URLs.
3. Re-check current official TSP/TDSC venue requirements and choose venue based on the stable technical framing.
4. Apply only venue-required compression or formatting.
5. Build the self-contained advisor/Overleaf ZIP.
6. Obtain Gokhan's feedback.
7. Presentation follows the advisor-stable manuscript.

The scientific experiments remain frozen.

Any branch commit after `58e3ae22...` that only updates this handoff does **not** change the validated manuscript bytes; use `58e3ae22...` as the exact source identity for the stable PDF above.


---

# 14. User visual review — 2026-12-03

The user reviewed the first recomposed manuscript visually and approved the improved vocabulary/composition direction, especially the elimination of the previous whitespace problem.

The current visual system is **not advisor-ready**.

Detailed artifact critique is frozen in:
`papers/dqnguard_journal_extension/recomposition/USER_VISUAL_REVIEW_2026-12-03.md`

Version map:
`papers/dqnguard_journal_extension/recomposition/VERSION_HISTORY.md`

New working rule:
**revise one major visual artifact at a time, review it at manuscript scale, then continue.**

Order:
1. hero figure;
2. study-evolution table/concept;
3. comparator heatmap colorbar;
4. selector table;
5. geometry-adaptive regime plot;
6. residual-risk matrix;
7. full render audit.

Do not revert the improved manuscript terminology/composition while repairing visuals.
Do not reopen experiments.

The first full recomposed manuscript remains preserved at:
- source `58e3ae229022a64773595983ecf4060c90bff50b`
- PDF SHA-256 `16997e5754950f108a98dba8d733c0e753e1f3ac527e9e73611bdefec5eb846f`

Immediate next action:
**Hero v2 only.**
