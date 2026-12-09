# DQNGuard TDSC Step 1 Authoritative Decision Register

Status: **LOCKED — USER RATIFIED 2026-12-07**

Authority: This register supersedes conflicting terminology, numbers, figure numbering, page policy, and advisor-question status in older planning files. Historical files remain provenance, not current composition authority.

## 1. Publication identity and production boundary

- Target venue: **IEEE Transactions on Dependable and Secure Computing (TDSC)**.
- The MILCOM 2026 DQNGuard paper is the conference precursor. The article will cite and disclose it and will be submitted with the manuscript when required.
- Preferred wording: **this article**, **this extension study**, **the conference study**, and **the geometry-adaptive extension**.
- Avoid internal phrases such as “journal-specific,” “journal novelty,” or “novelty problem.”
- The article will be completed here at the level of argument, prose, captions, figure introductions, figure specifications, citations, limitations, and handoff documentation.
- No additional figure generation or final LaTeX production is assigned to this workstream unless the user explicitly reopens it.
- Final figure generation, LaTeX integration, compilation, and mechanical layout will be delegated through the final dot handoff.

## 2. Page policy

- The charge-free limit is **12 formatted pages including references**.
- A first complete draft may expand only slightly beyond 12 pages while the scientific story is being assembled.
- Preferred first-draft ceiling: **less than 12.25 pages**.
- Absolute first-draft ceiling: **less than 12.5 pages**.
- After the first advisor critique, incorporate substantive feedback and perform strategic compression to reach **12 pages, ideally exactly**.
- Compression order:
  1. remove duplicate evidence and repeated interpretation;
  2. tighten transitions and local phrasing;
  3. consolidate related-work detail;
  4. simplify captions or presentation only when meaning is preserved;
  5. do not cut definitions, information-boundary semantics, RQ setup, central figure interpretation, or necessary limitations merely to save fractions of a page.
- The objective is the compression “sweet spot”: small revisions should improve the paper; repeated aggressive compression that harms clarity is not acceptable.

## 3. Scientific spine and claim boundary

The governing narrative is:

**fixed-surrogate DQNGuard**
→ **surrogate dependence**
→ **complementary confidence-space and feature-space geometry**
→ **target-blind geometry-adaptive surrogate selection**
→ **replicated operating evidence**
→ **residual risk and deployment meaning**.

Positive central claim:

> DQNGuard’s surrogate dependence can be characterized, and complementary known-data geometry can select its surrogate configuration more reliably than fixed-surrogate operation across the evaluated RF preliminary-action setting while preserving a low Known-rejection operating point.

Write positively about what the article establishes. Claim boundaries belong where scientifically necessary; do not organize prose around lists of what the article does not claim.

## 4. Operational framing

- The setting is hierarchical autonomous operation in which edge platforms perform low-latency neural classification of RF electromagnetic-spectrum preliminary actions.
- Unsupported classification of novel RF behavior can contaminate downstream reasoning.
- Open-set rejection at the edge separates known preliminary-action evidence from unknown behavior candidates that can be escalated for novelty analysis or relabeling.
- The operational objective is to support quality and resilience of command-and-control warfighting systems (QR-CWoS).
- DQNGuard is an RF sensing and triage layer that supplies evidence to downstream cyber/EMS reasoning; it is not presented as the entire CWoS system.

## 5. Target-blind boundary

“Target-blind” means that the selected configuration uses no samples, labels, statistics, validation outcomes, or other evidence from the true current unknown target.

Permitted inputs include:
- trained-model outputs from permitted known data;
- held-out known data;
- candidate-surrogate data;
- confidence-space and feature-space geometry derived from permitted sources;
- historical outcomes from other targets when fitting the cross-target switch.

Evaluation-only outcomes from the held-out target are revealed only after its selection is fixed.

## 6. Research questions

### RQ1 — Surrogate dependence

To what extent does DQNGuard’s unknown-class detection performance depend on the selected surrogate across ordered target–surrogate directions?

### RQ2 — Fixed versus direction-wide performance

How does fixed-surrogate DQNGuard compare with alternative surrogate configurations across the complete ordered-direction evaluation?

### RQ3 — Complementary geometry

Can complementary confidence-space and feature-space geometry select an effective DQNGuard configuration without access to the true unknown target?

### RQ4 — Selection reliability and failure behavior

How reliably does geometry-adaptive selection approach the best available configuration, and where and by how much does it fail?

RQ3 is the article’s center of gravity.

## 7. Contributions

Keep four separate contributions:

1. **Surrogate-dependence characterization:** a systematic ordered-direction analysis showing that DQNGuard’s unknown-class performance depends materially on the target–surrogate relationship.
2. **Complementary geometry formulation:** confidence-space geometry provides the primary selection view and feature-space geometry supplies a complementary fallback view.
3. **Target-blind adaptive configuration:** geometry-adaptive surrogate selection configures DQNGuard without samples from the true unknown target.
4. **Reliability-oriented evaluation:** six robustness replications with Unknown F1, Known rejection, OSR macro-F1, 95% confidence intervals, regret, and localized failure analysis.

The complementary views and the mechanism that selects between them are distinct contributions.

## 8. Terminology

Use:
- confidence-space geometry;
- feature-space geometry;
- confidence geometry as the primary view;
- feature geometry as the fallback view;
- complementary geometry views or complementary experts;
- geometry-adaptive surrogate selection;
- DQNGuard with geometry-adaptive surrogate selection when the full mechanism must be distinguished;
- DQNGuard alone when no ambiguity exists.

Avoid:
- Rule A / Rule B / Rule C in reader-facing prose;
- unexplained code-variable names;
- DQN-IDS-style;
- oracle as the primary reader-facing label;
- known-budgeted;
- six-rep.

Retrospective diagnostic labels:
- **geometry selector upper bound**: retrospective better-of-two geometry selection;
- **ideal surrogate upper bound**: retrospective best of all eligible surrogates.

These are analytical upper bounds, not deployable methods.

Metrics:
- Unknown F1 (U-F1 after definition);
- Known rejection (KR after definition);
- OSR macro-F1.

Every abbreviated term is written in full at first use, followed by its abbreviation in parentheses. Example: Fast Fourier Transform (FFT).

## 9. Preliminary-action naming

All five behaviors are used. Paper-facing names are mandatory:
- Scan;
- Burst;
- Sustain;
- Hop;
- Replay.

Never print internal PA numbers in the manuscript, figure labels, captions, or tables. Internal IDs may remain only in provenance and generation code.

For matrix diagonals:
- render `--` in the matrix cell;
- describe the diagonal as **empty** in prose or captions.

## 10. Signal and representation facts

- Digital samples were generated at 20 MS/s.
- Each digital window contains 400,000 I/Q samples, corresponding to 20 ms.
- Those 400,000 samples were transmitted and recorded OTA at 12.5 MS/s, corresponding to 32 ms.
- Pooled feature length: 16,384.
- Transform views: Fast Fourier Transform (FFT), Discrete Cosine Transform (DCT), and polar representation.
- The dataset covers Wi-Fi, Bluetooth, and Zigbee observations, digital and OTA pathways, and three SNR regimes.

## 11. Replication semantics

Each ordered target–surrogate direction is evaluated under six robustness replications:
- five data partitions using partition seeds 0–4 with the backbone training seed fixed at 0;
- one additional retraining of the reference partition using backbone training seed 1.

The sixth replication changes more than parameter initialization: it changes model-training and DataLoader randomness. Do not call it merely an “initialization seed.”

The design is not a full partition × training-seed factorial.

## 12. Known-rejection policy

- DQNGuard selects its operating threshold only from known calibration samples under a 5% Known-rejection budget.
- The threshold is the 95th percentile of known-calibration unknown scores.
- The 5% budget constrains calibration; it does not guarantee exactly 5% rejection on held-out known samples.
- Always report observed held-out Known rejection with Unknown F1 and OSR macro-F1.
- VarMax Surrogate-all and the RF-adapted DQN-IDS confidence head retain their defined operating-point procedures and are not called budget-matched unless a separate matched-budget evaluation is performed.
- The first draft retains the frozen Known rejection calibration and evaluation protocol. The advisor requested a later analysis of backbone performance and its relationship to observed Known rejection; see [Second-draft additions](30_SECOND_DRAFT_ADDITIONS.md).

## 13. Baselines and comparison units

Paper-facing methods:
- fixed-surrogate DQNGuard;
- DQNGuard with geometry-adaptive surrogate selection;
- RF-adapted DQN-IDS confidence head;
- **VarMax Surrogate-all**;
- confidence-geometry selector;
- feature-geometry selector;
- random surrogate expectation where appropriate;
- geometry selector upper bound;
- ideal surrogate upper bound.

VarMax must remain **VarMax Surrogate-all** because Surrogate-all describes its threshold-selection configuration. Its predicted-class thresholds use banded percentiles rather than the raw-value procedure used in the original Baye et al. MILCOM introduction.

Comparison rules:
- Fixed-surrogate DQNGuard for one target–replication group is the mean of its four eligible fixed-surrogate outcomes.
- Geometry-adaptive DQNGuard contributes its one selected-surrogate outcome for the same target–replication group.
- This creates 30 matched geometry-adaptive versus fixed-surrogate comparisons: five targets × six replications.
- Overall fixed-surrogate evidence remains the complete L20 matrix across six replications: 20 ordered directions × six replications = 120 cases.
- VarMax Surrogate-all, RF-adapted DQN-IDS, fixed-surrogate DQNGuard, and geometry-adaptive DQNGuard are compared only after reducing them to compatible true-unknown and replication units.
- Do not compare 120 uncollapsed fixed-surrogate rows directly with 30 selected outcomes as though they were commensurate independent samples.

## 14. Statistical policy

- Use two-sided **95% confidence intervals**.
- Report means and standard deviations for the raw 120 directional cases where appropriate.
- Use matched target–replication comparison units for selector and adaptive-method comparisons.
- Use paired differences and paired 95% Student-t intervals for matched comparisons.
- Use n = 30 target–replication groups for geometry-selector and geometry-adaptive comparisons.
- Report paired mean improvement, interval, per-target behavior, worst case, regret, and failure frequency/magnitude.
- Do not use formal null-hypothesis tests or primary p-values in the initial article.
- The intervals characterize variability across the evaluated conditions; they do not imply universal generalization to every RF behavior taxonomy.

Formal paired tests may be added only if an advisor or reviewer specifically requests them.

## 15. Authoritative numerical results

The canonical robustness study contains 20 ordered directions × six replications = 120 fixed-surrogate directional cases.

All-direction fixed-surrogate results:

| Method | Unknown F1 | Known rejection | OSR macro-F1 |
|---|---:|---:|---:|
| DQNGuard | 0.6975 ± 0.3056 | 0.0557 ± 0.0090 | 0.8037 ± 0.1375 |
| RF-adapted DQN-IDS confidence head | 0.3106 ± 0.3477 | 0.1782 ± 0.3042 | 0.5579 ± 0.1449 |
| VarMax Surrogate-all | 0.7184 ± 0.2099 | 0.1459 ± 0.0289 | 0.7599 ± 0.0867 |

Geometry-adaptive result over 30 selected target–replication decisions:
- Unknown F1: 0.9104 ± 0.1093;
- 95% CI: [0.8696, 0.9512];
- Known rejection: 0.0562 ± 0.0060;
- OSR macro-F1: 0.9039 ± 0.0718;
- mean regret: 0.0314;
- worst regret: 0.2947.

Superseded values:
- 0.7055 / 0.1864 / 0.7060 from the stale “24-direction” conversational summary are retired and must never be used.
- Individual-replication examples must not be presented as six-replication direction means.

## 16. Figure and table policy

### Figure 1

- The corrected reproducible geometry-pipeline hero figure is locked.
- Figure 1 is the first figure and is numbered by order of appearance/mention.
- Preferred placement is a top-of-page float at the top of page 2.
- If the Introduction's necessary length makes top-of-page 2 placement untenable without harming the prose, the accepted fallback is the top of page 3.
- Do not force the figure into a mid-page placement or damage the Introduction merely to hit page 2.
- Its red target-unknown banner is accepted; the prior banner advisor question is closed.
- The target-blind semantic boundary remains mandatory regardless of future cosmetic edits.
- The final handoff must identify the exact source and asset location; the user will also supply Figure 1 to the dot.

### Remaining required visual concepts

- replicated target–surrogate performance heatmap with `--` on the diagonal;
- direct surrogate-dependence visualization;
- geometry-selector complementarity/regime visualization;
- selector failure magnitude and location;
- essential operating and selector comparison tables;
- no duplicated heatmaps or redundant per-target selector figures.

Number all later figures and tables by first appearance after the section skeleton is fixed.

This workstream specifies future figures but does not generate them.

## 17. Related-work positioning

Cover:
- confidence-based OSR;
- feature-space OSR;
- surrogate/background-class methods;
- RF anomaly and open-set recognition;
- DQN-IDS;
- VarMax;
- feature-clustering alternatives.

Feature clustering can characterize known representations or aid calibration, but clustering alone does not establish reliable open-set rejection or guarantee that clusters correspond to operationally meaningful unknown classes.

Omit the NUWC anecdote.

## 18. Writing rules

- Lead paragraphs with the point being established.
- Connect every experiment to an RQ.
- Separate observation from interpretation.
- Prefer positive claims.
- Use calibrated claim strength.
- Avoid strawmen and “not X; Y” constructions when a direct statement is clearer.
- Replace code and repository vocabulary with formal manuscript language.
- Do not describe CSV or JSON files as “evidence” in reader-facing prose.
- Explain why results matter rather than restating numbers.
- Treat prose, figure, and caption as one argument system.
- Avoid duplicate visuals.
- Preserve the primary contribution; defer nonblocking expansions.
- Never fabricate citations, measurements, procedures, or provenance.
- Reuse the frozen TDSC, composition, terminology, figure/table, and reviewer-clarity heuristics identified in the final handoff.

## 19. Advisor decisions and deferred work

Deferred from the initial article:
- direct K-means runtime comparison (planned after the first draft; see [Second-draft additions](30_SECOND_DRAFT_ADDITIONS.md));
- compute, latency, memory, or energy measurement campaign;
- explicit known-side error decomposition;
- generated or synthetic unknown experiments;
- new experimental branches not required by an RQ;
- redundant per-target visualizations;
- final figure generation and LaTeX assembly in this workstream.

Advisor discussion (2026-12-08): no open items in the prior review queue. Retain the current CWoS framing and existing Nathaniel D. Bastian byline. Include the MILCOM extension disclosure and funding acknowledgment in the first draft; retain the current Introduction for advisor review. The near-final manuscript goes to Bastian for review before submission. Later analyses and the Introduction wording pass are tracked in [Second-draft additions](30_SECOND_DRAFT_ADDITIONS.md).

Closed questions:
- 12-page policy is fixed;
- 95% CI policy is sufficient for the initial journal draft;
- Figure 1 banner question is closed.

## 20. Change control

- This register is authoritative after ratification.
- A section becomes locked after user review.
- Reopen locked material only for factual correction, evidence inconsistency, terminology consistency, advisor-required change, or a downstream result that materially changes the claim.
- Do not reopen settled sections for aesthetic churn alone.
- Keep proposed second-draft analyses and edits separate from accepted manuscript content until reviewed.
- Older conflicting terminology and plans are superseded, not silently reused.

## 21. Handoff obligations

The final dot handoff must include:
- the argument and contribution structure;
- conference-extension relationship;
- exact terminology and statistical policy;
- repository paths for authoritative results and Figure 1;
- remaining figure specifications;
- exemplar-derived composition and reviewer-clarity heuristics and their locations;
- data/provenance boundaries;
- advisor decisions, deferred additions, and pre-submission review requirements;
- LaTeX assembly and validation checklist;
- exact definition of completion.

