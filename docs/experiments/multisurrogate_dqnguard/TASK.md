# Multi-Surrogate DQNGuard Research Task

## Task identity

- Task ID: `mth602-final-multisurrogate-dqnguard-v1`
- Research repository: `adamtrott78/PADataset`
- Working branch: `mth602-final-multisurrogate-dqnguard-v1`
- Branch base: `a8f952c7cf964730a01b2dc5c6cd75850912f94f`
- Course role: MTH 602 final-project research implementation
- Status: ACTIVE — frozen B/C gate; final-project closeout
- Scientific owner: PADataset
- Class-facing owner: `adamtrott78/MTH602-AdamTrott/project/`

## Research question

Can DQNGuard be redesigned to learn from **multiple surrogate unknown behaviors**
rather than depending on one favorable surrogate, while retaining one coherent
unknown score and the paper's explicit **5% known-rejection calibration budget
(95% known retention)**?

The target unknown must remain genuinely unseen during the main calibration
procedure. Target-open calibration is a separate diagnostic/control regime, not
the primary method.

## Why this task exists

The MILCOM 2026 result chain established three facts:

1. DQNGuard provides a strong thresholded operating point under fixed
   Scan-surrogate calibration:
   - mean Unknown F1: 0.865
   - mean OSR macro F1: 0.881
   - realized mean known rejection: 0.050
   - mean Unknown AUROC: 0.891
2. Surrogate transfer is strongly target-dependent. The best surrogate changes
   across the 20 ordered Target-Surrogate cells, and some mismatched pairings
   nearly fail.
3. The tested target-blind single-surrogate selectors were not reliable:
   surrogate calibration performance was essentially uncorrelated with later
   target performance; confidence-geometry diagnostics ranked transfer poorly;
   simple feature geometry was only weakly useful.

VarMax surrogate-all provides a useful design clue because multiple known classes
can act as pseudo-unknowns in one **fixed** decision architecture. Candidate
calibration settings compete in one common score space.

DQNGuard cannot copy that procedure mechanically. In current DQNGuard, surrogate
states participate in fitting the DQN itself. Different surrogates therefore
produce different nonlinear score functions and different threshold spaces.
The current external-surrogate design also excludes the surrogate from backbone
training, so withholding several external surrogates at once would collapse the
five-class known taxonomy.

The final-project problem is therefore architectural, not merely a larger
threshold sweep.

## Evidence anchors

Read before design or implementation:

- `README.md`
- `experiments/CONTEXT.md`
- `experiments/context/BACKBONE.md`
- `experiments/context/DQNGUARD.md`
- `experiments/context/VARMAX.md`
- `experiments/context/RESULTS.md`
- `papers/milcom2026/PAPER_GROUND_TRUTH.md`
- `papers/milcom2026/PAPER_EVIDENCE_MAP.md`
- `papers/milcom2026/sections/5-results.tex`
- `papers/milcom2026/sections/6-discussion.tex`
- `papers/milcom2026/sections/7-conclusion.tex`

MILCOM presentation evidence further names the three architecture hypotheses
below. Those are future-work hypotheses, not prior evaluated results.

## Fixed scientific constraints

1. **Known-budget semantics**
   - Preserve DQNGuard's known-only thresholding logic.
   - The calibration operating budget is 5% known rejection / 95% known
     retention.
   - Do not claim this guarantees exactly 5% rejection on held-out known test
     data; report realized held-out rejection separately.

2. **No target leakage**
   - Main multi-surrogate methods may not use labeled target-open validation.
   - Target-open calibration can be run only as a clearly labeled diagnostic
     upper-bound/control.

3. **Known/open separation**
   - Backbone training, surrogate evidence, threshold calibration, and target
     testing remain distinct evidence partitions.
   - Do not silently reuse test target evidence for architecture selection,
     normalization, aggregation, or threshold choice.

4. **Taxonomy integrity**
   - Do not solve multi-surrogate calibration by simply withholding several
     external classes if that destroys the intended known taxonomy.
   - Any internal pseudo-open construction must be labeled as such and must not
     be described as equivalent to an externally withheld unknown.

5. **Provenance**
   - Preserve source commit/diff, cache identity, pooled length, split identity,
     seed, checkpoint, target, surrogate evidence construction, DQN fit
     configuration, normalization/aggregation parameters, threshold rule, and
     output summaries.
   - The surviving authoritative MILCOM experiment lineage uses pooled length
     16,384. Preserve the accepted-paper 8,192 wording as a provenance conflict;
     do not rewrite the experiment identity.

6. **Scale-up**
   - New architectures follow smoke -> small real run -> full matrix.
   - A process exit or attractive plot is not scientific completion.

## Baselines

### B0 — fixed-surrogate DQNGuard

Paper-facing reference:
- fixed Scan surrogate
- targets Burst, Sustain, Hop, Replay
- 5% known-rejection calibration budget
- Unknown F1 0.865 average
- OSR macro F1 0.881 average
- known rejection 0.050 average
- Unknown AUROC 0.891 average

This is the primary thresholded-operating-point baseline.

### B1 — full Target-Surrogate DQNGuard matrix

Twenty ordered target/surrogate cells across Scan, Burst, Sustain, Hop, Replay.
Use this as the transfer-variance diagnostic and for worst-case/best-case
reference. Do not select a method using target-test F1.

### B2 — VarMax surrogate-all

Historical comparison:
- Unknown F1 0.745 average
- OSR macro F1 0.778 average
- known rejection 0.128 average
- Unknown AUROC 0.951 average

Important: this is not scientifically identical calibration to fixed-surrogate
DQNGuard. Treat it as a multi-surrogate design/control reference, not a
budget-matched head-to-head claim.

## Architecture hypotheses

### A — pooled multi-surrogate DQN

Pool multiple surrogate-open confidence-state sets and fit **one DQN**.

Goal:
- one learned score function;
- one common nonlinear score space;
- one known-only budgeted final threshold.

Central design question:
How can multiple surrogate state sets be constructed without collapsing the
known taxonomy or leaking target information?

Do not implement until the evidence-partition design is written and reviewed.

### B — surrogate-specific DQNs + normalized aggregation

Train one DQN per surrogate evidence source, then map each DQN's output into a
common calibrated scale before aggregation.

Candidate aggregation families are proposals only until validated:
- normalized maximum / OR-like evidence;
- normalized mean;
- robust quantile/median;
- learned target-blind combiner using only allowed calibration evidence.

The normalization must be fitted without target labels. Raw thresholds from
different DQNs are not directly comparable.

### C — hybrid: one DQN + multi-surrogate deterministic guard

Keep one learned DQN confidence signal and move multi-surrogate reasoning into
the VarMax-derived deterministic guard/calibration side.

Goal:
- smallest architectural departure from current DQNGuard;
- retain one DQN score space;
- exploit multiple pseudo-open behaviors in deterministic gap/variance/energy
  calibration;
- retain the final known-only 5% threshold.

This is the preferred **first implementation candidate** because it is closest
to the current executable contract and should produce the fastest falsifiable
result.

## Evaluation protocol

For each candidate architecture, evaluate at minimum:

- realized held-out known rejection;
- Unknown precision / recall / F1;
- OSR macro F1;
- Unknown AUROC;
- per-target metrics;
- mean across target folds;
- standard deviation across target folds;
- **worst-target Unknown F1**;
- calibration feasibility/fallback status;
- score distributions and threshold provenance.

Primary scientific question is not only whether the mean rises. A method that
reduces catastrophic target-specific failures or target-to-target variance while
preserving the budget may be valuable even if mean F1 changes modestly.

## Selection rule for the final-project candidate

Do not select by target-test performance during tuning.

After all candidate configurations are frozen using allowed calibration evidence,
compare held-out target folds using this priority:

1. valid evidence partition and no leakage;
2. preserved 5% known-rejection calibration budget;
3. improved worst-target Unknown F1 / reduced catastrophic transfer failure;
4. mean Unknown F1;
5. OSR macro F1;
6. realized known-test rejection;
7. AUROC and secondary diagnostics.

A scientifically well-supported negative result is acceptable. Do not force a
"win" by changing the evaluation protocol after seeing target labels.

## Staged execution plan

### Stage 00 — freeze provenance and reproduce references

- confirm branch base and local Lambda checkout/worktree state;
- identify exact existing B0/B1/B2 result artifacts and source summaries;
- record cache/checkpoint identities used by the relevant lineage;
- reconstruct the exact 5% threshold semantics from current source;
- create a compact baseline table with provenance links;
- do not retrain unless existing evidence is insufficient.

Exit:
- baseline metrics and identities are machine-readable and reviewable;
- no unresolved target/surrogate naming ambiguity.

### Stage 01 — architecture/evidence-partition design

For A, B, and C specify:

- backbone taxonomy;
- which examples fit the DQN;
- which examples fit deterministic guard bands;
- which examples fit normalization/aggregation;
- which known examples set the 5% threshold;
- which target examples are completely untouched until test;
- score definition and direction;
- what is shared vs surrogate-specific.

Also identify the minimum source changes required for each architecture.

Exit:
- three executable designs with no target leakage;
- taxonomy integrity explicitly checked;
- C selected as the first implementation unless evidence shows it is invalid.

### Stage 02 — common evaluation/provenance contract

Before architecture code proliferates:

- define one result schema for B0/A/B/C;
- persist calibration identity, score normalization, threshold, metrics, and
  fallback status;
- add deterministic smoke fixtures where possible;
- preserve compatibility with existing reducer/analysis workflow or provide a
  small adapter.

Exit:
- one smoke result can be reduced and compared without manual reinterpretation.

### Stage 03 — architecture C smoke + small real run

Implement the hybrid candidate first.

Run:
1. synthetic/unit smoke where possible;
2. one reviewed real target fold;
3. compare against the matching fixed-surrogate DQNGuard cell.

Exit:
- common score and threshold are valid;
- budget semantics are preserved;
- no target leakage;
- result is interpretable enough to decide whether to scale.

### Stage 04 — architecture A smoke + small real run

Implement pooled multi-surrogate DQN only after the evidence-partition design is
settled.

Exit criteria mirror Stage 03.

### Stage 05 — architecture B smoke + small real run

Implement surrogate-specific DQN normalization/aggregation.

The stage must explicitly validate that normalization creates comparable score
semantics before any full matrix is allowed.

### Stage 06 — controlled architecture bake-off

Freeze one or more defensible configurations per architecture using calibration
evidence only.

Run the same target-fold set and seed policy.

Exit:
- no missing/duplicate target identities;
- consistent metrics/provenance;
- candidate chosen using the predeclared selection rule.

### Stage 07 — full multi-target evaluation

Run the selected architecture across the intended target set, preserving the
same scientific partitions and known-budget semantics.

If runtime permits, add multiple seeds only after the single-seed identity matrix
is complete and validated.

### Stage 08 — MTH 602 final-project analysis

Class-facing analysis should answer:

- why single-surrogate DQNGuard fails to generalize uniformly;
- why VarMax surrogate-all is easy under a fixed scorer but DQNGuard is not;
- which multi-surrogate architecture was tested;
- how the 5% known-rejection budget was preserved;
- whether target dependence was reduced;
- what happened to mean and worst-case Unknown F1;
- what the experiment teaches about learned calibration and generalization.

Reusable research implementation/results remain in PADataset. The MTH 602 repo
contains the pinned research source, class-specific analysis, figures, and final
report/presentation.

## First executable next action

Do **Stage 00 only**:

1. establish the prepared Lambda PADataset checkout/worktree state;
2. locate the exact B0 fixed-Scan DQNGuard summaries, B1 20-cell Target-Surrogate
   matrix source, and B2 VarMax surrogate-all summaries;
3. record source/cache/checkpoint/evaluator identities;
4. write a baseline-provenance artifact for review.

Do not implement architecture A/B/C until Stage 00 is complete and Stage 01
evidence partitions are explicit.


## Stage 00 current status

**COMPLETE — provenance frozen from the prepared Lambda evidence checkout.**

Machine-readable artifact:

- `docs/experiments/multisurrogate_dqnguard/stage00_baseline_provenance.json`

Recovered and verified:

- clean execution authority is `17e1147614f27702e43565089d618182ff71c5af`;
- historical evidence checkout is preserved read-only at
  `leaf2026-review-1571342865@b5a09cede6680b9e2a53eac244db4fbd7eaf76ec`;
- the historical tracked diff touches only `experiments/pa_dashboard.py` and two
  manuscript sections; the Git index is clean;
- the surviving run/config/checkpoint/cache lineage is 16,384 samples and the
  later 8,192 manuscript wording remains an explicit provenance conflict;
- B0 fixed-Scan DQNGuard is bound to all four evaluator summaries, configs and
  `best_model.pt` hashes;
- B1 is bound to all 20 ordered Target–Surrogate evaluator summaries, configs and
  checkpoints, and all 20 evaluator `unknown_f1` values exactly match the
  accepted rendered matrix;
- B2 VarMax surrogate-all is bound to all four evaluator summaries and the same
  underlying four OG backbone runs;
- the accepted paper main-results summary and rendered TS matrix are SHA-256
  pinned in the provenance artifact;
- the two historical aggregate-input CSVs named by `experiments/context/RESULTS.md`
  are absent from the current evidence checkout. They were **not recreated or
  invented**; the recovered per-run evidence chains and accepted rendered
  outputs are preserved instead.

Stage 00 exit conditions are satisfied: baseline metrics and identities are
machine-readable/reviewable and target/surrogate naming is unambiguous.

**Next:** Stage 01 only — write the explicit A/B/C evidence partitions and
taxonomy/leakage checks. Do not implement architecture A/B/C until Stage 01 is
reviewed.


## Stage 01 current status

**COMPLETE — evidence partitions frozen.**

Design artifact:

- `docs/experiments/multisurrogate_dqnguard/STAGE01_EVIDENCE_PARTITIONS.md`

The design enforces target quarantine, known-only backbone checkpoint selection,
disjoint calibration roles, one known-only 5% final threshold, and explicit
shared-vs-surrogate-specific state for A/B/C. Architecture C is selected as the
first implementation candidate, but implementation remains blocked on Stage 02's
common evaluation/provenance contract.

**Next:** Stage 02 only — define the common result schema and deterministic smoke
contract before architecture code proliferates.


## Stage 02 current status

**COMPLETE — common result/provenance contract frozen.**

Artifacts:

- `docs/experiments/multisurrogate_dqnguard/STAGE02_RESULT_CONTRACT.md`
- `docs/experiments/multisurrogate_dqnguard/stage02_result_schema.v1.json`

The contract fixes per-target identity, metrics, known-only threshold semantics,
architecture-specific provenance, deterministic smoke invariants, and reducer
rules. Architecture C may now enter Stage 03 smoke implementation; target-test
labels remain forbidden for tuning.

## Current MTH602 surrogate-all closeout status

**2026-12-01 — B/C GATE FROZEN; STOP RULE MET.**

Authoritative execution/recovery state:

- Workspace Control durable task: `mth602-final-multisurrogate-dqnguard-v1`
- PADataset execution SHA verified by Workspace Shell:
  `befe383fd67c8bca8d8ce370344b33c7e13cd52f`
- Frozen robustness inventory: 120 target←surrogate directions, 30 target×rep selector groups, four surrogate candidates/group.
- No target-test outcome is consumed by the gate at inference.

Frozen gate:

1. Compute Rule B (`confidence_geometry_score`) for all four surrogate candidates.
2. Rank Rule-B scores descending and compute
   `B_margin = top1_score - top2_score`.
3. Rule B and Rule C each nominate one surrogate.
4. `TRUST_RULE_C` iff `B_margin >= threshold`; otherwise
   `TRUST_RULE_B`.

Outer leave-one-target-out cross-fit thresholds:

- hold PA1: `43.11987258921783`
- hold PA2: `39.37067277177854`
- hold PA3: `39.37067277177854`
- hold PA4: `39.37067277177854`
- hold PA8: `37.09454743902094`

Final refit threshold using all 30 historical groups:

`39.37067277177854`

The final refit reproduces the same 30 decisions as the cross-fitted fold-specific thresholds.

Cross-fitted result:

- B-vs-C expert choice: **24/30 (80.0%)**
- selected DQNGuard U-F1: **0.910396 ± 0.109285**
- selected KR: **0.056167 ± 0.006046**
- selected OSR macro-F1: **0.903917 ± 0.071835**
- top-1 surrogate: **18/30**
- top-2 surrogate: **24/30**
- mean / median / worst U-F1 regret:
  **0.031426 / 0.000000 / 0.294674**
- paired U-F1 gain vs Rule B: **+0.056960**
- paired U-F1 gain vs Rule C: **+0.081894**
- paired U-F1 gain vs random/all-surrogate expectation: **+0.212871**
- full four-surrogate oracle-gap closure from random: **87.14%**
- remaining U-F1 gap to retrospective B/C meta-oracle: **0.017438**

Catastrophic-tail result:

- Rule C loses to Rule B by at least 0.10 U-F1 in 7/30 groups.
- The frozen gate demotes C in **all 7/7** of those cases.
- PA2 is `TRUST_RULE_B` on **6/6** reps, suppressing the full Rule-C PA2 tail, including the p0t1 B-vs-C delta of **0.668978 U-F1**.
- PA4 p0t1, where C loses **0.584405 U-F1** to B, is also correctly demoted.

### MTH602 stop decision

The predeclared stop rule is satisfied: approximately U-F1 >= 0.90,
KR <= 0.06, with material Rule-C catastrophic-tail suppression.

**Freeze the simple gate. Do not run the shallow tree, logistic gate, direct
four-way surrogate-all selector, or generated/synthetic-surrogate experiments
for the MTH602 final project.**

### Next executable work

Final-project closeout only:

1. persist canonical machine-readable gate tables and provenance;
2. produce robustness and Rule A/B/C/gate comparison tables/figures;
3. produce picker regret/rank and seed-responsiveness/choice figures;
4. produce final DQNGuard vs DQN-IDS vs VarMax vs random vs picker vs oracle comparison;
5. write methods, results/discussion, limitations, reproducibility, and Future Work;
6. keep synthetic/learned pseudo-unknown surrogate generation in journal Future Work.


## Paper-production workspace ready

**2026-12-01 — data/evidence package frozen; figure generation is next.**

Journal/MTH602 shared paper workspace:

- `papers/dqnguard_journal_extension/CONTEXT.md`
- `papers/dqnguard_journal_extension/DATA_REGISTRY.md`
- `papers/dqnguard_journal_extension/PAPER_GROUND_TRUTH.md`
- `papers/dqnguard_journal_extension/PAPER_EVIDENCE_MAP.md`
- `papers/dqnguard_journal_extension/FIGURE_PLAN.md`
- `papers/dqnguard_journal_extension/PAPER_PLAN.md`

Tracked paper-ready numerical sources:

- `results/canonical_final_osr_120_v1.csv` — exact 120 directional cases;
- `results/all_seed_l2o_cell_summary_v1.csv` — six-rep mean/SD for 20 directions × 3 methods;
- `results/final_method_comparison_v1.csv` — method/selector/oracle progression;
- `results/surrogate_all_bc_gate_crossfit_v1.csv` — exact 30 cross-fitted gate decisions;
- `results/surrogate_all_bc_gate_summary_v1.json` — frozen protocol/metrics;
- `results/bc_gate_explanation_v1.csv` — B-margin vs C-minus-B outcomes;
- `results/selector_group_outcomes_v1.csv` — per-group Rule A/B/C/gate/oracle choices, ranks and regrets.

No new experiment data are required for the present MTH602 or journal package. Generated/synthetic surrogate work is Future Work.

### Frozen figure order

1. DQNGuard six-rep averaged 20-cell Target--Surrogate U-F1 heatmap.
2. Matching DQNGuard / DQN-IDS-style / VarMax three-panel heatmap.
3. Overall 120-direction method comparison.
4. Random → A → B → C → B/C Gate → meta-oracle → full oracle progression.
5. Gate-explanation scatter: Rule-B top1–top2 margin vs U-F1(C) − U-F1(B), target-colored, threshold reference 39.370673.
6. Per-target B/C/gate plot emphasizing PA2 tail suppression.
7. Selector regret/rank distribution.
8. Seed-responsiveness / surrogate-choice grid.

### Immediate next action

**Create Figure 1 only** from:

`docs/experiments/multisurrogate_dqnguard/results/all_seed_l2o_cell_summary_v1.csv`

using the historical MILCOM Target--Surrogate matrix generator as the style/reproducibility starting point:

`papers/milcom2026/figures/target_surrogate_matrix/make_target_surrogate_matrix.py`

Write the new generator/output under `papers/dqnguard_journal_extension/figures/`. Do not modify historical MILCOM assets.
