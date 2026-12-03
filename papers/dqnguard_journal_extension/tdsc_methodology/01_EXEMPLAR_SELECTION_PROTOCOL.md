# 01 — TDSC Exemplar Selection Protocol

## Purpose

Select a small set of TDSC papers that collectively teach us how to build this article for TDSC.

The goal is **coverage of communication and review problems**, not a bibliography contest.

Stop after the exemplar set covers the required roles. Add another paper only when a concrete composition gap remains.

---

# 1. Inclusion gates

Every primary exemplar must satisfy all of the following:

1. Published in IEEE Transactions on Dependable and Secure Computing.
2. Full research article, not an editorial/survey.
3. Accessible enough to inspect the complete article or a faithful accepted manuscript.
4. Contains at least one manuscript feature directly useful to DQNGuard.
5. Strong enough that we would be comfortable treating its organization as evidence of TDSC convention.

Recent papers are preferred for current style, but older papers are allowed where they uniquely match RF/security or extension structure.

---

# 2. Required exemplar roles

The final core set should cover all six roles.

## Role A — Conference-to-TDSC extension

Teaches:
- how prior conference work is disclosed;
- how the unresolved problem is framed;
- how new methodology/experiments are separated from inherited machinery;
- how the extension avoids reading like reheated work.

## Role B — Robustness / transfer / distribution shift

Teaches:
- how a high-end security article motivates robustness;
- how robustness conditions are organized;
- how failure regimes and variance are reported;
- how aggregate metrics are prevented from hiding tail behavior.

## Role C — RF / wireless / physical-signal security

Teaches:
- how TDSC connects signal-level phenomena to a system-security claim;
- how threat model, physical conditions, and signal processing are balanced;
- how RF figures are staged.

## Role D — Security mechanism / system design

Teaches:
- threat model;
- assumptions;
- mechanism design;
- security argument;
- prototype/implementation boundary;
- evaluation sequencing.

## Role E — Intrusion/anomaly detection

Teaches:
- how detection benefit is connected to false positives/false negatives/latency/operating cost;
- how modern ML detection work is presented in TDSC;
- how baselines and practical system criteria are organized.

## Role F — Compact / page-efficient TDSC article

Teaches:
- what TDSC considers sufficient depth when the article is near the nominal regular-paper length;
- how dense technical content is organized without turning into a figure catalog.

---

# 3. Scoring dimensions

Each candidate receives a qualitative score on:

- **TDSC fit** — how clearly it exemplifies journal expectations;
- **DQNGuard structural relevance** — similarity in reviewer questions, not just topic;
- **security/dependability framing**;
- **evaluation rigor**;
- **method exposition**;
- **figure/table pedagogy**;
- **failure/limitation treatment**;
- **conference-extension value** where applicable.

Do not select a paper merely because its abstract contains “machine learning,” “IoT,” or “RF.”

---

# 4. Exemplar-card schema

Every selected exemplar must be read fully and documented with the same card.

Required dimensions:

1. bibliographic identity;
2. why it was selected;
3. what TDSC problem it claims to solve;
4. page count;
5. section architecture;
6. page-1 framing;
7. threat/system model placement;
8. treatment of prior/conference work;
9. method exposition sequence;
10. equation/algorithm staging;
11. experimental design exposition;
12. baseline organization;
13. metric hierarchy;
14. figure inventory and rhetorical job of each figure;
15. table inventory and rhetorical job of each table;
16. Results progression;
17. negative/failure-regime treatment;
18. security/dependability argument;
19. limitations and deployment boundary;
20. reproducibility;
21. writing style;
22. conclusion landing;
23. do-emulate;
24. do-not-transfer;
25. transferable heuristic candidates.

No cross-paper synthesis occurs until every selected exemplar has a complete card.

---

# 5. Visual analysis rule

For each exemplar, figures/tables must be evaluated as **argument structure**, not decoration.

For every figure/table ask:
- what reviewer question does this answer?
- why is it a figure rather than prose/table?
- where is it introduced?
- what comparison does the caption make possible?
- what visual encoding carries the argument?
- does the figure duplicate another object?
- how much page area does the journal allow it to consume?

This is especially important because the current DQNGuard draft's weakest remaining area is visual execution.

---

# 6. Extension-analysis rule

For any conference-extension exemplar, inspect both the TDSC article and the prior conference version where available.

Record:
- inherited contribution;
- newly added contribution;
- exact way prior work is disclosed;
- what material is repeated for reader independence;
- what material is compressed to citation;
- how new evidence changes the article's scientific question;
- whether figures/tables are reused, replaced, or reorganized.

---

# 7. Stop rule

Target core set: approximately six papers.

Add a seventh only if, after six full cards, we still lack a strong model for one of:
- conference extension;
- RF/physical security;
- robustness;
- system-security mechanism;
- anomaly/intrusion detection;
- figure/table composition.

Do not collect exemplars indefinitely.
