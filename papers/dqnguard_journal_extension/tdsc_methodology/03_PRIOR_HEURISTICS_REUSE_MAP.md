# 03 — Prior Heuristics Reuse Map

## Purpose

The previous methodology produced valuable journal-general rules, but it also encoded assumptions from the earlier venue path.

Nothing is automatically inherited.

Every prior rule will eventually be assigned one of:

- **KEEP** — journal-general and compatible with TDSC evidence;
- **ADAPT** — useful principle but TDSC changes its implementation;
- **QUARANTINE** — venue-specific or based on the previous article architecture;
- **REJECT** — superseded by evidence or user review.

This file is a preliminary inventory only. Final classifications occur after the TDSC exemplars are fully analyzed.

---

# 1. High-confidence KEEP candidates

These are likely venue-general.

## Reader independence

A journal extension should be understandable without requiring the reader to retrieve the conference paper.

Likely KEEP:
- re-explain inherited machinery required to understand new work;
- cite/compress historical detail that does not affect current interpretation.

## Explicit extension boundary

Likely KEEP:
- state what original DQNGuard established;
- state the unresolved question;
- state the new methodology/evidence;
- make the extension auditable.

TDSC guidance makes this even more important.

## Claim → evidence → interpretation → boundary

Likely KEEP.

This is a reader-effort rule, not an IoT-J convention.

## Operating cost beside benefit

Likely KEEP:
- Unknown F1 with known rejection;
- OSR macro-F1 where useful.

This is central to security-system evaluation.

## Failure-regime analysis

Likely KEEP and probably strengthen for TDSC.

## Target-information / leakage boundary

Likely KEEP and strengthen.

## Publication-facing terminology

Likely KEEP:
- no code variable names;
- no PA IDs;
- no run IDs;
- no implementation artifact names in scientific prose.

## Anti-template prose rules

Likely KEEP:
- avoid habitual “not X, but Y” constructions;
- avoid “journal evidence/journal method” adjectives;
- prefer direct scientific verbs;
- use stable labels.

---

# 2. Likely ADAPT candidates

## Four-RQ architecture

Useful in the current manuscript, but not frozen.

TDSC exemplars may support:
- explicit research questions;
- hypotheses;
- security claims;
- threat-model-driven organization;
- method/evaluation sections without RQ headings.

Decision deferred.

## Discussion structure

Discussion is valuable, but TDSC may integrate security analysis, deployment implications, or limitations differently.

Adapt after exemplars.

## Hero figure

The principle of an early orientation figure may survive.
Its content, visual grammar, and placement are not frozen.

## 11–13 page working budget

Retain only as a loose drafting range until TDSC-specific page behavior is verified from exemplars and current author guidance.

## Existing figure hierarchy

All specific F1/F2/F5/F6 assignments are quarantined pending TDSC figure heuristics.

---

# 3. QUARANTINE from prior methodology

Do not inherit these merely because they exist in the current draft:

- the exact current section architecture;
- the exact current visual count;
- the old study-evolution Table I;
- the exact four RQ wordings;
- the existing hero composition;
- existing double-column/single-column figure decisions;
- specific figure numbering;
- the previous “main text versus page-pressure” decisions;
- any compression choice motivated by the former IoT-J eight-page concern.

These become candidate artifacts to reevaluate later.

---

# 4. User-reviewed lessons that remain active

Regardless of venue:

- avoid internal/code labels;
- use Scan/Burst/Sustain/Hop/Replay consistently;
- explain six replications in reader-facing seed/partition language;
- no “conference/journal” as lazy scientific adjectives;
- no repetitive “this is not X, it is Y” prose;
- figures must be designed from the paper argument, not accepted because a plot already exists;
- tables need conventional readable cells;
- arrows/layout in diagrams need a routing system, not one-off patches;
- preserve exact older manuscript versions during revisions.

These are project-level quality constraints.

---

# 5. Synthesis rule

After all TDSC exemplar cards are complete:

1. derive TDSC-only heuristics without consulting the prior synthesis;
2. compare TDSC-only rules against prior reusable rules;
3. mark agreement/conflict;
4. resolve conflicts explicitly;
5. produce one new `TDSC_COMPOSITION_HEURISTICS.md`;
6. only then freeze article architecture.

Do not allow the current manuscript to bias the TDSC-only heuristic derivation.
