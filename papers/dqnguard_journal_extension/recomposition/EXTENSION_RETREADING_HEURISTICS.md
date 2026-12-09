# Conference-to-Archival Extension Heuristics

## Purpose

Make the present paper independently readable and unmistakably more substantial than the original DQNGuard MILCOM paper without wasting pages re-deriving inherited machinery.

These rules synthesize:
- HADES-IoT extended-version exemplar;
- Watching Watts robustness-study exemplar;
- the other verified IoT-J exemplars;
- the user's manual review;
- current IEEE Signal Processing Society / Computer Society guidance.

---

# 1. The extension must answer a new archival question

Do not frame the paper as:
- “DQNGuard with more experiments”;
- “the journal version”;
- “an expanded conference paper.”

Frame the scientific progression:

1. the original DQNGuard study established fixed-surrogate feasibility;
2. that result left surrogate dependence unresolved;
3. the present study measures the dependence across every target-surrogate direction and repeated training/data conditions;
4. it identifies complementary confidence-space and feature-space signals for target-blind surrogate choice;
5. it evaluates an adaptive selector without using the true unknown;
6. it characterizes tail failures, known-rejection cost, and residual limitations.

This sequence is the paper's reason to exist.

---

# 2. Explicit prior-work boundary

On first mention:
- cite the original DQNGuard paper;
- state what it established;
- state the unresolved question;
- state the new contributions.

Recommended reader-facing reference:
- “the original DQNGuard study [X]”
- “the original fixed-Scan evaluation” when that specific experiment is intended.

Avoid repeatedly saying:
- conference study;
- conference evidence;
- journal extension;
- journal result.

Publication history matters at the disclosure boundary; afterward, name the actual experiment or method.

---

# 3. IEEE extension requirements

Current SPS guidance permits conference work as the basis of a more fully developed journal paper when:
- prior work is cited;
- the papers are not identical;
- the new paper offers clearly identifiable benefit such as additional analysis, algorithmic enhancement, completeness of exposition, extensive experimental validation, or new results analysis.

Current IEEE Computer Society guidance similarly requires:
- citation/disclosure of previous work;
- a clear explanation of substantively novel or different contributions;
- supporting copies/difference descriptions during submission.

Therefore, our Introduction and eventual cover letter should make the delta explicit.

Do not rely on page count or a percentage-of-new-text argument as the scientific justification.

---

# 4. What must be re-explained

Reader independence overrides the desire to minimize overlap.

Re-explain compactly when required to understand the new contribution:

## Data representation
- OTA RF window;
- I/Q;
- FFT;
- DCT;
- polar magnitude/phase;
- adaptive average pooling to current 16,384 sequence length.

## Backbone
- multi-branch CNN concept;
- where confidence/logit/feature evidence originates;
- enough layer detail for reproducibility and interpretation.

## Original DQNGuard decision concept
- closed-set PA classifier;
- open-set decision layer;
- known-rejection budget;
- role of surrogate-open behavior;
- known versus unknown routing.

## Information boundary
- true target quarantine;
- calibration/evaluation separation.

Do not require the reader to open the MILCOM paper to understand the new selector.

---

# 5. What may be cited/compressed

Compress inherited material that is not needed to understand the present mechanism:
- historical hyperparameter search narrative;
- conference-era exploratory dead ends;
- full derivation of inherited decision logic;
- implementation bookkeeping;
- old figure sequence when a new hero figure explains the inherited flow better.

A citation is sufficient when the missing detail does not change interpretation of the current study.

---

# 6. Extension contribution test

Each claimed extension must map to a concrete article object.

Example:

| Added archival value | Required evidence/location |
|---|---|
| complete surrogate robustness characterization | RQ1 matrix + repeated conditions |
| broader method comparison | RQ2 + operating-cost metrics |
| target-blind surrogate selection | Methodology + RQ3 |
| complementary geometry mechanism | Methodology + gate visual |
| leakage-safe threshold fitting | Methodology/Experimental Design |
| tail suppression / residual risk | RQ4 |
| expanded self-contained exposition | hero figure + architecture/data explanation |
| reproducibility/public artifacts | Data/Code Availability + public release |

If an extension item has no concrete section/evidence, remove it from the contribution list.

---

# 7. Anti-reheated test

A skeptical reviewer should be able to answer “what is new?” without counting experiments.

The answer should include at least:
- a new robustness question;
- substantially broader replicated evidence;
- a new target-blind selection mechanism;
- a leakage-safe evaluation method;
- new failure-regime analysis;
- explicit operating-cost interpretation;
- stronger reproducibility/data release;
- enough exposition to make the archival article definitive.

If the answer reduces to “same method, more rows,” recomposition has failed.

---

# 8. Old-versus-current result comparison

Historical/current performance comparisons are valuable only when experiment identities are reconciled.

Before prose states why a metric changed, freeze:
- data split;
- model initialization seed;
- training regime;
- input length;
- model/checkpoint family;
- target/surrogate construction;
- threshold semantics.

Then distinguish:
- direct comparable result;
- contextual prior result;
- non-comparable evidence partition.

Avoid vague “conference versus journal” language.

---

# 9. Page budget

The user/advisor direction is to aim around 12 pages and prioritize completeness over early compression.

For TSP:
- initial regular manuscript maximum currently 13 double-column pages;
- revisions may reach 16;
- mandatory overlength publication charges begin beyond 10 final pages.

For Computer Society transactions:
- current general regular published-length baseline is 12 formatted pages, while submission limits can be journal-specific.

Therefore:
- compose the complete paper first;
- target roughly 11–13 pages during rebuilding;
- compress only after venue fit is chosen;
- do not cut self-contained method exposition or new evidence merely to satisfy the former IoT-J eight-page concern.

---

# 10. Definitive archival version test

The archival manuscript should be the version a future reader prefers to cite for:
- the DQNGuard system explanation;
- the surrogate-transfer failure phenomenon;
- the geometry-adaptive selector;
- the repeated robustness results;
- the known-rejection tradeoff;
- the public reproducibility package.

It should not feel like a supplement that only makes sense beside MILCOM.
