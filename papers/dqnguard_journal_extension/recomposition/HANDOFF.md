# DQNGuard Archival Recomposition — Fresh-Chat Handoff

## Durable authority

Workspace Control task:
`tasks/active/dqnguard-archival-recomposition-v1.json`

Parent:
`tasks/active/mth602-final-multisurrogate-dqnguard-v1.json`

Parallel infrastructure task:
`tasks/active/padataset-public-reproducibility-release-v1.json`

PADataset branch:
`mth602-final-multisurrogate-dqnguard-v1`

Baseline PADataset checkpoint:
`ff8446b43bfa8a550845a9e3be24f9d2287a1a82`

Stable pre-recomposition manuscript source:
`cc9cb19a71b4958ee14371ea1f51c61061b52d08`

Reviewed PDF:
- 10 pages
- SHA-256 `df1e41fb3ec77aa81e987625ffdaeb9ec668b45f75c3a0ac536aace715d78ca4`
- build run `46771599470` SUCCESS

Scientific experiments are **FROZEN**.

---

## Why this recomposition exists

The manuscript's high-level story is strong, but internal experiment vocabulary and a pre-heuristic figure set contaminated Sections IV–VI and parts of III/V.

The user completed a full manual review and authorized a ground-up reader-interface rebuild without discarding strong material.

Preserve:
- Sections I–II substantially;
- RQ architecture;
- RQ1 / primary heatmap connection;
- metric definitions;
- statistical-units paragraph;
- leakage/deployment section;
- VarMax surrogate-all conceptual comparison.

Rebuild:
- terminology;
- replication labels;
- selector names/framing;
- inherited DQNGuard explanation;
- experiment design exposition;
- figure/table plan;
- Results visuals/labels;
- Discussion terminology/layout;
- conclusion ending.

---

## Most important new scientific framing

The current Rule B / Rule C presentation should be reconsidered as **complementary geometry views**:

- confidence-space geometry;
- feature-space geometry;
- confidence-margin criterion switches between them.

The final method should be understandable as geometry-adaptive target-blind surrogate selection.

Crucial claim:
**true held-out unknown samples/outcomes are not used to choose the surrogate.**

The user strongly prefers a redesigned hero figure that makes:
- transformations;
- CNN evidence flow;
- surrogate role;
- target quarantine;
- two geometry views;
- adaptive gate
understandable at once.

---

## Current stage

`heuristics_and_reader_interface_rebuild`

Files created in this directory:
- `USER_REVIEW_2026-12-02.md`
- `TERMINOLOGY_AND_LABEL_HEURISTICS.md`
- `FIGURE_TABLE_HEURISTICS.md`
- `EXTENSION_RETREADING_HEURISTICS.md`
- `PROSE_STYLE_HEURISTICS.md`
- `VENUE_CONSTRAINTS_2026-12-02.md`

Do **not** edit manuscript sections yet.

---

## Immediate next work

1. verify these heuristic modules against the existing six exemplar cards and current draft;
2. recover exact semantics of `p0t0,p1t0,p2t0,p3t0,p4t0,p0t1`;
3. create `PAPER_FACING_DICTIONARY.md`;
4. reconstruct original DQNGuard vs present-study training/split/evaluation identity in `ORIGINAL_VS_CURRENT_EXPERIMENTS.md`;
5. only then redesign the hero figure and full visual set;
6. only after those artifacts are frozen begin Section III.

Do not guess the p/t semantics.

Do not attribute old/current performance differences to seeds or better training until exact provenance supports it.

---

## Advisor / venue direction

Gokhan Kul's direction:
- shoot for ~12 pages;
- DQNGuard was already a main-conference paper;
- reviewers must see substantial development, not reheated work.

Candidate venues:
- IEEE Transactions on Signal Processing
- IEEE Transactions on Dependable and Secure Computing

No need to optimize for the former IoT-J eight-page concern.

---

## User availability

The user may provide small bits of feedback but is intentionally checking out for the night.

Continue autonomously on:
- provenance recovery;
- terminology;
- heuristics;
- figure architecture;
- old/current comparison;
- public-release coordination.

Stop only for a genuine user-only choice, missing evidence, or authority gate.
