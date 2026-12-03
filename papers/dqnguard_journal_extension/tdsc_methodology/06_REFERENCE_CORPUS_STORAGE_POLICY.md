# 06 — Reference Corpus Storage Policy

## Purpose

Exemplar analysis depends on three distinct source representations:

1. **exact published PDF** — authoritative visual composition and pagination;
2. **Mathpix Markdown** — searchable structural/text/equation/table representation;
3. **one PNG per PDF page** — page-level visual audit, figure/table placement, whitespace, pacing, and screenshot comparison.

All three are required for a fully audited exemplar.

---

## Important repository boundary

The PADataset GitHub repository is public.

Do **not** commit publisher PDFs, full-text Mathpix transcriptions, or full-page PNG reproductions to the public repository unless the source license explicitly permits redistribution.

Instead use a two-layer model.

### Public repository stores

- exemplar card;
- source/provenance manifest;
- DOI / canonical citation;
- acquisition date;
- page count;
- source hashes;
- per-page image hashes;
- analysis notes;
- derived heuristics;
- licensing note;
- path/key identifying the corresponding private/local corpus entry.

### Private/local reference corpus stores

For each exemplar:

```
<slug>/
  source.pdf
  source.md
  pages/
    page-001.png
    page-002.png
    ...
  manifest.json
```

The private/local corpus is the authoritative visual-analysis source.

---

## Required exemplar completeness states

### TEXT_ONLY

Only text/metadata is available.

Not sufficient for a complete exemplar card.

### PDF_AVAILABLE

PDF exists but Mathpix and/or page renders are missing.

Technical analysis may proceed, but visual audit is incomplete.

### PDF_PLUS_MATHPIX

PDF + Mathpix exist.

Structural analysis is strong, but page PNG generation is still required.

### FULL_CORPUS_READY

Required for final exemplar completion:

- exact PDF;
- exact Mathpix Markdown;
- page PNG for every PDF page;
- source hash recorded;
- Mathpix hash recorded;
- page-count match verified;
- all page PNGs render successfully;
- analysis card references the correct corpus identity.

---

## Page-render rule

Render every PDF page at a consistent resolution suitable for visual comparison.

Working default:
- 200 DPI;
- PNG;
- zero-based ambiguity avoided by filenames `page-001.png`, `page-002.png`, etc.;
- page count must exactly match PDF page count.

Do not rely on screenshots taken ad hoc during analysis. The persistent page-render set is part of the exemplar evidence.

---

## Why page PNGs matter

Page PNGs are not redundant with PDFs.

They support:
- rapid page-by-page visual scanning;
- consistent side-by-side comparison;
- figure/table placement audit;
- whitespace and float-density analysis;
- section-opening visual analysis;
- visual pacing;
- page-level annotation;
- reproducible screenshots in heuristic review.

A PDF without page renders is therefore incomplete for composition analysis.

---

## Prior-iteration audit

### MILCOM 2026 iteration

The repository preserved:
- several reference PDFs;
- Mathpix Markdown for a subset;
- exemplar cards and heuristics.

It did **not** preserve per-page PNG renders.

### First journal / IoT-J-oriented iteration

The repository preserved:
- exemplar cards;
- heuristic documents;
- source manifests/notes.

It did **not** preserve the full PDF/Mathpix/page-PNG corpus in the repository.

### TDSC reset before this policy

The TDSC methodology preserved:
- target profile;
- selection protocols;
- candidate list;
- exemplar cards.

It did **not** yet preserve a complete page-render corpus.

This policy corrects that gap prospectively.

---

## Analysis rule

An exemplar must not be marked compositionally complete until its page-render corpus has been inspected.

Technical/textual analysis may be marked complete earlier, but visual/composition status must remain pending.

---

## Copyright/licensing rule

Before placing any source artifact in public Git:
- verify redistribution permission;
- record the license;
- otherwise keep the source artifact private/local.

Derived analysis and original heuristic notes remain suitable for the public repository.

---

## Current project rule

For all new TDSC and composition/writing exemplars:

**PDF + Mathpix + per-page PNGs are equally required.**

Do not let source convenience determine exemplar completeness.
