# 00 — TDSC Target Profile

Verified: 2026-12-03

## 1. Journal identity

Target:

**IEEE Transactions on Dependable and Secure Computing (TDSC)**

Primary venue page:

https://www.computer.org/csdl/journal/tq/

Official scope / topics:

https://www.computer.org/digital-library/journals/tq/tdsc-topics

Official general call:

https://www.computer.org/digital-library/journals/tq/cfp-dependable-secure-computing

IEEE Computer Society author guidance:

https://www.computer.org/publications/author-resources

---

# 2. Scope implications for DQNGuard

TDSC frames itself around foundations, methodologies, and mechanisms that support dependable and secure systems through **design, modeling, and evaluation**.

Official topics explicitly include:
- intrusion detection and tolerance;
- threat-assessment and intrusion-detection models;
- monitoring and measurement;
- benchmarking;
- test-bed design;
- workload characterization;
- statistical methods;
- embedded/pervasive systems;
- multimedia and signal-processing applications;
- cyber-physical systems;
- data mining.

This is a stronger fit for DQNGuard when the article is framed as a **security mechanism and robustness/evaluation contribution**, not merely as a signal-classification improvement.

## TDSC framing consequence

The article should make a system-security claim of the form:

> open-world RF preliminary-action detection is only dependable if its unknown-rejection behavior remains robust to surrogate choice and if surrogate selection can be performed without observing the true unknown.

The paper must therefore foreground:
- the security/dependability problem created by surrogate dependence;
- the information boundary that keeps the target unknown unavailable;
- the mechanism used to mitigate the dependency;
- the evaluation design that demonstrates robustness and residual risk;
- operating cost to known evidence;
- failure modes and deployment assumptions.

---

# 3. Conference-extension standard

Current TDSC special-issue guidance states that an extension of a published conference paper should contain approximately **30% new material**, with examples including substantial new methodology, analysis, or experiments.

The same guidance explicitly says expanded motivation, related work, or incremental experiments are insufficient by themselves.

General IEEE Computer Society policy also requires:
- citation/disclosure of the prior conference paper;
- a clear explanation of substantively novel/different contributions;
- disclosure of derivative work during submission.

For DQNGuard, the archival article must be defensible without counting pages.

The extension must visibly contain new technical objects:
- replicated target-surrogate robustness methodology;
- target-quarantined training/evaluation protocol;
- target-blind confidence-geometry selector;
- target-blind feature-geometry selector;
- geometry-adaptive selection mechanism;
- outer leave-one-target-out fitting;
- operating-cost analysis;
- tail-risk / regret analysis;
- public reproducibility package.

This requirement is stronger than “MILCOM plus more experiments.”

---

# 4. Quality bar

Current TDSC selection language emphasizes:
- relevance/significance;
- novelty;
- technical depth;
- potential impact;
- soundness;
- clarity/readability;
- adequate related work.

For this project, “best of the best” should be operationalized as reviewer-proof evidence, not rhetorical inflation.

A TDSC-ready version should make it easy for a skeptical reviewer to answer:

1. What security/dependability failure exists?
2. Why does the original DQNGuard result not resolve it?
3. What new mechanism is proposed?
4. What information is and is not available to that mechanism?
5. Why is the mechanism technically plausible?
6. How comprehensively is it evaluated?
7. Does the gain come at unacceptable known-sample cost?
8. What are the worst remaining failures?
9. What deployment assumptions remain?
10. Why is this contribution significant beyond this one dataset?

---

# 5. Length policy

Official IEEE Computer Society guidance currently defines a **12-formatted-page regular-paper baseline** for Transactions before mandatory overlength charges in final layout.

Current TDSC-specific mirrors and recent submission records also indicate a 12-page regular-paper baseline, with longer submissions potentially allowed subject to overlength policy.

Because the directly linked TDSC Author Information page is not currently machine-readable through the available web surface, do **not** freeze a hard submission maximum from secondary sources alone.

Working policy:
- do not compress early;
- compose the technically complete TDSC paper first;
- expect the natural manuscript to live around 11–13 pages before venue-specific optimization;
- verify the live TDSC Author Information page again immediately before final submission;
- use supplement for supporting but nonessential material.

The previous IoT-J eight-page concern is retired.

---

# 6. Reproducibility

TDSC currently advertises Code Ocean support and IEEE Computer Society encourages supplemental material.

For DQNGuard this strengthens the case for:
- a clean public repository;
- a dataset release/data card;
- exact figure/table regeneration;
- supplemental diagnostics where useful;
- a concise main-paper Data and Code Availability statement.

Reproducibility should strengthen the technical claim, not replace explanation in the paper.

---

# 7. Initial TDSC design principles

These are provisional until exemplar synthesis.

### P1 — Security/dependability mechanism first

Describe DQNGuard surrogate dependence as a dependable-security problem with operational consequences.

### P2 — Threat / information boundary must be explicit

The reader should know exactly what the selector is allowed to see.

### P3 — Robustness must be demonstrated, not asserted

Variation across target/surrogate pairs, partitions, and model initialization is part of the central evidence.

### P4 — Benefit and operating cost remain coupled

Unknown detection cannot be interpreted without known rejection.

### P5 — Failure analysis is first-class

Tail failures and residual regret strengthen credibility and identify the actual remaining research problem.

### P6 — Conference-extension novelty must be visible in method objects

The new mechanism and evaluation protocol must be identifiable without counting added paragraphs or rows.

### P7 — System significance must survive abstraction away from PADataset

The paper must explain why target-blind surrogate choice matters for open-world RF/cyber sensing generally, while keeping evidence claims bounded to the evaluated corpus.

---

# 8. Explicit non-goals at this stage

Do not yet:
- choose the final title;
- freeze the Introduction;
- freeze the article architecture;
- rewrite sections;
- redesign figures;
- compress for page count;
- reopen experiments.

Those decisions follow exemplar analysis and heuristic synthesis.
