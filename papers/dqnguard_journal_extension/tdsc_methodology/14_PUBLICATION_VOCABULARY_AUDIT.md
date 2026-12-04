# 14 — Publication Vocabulary Audit of Current Manuscript Assets

Status: **VOCABULARY-FIRST AUDIT — 2026-12-03**

Scope:
- current manuscript sections;
- current generated table sources;
- current figure-generation scripts;
- publication-facing labels only.

Purpose:
identify where experiment/project vocabulary still leaks into the reader-facing article before architecture is frozen.

This audit does **not** rewrite manuscript prose and does **not** redesign figures.

---

# 1. Governing distinction

Internal identifiers are allowed to remain in code and provenance when they are translated before rendering.

Examples that are acceptable internally:
- `PA1`, `PA2`, ... as dataframe keys;
- `p0t0`, `p1t0`, ... as evidence IDs;
- `Frozen_BC_margin_gate_v1` as an evidence-table key;
- legacy selector IDs used to join frozen results.

They become publication problems only when a reviewer sees them in:
- prose;
- headings;
- figure axes;
- legends;
- annotations;
- captions;
- tables.

Therefore the publication audit targets the **rendered interface**, not the internal evidence schema.

---

# 2. Highest-priority conceptual vocabulary

The article-level scientific paradigm is:

- **confidence-space geometry**
- **feature-space geometry**
- **geometry-adaptive surrogate selection**

These concepts replace the project-era Rule B / Rule C framing.

The geometry vocabulary is not a cosmetic alias layer.
It is the conceptual surface through which the article explains its main methodological contribution over original DQNGuard.

Required narrative role:
- confidence-space geometry = novelty expressed in classifier-output/confidence structure;
- feature-space geometry = novelty expressed in learned embedding structure;
- geometry-adaptive selection = target-blind decision over which complementary geometric view to trust.

Old B/C labels should not organize:
- Methodology;
- contribution bullets;
- figure names;
- Results headings;
- Discussion;
- Conclusion.

---

# 3. Direct reader-facing leakage found

## Table: t01_all120_method_summary.tex

Current rendered label:
- `DQN-IDS-style`

Required direction:
- first prose definition: **RF-adapted DQN-IDS decision head**, tied to the cited confidence-state DQN component;
- compact table label: **RF-adapted DQN-IDS**.

Status:
**MUST REPLACE.**

---

## Table: t02_selector_summary.tex

Current rendered labels:
- `Rule A`
- `Rule B`
- `Rule C`
- `B/C gate`
- `B/C meta-oracle`
- `Full oracle`

These labels directly preserve experiment history instead of scientific meaning.

Required direction:
- Rule A → descriptive surrogate-recall baseline;
- Rule B → confidence-space / confidence-geometry selector;
- Rule C → feature-space / feature-geometry selector;
- B/C gate → geometry-adaptive selector;
- B/C meta-oracle → retrospective/ideal geometry diagnostic;
- Full oracle → retrospective/ideal all-surrogate diagnostic.

Status:
**MUST REBUILD BEFORE REUSE.**

The exact final compact labels should follow the frozen terminology dictionary rather than preserving this table's current names.

---

## Table: t03_gate_per_target.tex

Current rendered column:
- `B/C routes`

Required direction:
name what the column actually reports using the final geometry vocabulary.

Candidate:
- **Geometry choice**
- **Adaptive routes**
- **Selected geometry**

Status:
**MUST REPLACE IF TABLE SURVIVES.**

The table itself is not yet guaranteed a place in the final architecture.

---

# 4. Figure scripts with reader-facing legacy labels

## make_f04_selector_progression.py

Current rendered labels include:
- `B/C gate`
- `B/C meta-oracle`
- `Full oracle`

Status:
**READER-FACING LEAKAGE.**

If this figure survives, regenerate using the final geometry/diagnostic vocabulary.

---

## make_f06_per_target_bc_gate.py

Current rendered labels:
- `Rule B`
- `Rule C`
- `B/C gate`

Status:
**READER-FACING LEAKAGE.**

The filename itself may remain internal, but the rendered artifact must use the geometry paradigm.

---

## make_f07_selector_regret_rank.py

Current rendered labels:
- `Rule A`
- `Rule B`
- `Rule C`
- `B/C gate`
- y-axis `Decision groups (n=30)`

Status:
**READER-FACING LEAKAGE.**

The y-axis is especially reader-hostile because the experimental unit is not obvious from “decision group.”

Preferred prose concept:
**target–replication condition**, or explicit wording such as:
“target behavior × robustness replication.”

Use the final term only if a compact axis label remains necessary.

---

## make_f08_seed_responsiveness_choice_grid.py

Current rendered labels include:
- `Gate`
- `Oracle`

Status:
**TOO VAGUE / PROJECT-SHORTHAND-LIKE.**

If retained:
- identify the adaptive method explicitly;
- identify retrospective diagnostic status explicitly.

---

# 5. Internal identifiers that are acceptable if quarantined

The following scripts contain internal PA or replication IDs but already translate them to public labels:
- f01 target-surrogate heatmap;
- f02 comparator heatmaps;
- f05 geometry-adaptive regime;
- f06 residual-risk matrix;
- f08 responsiveness grid.

Examples:
- `PA_ORDER=["PA1",...]`
- mapping `PA1 -> Scan`;
- `REP_ORDER=["p0t0",...]`
- mapping to `Reference`, `Partition 1`, etc.

These identifiers are **not publication defects by themselves**.

Rule:
internal evidence keys may remain stable so long as every visible artifact passes through a centralized publication-name mapping.

---

# 6. Replication-label issue

Current figure mappings sometimes render:
- `Training seed`

Exact semantics are broader:
the alternate training seed controls model initialization, stochastic training operations, and DataLoader RNG on the reference partition.

Preferred public label:
**Training-seed replication**

This avoids implying that only initialization changed.

Status:
**MUST STANDARDIZE IN ANY RETAINED FIGURE.**

---

# 7. Current manuscript prose — major terminology status

The current prose has already removed most gross project-label leakage.

Strong current reader-facing elements include:
- Scan / Burst / Sustain / Hop / Replay;
- target unknown;
- candidate surrogate;
- known-rejection budget;
- Unknown F1;
- known rejection;
- OSR macro-F1;
- RF-adapted DQN-IDS in Experimental Design;
- explicit target quarantine / target-blind boundary.

However, the current Methodology still uses supporting names such as:
- confidence-geometry shift score;
- confidence-geometry selector;
- feature-geometry selector;
- geometry-adaptive surrogate selector.

These are scientifically interpretable, but the vocabulary freeze must ensure they are subordinate to the article's two primary concepts:
- **confidence-space geometry**
- **feature-space geometry**

The reader should first learn the two geometric views, then learn the scalar or selector that operationalizes each view.

---

# 8. “Surrogate-open” usage

The term is scientifically meaningful but should not be expected to explain itself.

Preferred hierarchy:
1. define **surrogate behavior** plainly as proxy open-set evidence;
2. explain its role in calibration/selection;
3. use “surrogate-open” only as a compact modifier where needed after definition.

Avoid making “surrogate-open calibration” a self-explanatory primitive.

---

# 9. PA acronym policy

The problem identified by the user is primarily:
- numerical PA IDs;
- mixed aliases;
- project shorthand.

The phrase **preliminary action (PA)** itself is a legitimate domain abbreviation if defined once.

Policy:
- behavior identity is always Scan/Burst/Sustain/Hop/Replay;
- PA may remain as the abbreviation for “preliminary action” when grammatically useful;
- never use PA1/PA2/etc. as public identities.

---

# 10. Contrast / strawman audit

Two simple lexical contrast matches appeared in the current prose:
- “precursor-level RF behavior rather than final ATT&CK ... labels”;
- “remain useful across unknown target behaviors rather than depend on one favorable surrogate.”

Neither is automatically prohibited.

The final prose audit should apply the semantic rule:
- keep contrast when it rejects a real plausible interpretation;
- remove it when the first clause is a manufactured strawman;
- never write “not X” when X is factually true merely to foreground Y.

This is a meaning audit, not a regex ban.

---

# 11. Terms to freeze before architecture

## Primary article concepts — FROZEN

- **confidence-space geometry**
- **feature-space geometry**
- **target-blind surrogate selection**
- **geometry-adaptive surrogate selection**
- **target unknown**
- **surrogate behavior**
- **candidate surrogate**
- **known-rejection budget**
- **Unknown F1**
- **Known rejection**
- **OSR macro-F1**
- **Scan / Burst / Sustain / Hop / Replay**

## Supporting method names — recommended

- **confidence-geometry shift score**
- **confidence-geometry selector**
- **feature-geometry separation margin**
- **feature-geometry selector**
- **confidence-geometry nomination margin**
- **geometry-adaptive surrogate selector**
- **surrogate-recall baseline**

These names should be judged by whether they reinforce the two primary geometry concepts without becoming a new jargon layer.

## Diagnostic names — remaining naming choice

Recommended:
- **ideal geometry selector**
- **ideal all-surrogate selector**

First use must say:
**retrospective, non-deployable diagnostic upper bound**.

The earlier “ideal B/C selector” wording should be reconsidered because B/C is now intentionally retired from the article's public paradigm.

---

# 12. Architecture gate

Do not freeze section order until the public vocabulary is stable enough that old labels cannot silently determine the architecture.

The next review decision should be:
1. approve/refine the supporting geometry names;
2. approve/refine the two diagnostic names;
3. then design the article architecture around the geometry paradigm.

The architecture should emerge from:
**problem → complementary geometric views → target-blind adaptive selection → robustness evidence → operating cost / residual risk**

rather than from:
**Rule A → Rule B → Rule C → B/C gate**.
