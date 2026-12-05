# DQNGuard Manuscript Version History

This file records human-meaningful manuscript checkpoints so visual/composition revisions remain reversible and comparable.

## V1 — Pre-recomposition reviewed draft

Human label:
**Pre-recomposition reviewed manuscript**

Purpose:
- baseline draft that received the user's long manual content review;
- strong Sections I/II, but internal experiment vocabulary and the original figure plan remained visible.

PADataset scientific checkpoint:
`ff8446b43bfa8a550845a9e3be24f9d2287a1a82`

Stable manuscript source identity:
`cc9cb19a71b4958ee14371ea1f51c61061b52d08`

Build run:
`46771599470` — SUCCESS

PDF:
- 10 IEEE-style pages
- SHA-256 `df1e41fb3ec77aa81e987625ffdaeb9ec668b45f75c3a0ac536aace715d78ca4`

Status:
**PRESERVE / REFERENCE ONLY**

Do not rewrite history or delete the source/evidence needed to reconstruct this version.

---

## V2 — First full heuristics-driven recomposition

Human label:
**Recomposed manuscript v1**

Purpose:
- new publication-facing terminology;
- exact replication semantics;
- old/current experiment reconciliation;
- rewritten Sections III--VII;
- harmonized front matter;
- redesigned result visual system;
- new archival hero figure;
- whitespace/float repair.

Exact manuscript source:
`58e3ae229022a64773595983ecf4060c90bff50b`

Handoff-only successor:
`95921ef2a3a0bebabdc01fd59faff52f55e864be`

Build run:
`47006628252` — SUCCESS

PDF:
- 11 pages
- SHA-256 `16997e5754950f108a98dba8d733c0e753e1f3ac527e9e73611bdefec5eb846f`

User assessment:
- vocabulary improved;
- composition improved;
- large whitespace problem resolved;
- visual system still needs artifact-by-artifact refinement.

Status:
**PRESERVE / CURRENT VISUAL-REVIEW BASELINE**

---

## V3 — Visual-refinement series

Human label:
**Recomposed manuscript v2 — visual refinement**

Starting parent:
`95921ef2a3a0bebabdc01fd59faff52f55e864be`

Status:
**IN PROGRESS**

Rules:
- each major visual artifact receives its own commit;
- review artifact at final manuscript scale before moving to the next major artifact;
- preserve V1 and V2 exactly by commit identity;
- do not rewrite scientific results;
- after all artifact revisions, create a new exact manuscript/PDF checkpoint with build run, page count, and SHA-256.

Current planned order:
1. hero figure;
2. study-evolution table/concept;
3. comparator heatmap;
4. selector table;
5. regime plot;
6. residual-risk matrix;
7. complete render audit.
