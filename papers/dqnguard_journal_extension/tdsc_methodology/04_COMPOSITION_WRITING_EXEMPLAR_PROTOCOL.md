# 04 — Composition and Writing Exemplar Protocol

## Purpose

The TDSC methodology uses two distinct exemplar streams.

### Stream 1 — technical / venue exemplars

These teach what **IEEE Transactions on Dependable and Secure Computing (TDSC)** expects in:
- scope;
- threat/system model;
- security/dependability claims;
- method exposition;
- evaluation rigor;
- conference-extension structure;
- figures/tables;
- deployment and limitation treatment.

### Stream 2 — composition / writing exemplars

These teach how excellent security papers communicate:
- problem significance;
- narrative progression;
- section transitions;
- threat/model exposition;
- experiment motivation;
- visual argument;
- result interpretation;
- limitations;
- conclusion landing;
- sentence- and paragraph-level clarity.

The two streams serve different purposes.

A conference paper may be an outstanding writing/composition exemplar without being evidence of TDSC journal structure. Conversely, a TDSC paper may be structurally useful even if its prose is not exemplary.

Never let conference formatting conventions override TDSC-specific article conventions.

---

# 1. Award signals

Awards are useful **selection signals**, not proof that a paper is well written.

High-value signals include:
- IEEE TDSC Best Paper Award / runner-up;
- IEEE Symposium on Security and Privacy Distinguished Paper Award;
- ACM CCS Distinguished / Best Paper Award;
- USENIX Security Distinguished Paper Award;
- NDSS Distinguished Paper Award;
- Test-of-Time awards where a paper is also compositionally instructive.

For every award-selected paper, independently evaluate the writing rather than assuming the award was given for prose.

---

# 2. Composition dimensions

Every composition/writing exemplar should be scored on:

1. **Opening compression** — how quickly page 1 establishes system context, problem, failure, and contribution.
2. **Problem funnel** — whether each paragraph narrows the question rather than merely adding background.
3. **Contribution visibility** — whether the reader can identify the technical novelty without decoding publication history.
4. **Threat/information boundary clarity** — how assumptions and attacker/observer capabilities are localized and explained.
5. **Section architecture** — whether section order follows the argument.
6. **Paragraph function** — whether each paragraph has a clear rhetorical job.
7. **Transitions** — whether the reader is told why the next section/result is needed.
8. **Terminology discipline** — stable names for mechanisms, metrics, datasets, and threat conditions.
9. **Equation staging** — equations appear after the reader knows why they are needed.
10. **Figure rhetoric** — every figure answers a specific reviewer question.
11. **Table rhetoric** — tables compress auditable structure rather than decorate the manuscript.
12. **Results ladder** — evidence progresses from primary claim to stress tests, failure modes, and practical meaning.
13. **Negative-result handling** — weaknesses are interpreted rather than buried.
14. **Cost coupling** — security benefit is paired with operational or accuracy cost.
15. **Discussion quality** — results are connected to deployment and general significance.
16. **Limitations boundary** — limitations bound the claim without collapsing the contribution.
17. **Conclusion landing** — conclusion ends on the contribution's significance, not a laundry list.
18. **Sentence-level economy** — technical prose is direct, specific, and avoids inflated novelty language.
19. **Visual pacing** — page-level alternation among prose, figures, tables, equations, and section breaks.
20. **Reviewer navigability** — a skeptical reviewer can quickly find the evidence supporting each major claim.

---

# 3. Visual/composition audit

For PDF-based craft exemplars, perform a page-by-page audit.

Record:
- section start page;
- figure/table/equation density;
- full-width versus column-width objects;
- how much page area each object consumes;
- caption length and function;
- whether visuals are introduced before or after placement;
- how result clusters are grouped;
- whether dense pages are followed by interpretive prose;
- whitespace and float congestion;
- where the paper deliberately slows down.

The PDF and Mathpix Markdown are complementary:
- PDF = composition / visual pacing;
- Mathpix = hierarchy / prose / equations / captions / tables.

Both are preferred.

---

# 4. Writing extraction rule

Do not copy sentences.

Extract **patterns** such as:
- paragraph sequencing;
- claim-evidence cadence;
- transition forms;
- contribution ordering;
- threat-model phrasing strategies;
- result-discussion rhythm;
- caption design;
- section-opening and section-closing behavior.

The output should be reusable heuristics, never imitation prose.

---

# 5. Cross-stream synthesis rule

After both exemplar streams are mature:

1. derive TDSC-specific technical heuristics;
2. derive composition/writing heuristics;
3. inventory reusable prior journal-extension heuristics;
4. identify conflicts;
5. synthesize one article-construction policy.

Examples of conflicts:
- a beautifully written conference paper may use a section order inappropriate for a TDSC journal extension;
- a TDSC article may use dense prose that should not be emulated;
- a prior IoT-J heuristic may reflect page pressure that no longer applies;
- a famous paper may be rhetorically elegant but scientifically too different to guide DQNGuard evidence structure.

---

# 6. Size policy

There is no fixed maximum number of exemplars.

The earlier six-paper target is a **minimum role-coverage target**, not a ceiling.

Add another exemplar when it contributes a genuinely new lesson in:
- extension structure;
- RF/physical-signal security;
- robustness;
- anomaly/intrusion detection;
- system-security mechanism design;
- compact TDSC composition;
- figures/tables;
- award-level writing/composition.

Stop only when additional papers are redundant.

Quality and distinctiveness matter more than count.
