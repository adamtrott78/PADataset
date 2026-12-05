# Figure and Table Composition Heuristics

## Purpose

Rebuild the visual system from the manuscript argument rather than preserving figures generated before the final paper architecture existed.

---

# 1. A visual needs one unique job

Every main-text figure/table must answer a named reader question.

Admission test:
1. What exact question does this visual answer?
2. Why is prose insufficient?
3. What claim becomes easier to believe or understand?
4. Is another retained figure/table already doing that job?

If two visuals answer the same question, combine them or remove one unless one is explicitly mechanism and the other exact-value reference.

“Already generated” is never a reason to retain a visual.

---

# 2. Design after narrative purpose

Order:
1. RQ / claim;
2. evidence needed;
3. visual form;
4. labels/annotations;
5. renderer.

Never:
1. render many plots;
2. find places to insert them.

Current F1–F8/T1–T4 are evidence assets, not frozen manuscript requirements.

---

# 3. Visual hierarchy for this paper

The archival story should visually progress:

**system orientation -> surrogate-transfer phenomenon -> cross-method robustness -> selection mechanism -> adaptive gate -> residual/tail behavior**

The exact number of visuals is secondary.

A 12-page paper does not need more figures simply because space exists.

---

# 4. Hero figure

A redesigned hero/orientation figure is strongly favored.

Its job is to make the full article understandable to a reader who has not read DQNGuard.

Candidate flow:
1. OTA RF window;
2. I/Q;
3. FFT / DCT / polar transformations;
4. adaptive average pooling to the current 16,384-length feature sequence;
5. multi-branch CNN;
6. confidence/logit/feature evidence;
7. candidate surrogate-open calibrations;
8. confidence-space geometry selector;
9. feature-space geometry selector;
10. confidence-margin adaptive gate;
11. known-rejection-budget threshold;
12. known PA retained vs unknown routed;
13. true target visually quarantined from surrogate selection.

Requirements:
- distinguish inherited DQNGuard blocks from new selector blocks without calling them “conference” and “journal” blocks;
- make no-target leakage visually obvious;
- avoid microscopic architecture detail;
- every arrow must represent actual information flow.

---

# 5. RQ1 primary heatmap

The target-surrogate heatmap remains high priority.

Requirements:
- rows/columns use Scan/Burst/Sustain/Hop/Replay only;
- diagonal shown as blank / N/A, not “invalid”;
- caption defines aggregation over six replications;
- size only as large as readability requires;
- introduce the question before the figure;
- prose after the figure states the dominant pattern and important exceptions.

An old-vs-current heatmap pair is admitted only if the exact old/current experiment reconciliation shows that the comparison explains why the archival extension is necessary.

---

# 6. Redundancy rules for current assets

## Current Fig. 2
Three-method heatmaps currently repeat the DQNGuard matrix from Fig. 1.
Re-evaluate:
- remove DQNGuard panel and compare only alternate methods if that retains the useful cross-method point;
- or redesign Fig. 1/2 into one coherent matrix family;
- or retain both only if the duplicated panel materially helps direct comparison.

## Current Fig. 3 vs Table I
Both summarize aggregate method performance.
Default action: keep one.

A figure may survive if it communicates the U-F1/KR/OSR tradeoff immediately; a table may survive if exact values and uncertainty are more valuable.
Do not keep both by default.

## Current Fig. 4 vs Table II
Apply the same test to selector progression.

## Current Fig. 6
If retained at large size, it must be explicitly introduced, referenced, and interpreted.
A large unreferenced figure is a composition failure.

---

# 7. Gate mechanism visual

Current gate plot requires too much inference.

The rebuilt plot must make four facts immediate:

1. x-axis = strength/separation of the confidence-space selector's top nomination relative to its runner-up;
2. low/high side of the fitted threshold maps explicitly to which geometry selector is used;
3. y-axis tells the reader which selector actually performed better after evaluation;
4. visual regions indicate correct versus incorrect switching.

If retained as signed `U-F1(feature) - U-F1(confidence)`:
- positive label must explicitly say “feature-space selector better”;
- negative label must explicitly say “confidence-space selector better”;
- shade/annotate the two correct-decision quadrants;
- annotate important failure/success cases with reader-facing names.

A transformed outcome axis is allowed only if it improves readability without hiding sign or magnitude.

Cross-fitted thresholds must not be visually confused with a single deployment/refit threshold.

---

# 8. Tail / per-target visual

A per-target selector/gate visual is valuable if it explains:
- which behaviors are easy/hard;
- where geometry sources cover each other;
- where the adaptive selector still fails.

Use actual behavior names.

Do not annotate with PA numbers or p/t IDs.

If a case is called out in prose, give it a human-readable replication label derived from verified seed semantics.

---

# 9. Regret/rank visual

The regret/rank visual can be powerful because it answers a different question from mean performance:
**how costly are selection mistakes?**

Requirements:
- replace “decision group” with reader-facing unit wording;
- make zero regret visually obvious;
- never imply negative F1;
- if using rank, state that rank 1 is retrospective best candidate;
- if the final selector has median zero regret, make that visually legible;
- place the visual before Discussion begins.

---

# 10. Table labels

Prefer:
- Unknown F1
- Known rejection
- OSR macro-F1

If width forces abbreviations:
- U-F1
- KR
- OSR macro-F1

Do not use:
- Unk. F1
- Known rej.
- OSR F1

unless a final typesetting constraint leaves no better option.

---

# 11. Captions

A reader should understand the figure without searching multiple sections.

A strong caption states:
- population / evidence set;
- metric;
- aggregation unit;
- operating condition;
- what rows/columns/panels mean;
- what blank/diagonal cells mean;
- whether any retrospective quantity is non-deployable;
- what encoding/threshold line means.

Do not put implementation variable names in captions.

---

# 12. Annotation policy

Label points when prose discusses individual cases.

Labels should use:
- target behavior;
- replication descriptor only when necessary.

Avoid over-labeling all points.

For dense scatter plots, label:
- worst residual miss;
- representative successful switch;
- catastrophic failure that the gate suppresses;
- any case essential to the argument.

---

# 13. Layout is part of scientific communication

Float placement must preserve argument order.

Reject layouts where:
- a figure appears in the next section before its explanation;
- Discussion starts before Results visuals finish;
- a double-column float creates a large empty column;
- a figure is split from the paragraph that defines its axes;
- a full-width figure consumes most of a page without carrying a high-priority claim.

The existing page-7 right-column void is a known failure mode and must not recur.

Page-by-page rendering remains mandatory.

---

# 14. Figure/table selection checkpoint

Before any renderer is modified, create a table:

| Visual candidate | RQ | Unique question | Evidence source | Main/supplement | Keep/combine/drop | Reason |
|---|---|---|---|---|---|---|

Do not regenerate publication figures until this selection table is frozen.
