# Initial Exemplar Analysis: Catching Hackers by Watching Watts

**Status:** INITIAL_ANALYSIS_COMPLETE; full repository three-view ingestion (exact PDF + all page PNGs + Mathpix MMD) still required before final heuristic synthesis.

## Bibliographic identity

**Title:** Catching Hackers by Watching Watts: A Measurement Study of Power-Only Attack Detection on Consumer IoT Devices  
**Authors:** Yuanyuan Zhou, Hashim Zia, Jiahui Qin, Sandra Siby, Anna Maria Mandalari  
**Venue:** IEEE Internet of Things Journal  
**Year:** 2026  
**Accepted-manuscript length inspected:** 14 pages  
**DOI:** 10.1109/JIOT.2026.3702795

## Why this paper is in the library

This is currently the strongest journal-structure analogue for the DQNGuard extension. It begins from an existing feasibility result, argues that reliability under realistic variation is still unknown, systematically characterizes heterogeneous conditions, identifies behavioral regimes, and explains failure mechanisms rather than treating variation as noise.

## Primary roles

- JOURNAL_VENUE_STYLE_MODEL
- ROBUSTNESS_STUDY_MODEL
- FAILURE_REGIME_MODEL
- MULTI_FIGURE_RESULTS_NARRATIVE_MODEL
- DISCUSSION_LIMITATIONS_MODEL
- REPRODUCIBILITY_MODEL

## Initial page/section pacing observation

Approximate accepted-manuscript flow:

- Page 1–2: abstract/introduction, explicit gap, contributions.
- Page 2: threat model + research questions.
- Pages 2–4: testbed and evaluation setting.
- Pages 4–7: system design and behavioral/traffic characterization.
- Pages 7–11: evaluation organized around research questions.
- Pages 11–12: related work.
- Pages 12–13: discussion/limitations/deployment implications.
- Page 13: conclusion, followed by references.

The exact section-page fractions should be recomputed from the locally ingested page images/MMD before using them as page-budget rules.

## What it does unusually well

### 1. Converts “more experiments” into an archival research question

The introduction does not say merely that prior work was small. It says feasibility has been demonstrated but **stability, reliability, and generalizability under realistic conditions remain unclear**.

Transfer to DQNGuard:

- conference result: fixed-surrogate open-set feasibility;
- journal question: stability across target/surrogate identity and replications;
- journal contribution: characterize transfer regimes and provide a target-blind selector/gate.

### 2. Uses research questions to control a long results section

The paper defines RQs before the system/evaluation details and later maps evaluation subsections back to those RQs.

Potential DQNGuard RQ structure:

- RQ1 — How sensitive is DQNGuard to surrogate identity across targets and replications?
- RQ2 — How do DQNGuard, DQN-IDS-style, and VarMax differ in open-set performance and known-rejection behavior across the full transfer matrix?
- RQ3 — Can target-blind surrogate evidence select safer DQNGuard operating points without observing the held-out unknown?
- RQ4 — What failure regimes remain after the B/C gate and what do they imply for deployment?

Whether the final paper should expose explicit RQ labels remains an exemplar-derived hypothesis, not a frozen manuscript decision.

### 3. Results move from aggregate performance to mechanism

The sequence is:

1. establish overall feasibility;
2. expose heterogeneity/degradation under a harder condition;
3. break down by condition/attack family;
4. justify representation choices;
5. cluster/characterize behavioral regimes;
6. correlate observed failures with underlying mechanisms.

Transfer to DQNGuard:

1. show all-direction DQNGuard / DQN-IDS / VarMax comparison;
2. expose target-surrogate heterogeneity using the averaged matrix;
3. show selector progression;
4. explain B/C complementarity and margin gate;
5. show per-target tail suppression and residual miss;
6. close with regret/rank and seed-responsiveness evidence.

### 4. Treats heterogeneity as the result

The paper does not hide device-to-device variability behind a mean. It explains why categories differ and uses those differences to motivate deeper analysis.

Transfer: surrogate-dependent performance and seed responsiveness are scientifically useful structure, not inconvenient variance.

### 5. Discussion is not a duplicate of Results

The discussion handles:

- untested activity diversity;
- attack/threat representativeness;
- per-device modeling/scalability;
- realistic class imbalance and alternate detection paradigms.

Transfer: our Discussion should separately handle PA taxonomy breadth, one-dataset/capture lineage, surrogate availability assumptions, cross-target sample size, residual Hop/PA4 miss, multiple simultaneous unknowns, and generated pseudo-unknowns.

## Do emulate

- “Feasibility established; robustness remains unclear” journal-extension framing.
- Explicit scientific questions that later organize evaluation.
- Aggregate → heterogeneous conditions → mechanism/regimes results progression.
- Takeaway-style interpretation after dense result subsections.
- Early declaration of evaluation scope and what is not represented.
- Separate Discussion that converts limitations into precise future research directions.
- Public reproducibility statement near contributions when appropriate.

## Do not emulate

- Do not copy its threat-model structure unless our operational framing actually needs one.
- Do not force four RQs merely because this exemplar uses three.
- Do not move Related Work late solely by imitation; decide after inspecting additional IoT-J exemplars.
- Do not import its per-device modeling assumptions or attack taxonomy.
- Do not reproduce its density of large per-device tables if our matrices/selector figures carry the argument more efficiently.

## Initial transferable heuristics

1. A journal extension should be framed around the **new uncertainty left by the conference paper**, not around additional page allowance.
2. When the extension is a robustness study, make variation a first-class object of analysis.
3. Long-form Results should have an escalation path: aggregate result → failure condition → regime structure → mechanism → mitigation.
4. Use the mitigation only after the failure mode is established; otherwise the selector/gate looks arbitrary.
5. Results prose should end subsections with the scientific interpretation that motivates the next subsection.
6. Discussion should enumerate evidence boundaries independently of performance claims.
7. The journal contribution can be stronger when it says **when** a method is reliable and **why**, not only that its mean metric improves.
