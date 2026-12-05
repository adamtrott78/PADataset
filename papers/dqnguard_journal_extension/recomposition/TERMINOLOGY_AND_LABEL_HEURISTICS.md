# Publication Terminology and Label Heuristics

## Purpose

Prevent internal experiment vocabulary from leaking into the archival manuscript.

The repository may retain concise machine-oriented identifiers. The paper must present stable, meaningful, academically appropriate names optimized for a reader who has never seen the codebase.

---

# 1. One concept, one public name

Every manuscript concept gets one canonical reader-facing name.

Do not alternate among:
- internal ID;
- code variable;
- shorthand;
- descriptive phrase;
- conference-era label.

A second label is allowed only when:
1. the first occurrence explicitly defines the relationship; and
2. the second form has clear value, usually a standard acronym.

Bad:
- PA4 / Hop / Hop/PA4
- Rule C / sur_centroid_margin_median / centroid selector
- journal evidence / expanded evidence / six-rep evidence

Good:
- Hop
- one frozen academic name for the feature-geometry selector
- “the expanded robustness study” when that exact study is intended

---

# 2. Translate at the data-to-paper boundary

Internal identifiers remain valid inside:
- CSV/JSON evidence;
- scripts;
- configs;
- filenames;
- provenance manifests.

They are translated before:
- manuscript prose;
- table cells;
- axis labels;
- legends;
- annotations;
- captions;
- presentation slides.

Plot scripts should centralize mappings rather than hard-code labels repeatedly.

---

# 3. PA naming

Reader-facing names:
- PA1 -> Scan
- PA2 -> Burst
- PA3 -> Sustain
- PA4 -> Hop
- PA8 -> Replay

Do not expose numerical PA IDs in the main article.

If a reproducibility supplement must connect a public name to an internal ID, do so once in an appendix/data dictionary, not throughout prose.

---

# 4. Replication naming

Forbidden in the article:
- p0t0
- p1t0
- p2t0
- p3t0
- p4t0
- p0t1
- six-rep
- target×rep

Required process:
1. recover exact p/t semantics from executable/config provenance;
2. name the dimensions according to what actually varies;
3. define “replication” once;
4. use descriptive replication labels in figures and any case-specific prose.

Until provenance is complete, the paper-facing names are **UNRESOLVED**.

Never guess seed semantics from the letters p/t.

---

# 5. Selector naming

Implementation names are forbidden:
- confidence_geometry_score
- sur_centroid_margin_median
- Frozen_BC_margin_gate_v1

Publication names must communicate the scientific signal.

Target framing:
- confidence-space geometry selector;
- feature-space geometry selector;
- geometry-adaptive selector/gate.

These are working semantic descriptions, not yet frozen titles.

Final names must satisfy:
- understandable without code;
- distinguish score from selector;
- distinguish selector from adaptive gate;
- no letters whose meaning exists only in project history;
- no unnecessary “Rule” terminology if the method is clearer without it.

---

# 6. Rule A policy

Rule A should not control the publication vocabulary merely because it was tested first.

If it remains only as a baseline:
- give it a descriptive baseline name;
- define its calibration-open recall in plain language;
- keep it in comparison tables/results;
- do not force the final method into an A/B/C naming scheme.

If it has a genuine methodological role, retain it only after that role is explicit.

---

# 7. Comparator naming

Avoid “DQN-IDS-style.”

The comparator should be named by:
- its source paper/authors;
- the exact component adapted;
- the fact that it is adapted to the RF evidence used here.

Working pattern:
> RF-adapted DQN-IDS decision head based on Tiwari et al. [ref]

After first definition, a compact stable name may be used.

Never imply literal reproduction of the original IIoT deployment if the implementation is adapted.

---

# 8. Prior-work naming

Avoid semantic adjectives:
- conference evidence
- journal evidence
- conference result
- journal result
- journal problem
- journal method
- journal performance

Use names that identify the actual object:
- the original DQNGuard study;
- the original fixed-Scan evaluation;
- the original target-surrogate experiment;
- the present robustness study;
- the expanded six-replication evaluation;
- the present geometry-adaptive selector.

“Conference paper” is acceptable when publication history itself matters, such as the explicit extension disclosure.

---

# 9. Known-rejection terminology

Canonical concept:
**known-rejection budget**

Preferred formulations:
- “5% known-rejection budget”
- “the threshold is calibrated using known samples to target a 5% rejection budget”
- “realized held-out known rejection”

Avoid:
- known-budgeted
- known-only budget semantics
- operating semantics, unless a precise distinction actually requires it

Calibration budget and realized test rejection are distinct quantities; keep both names precise.

---

# 10. Surrogate terminology

Define before using equations.

Required plain-language elements:
- target unknown = the behavior withheld as the true unseen class for evaluation;
- surrogate-open behavior = a different behavior withheld from the known set and used as proxy open evidence during calibration/training of the decision layer;
- candidate surrogate = one of the allowed surrogate behaviors for a fixed target;
- true-target samples are unavailable to surrogate selection.

Avoid assuming “surrogate-open calibration” is self-explanatory.

---

# 11. Upper-bound / retrospective comparisons

Avoid “oracle” when a plainer name is equally precise.

Working reader-facing descriptions:
- retrospective best of the two geometry selectors;
- retrospective best surrogate among all four candidates.

If “oracle” is retained for compactness, define it once as a retrospective, non-deployable upper bound and use a short consistent label.

Avoid “B/C meta-oracle.”

---

# 12. Metrics

Preferred display names:
- Unknown F1
- Known rejection
- OSR macro-F1

Accepted abbreviations after definition:
- U-F1
- KR
- OSR macro-F1

Do not shorten OSR macro-F1 to a form that loses “macro.”

Use the same spelling/capitalization in:
- prose;
- tables;
- axes;
- captions.

---

# 13. Figure/table/section references

Never type numeric references manually.

Centralize LaTeX reference style.

Recommended macros:
- `\figref{label}` -> `Fig.~\ref{label}`
- `\tabref{label}` -> `Table~\ref{label}`
- `\secref{label}` -> `Section~\ref{label}`

If IEEE style requires “Figure” at sentence start, handle that through a deliberate sentence-start form, not ad hoc variation.

The final audit should search for literal “Figure [0-9]”, “Fig. [0-9]”, and “Table [0-9]” in source.

---

# 14. Academic-name test

Before freezing a new term, ask:
1. Does the name describe the scientific object rather than the code?
2. Can a domain reader infer its role without project history?
3. Is it shorter than the explanation it replaces?
4. Will it still make sense in a figure axis/caption?
5. Does it avoid implying evidence we do not have?

If any answer is no, the name is not frozen.
