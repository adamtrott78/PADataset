# Original DQNGuard vs Present Robustness Study — Evidence Reconciliation

## Purpose

Prevent invalid comparisons between three different evidence objects:

1. the original DQNGuard **fixed-Scan headline evaluation**;
2. the original DQNGuard **20-direction Target–Surrogate Matrix**;
3. the present **20-direction × six-replication robustness study**.

These are not interchangeable.

This artifact records what is already established and what causal claims remain unsupported.

---

# 1. Evidence objects

## A. Original fixed-Scan evaluation

Recovered Stage-00 aggregate:
- 4 target folds: Burst, Sustain, Hop, Replay;
- surrogate behavior: Scan;
- Unknown F1: **0.8646** mean;
- Known rejection: **0.0500** mean;
- OSR macro-F1: **0.8806** mean;
- Unknown AUROC: **0.8910** mean;
- known-rejection budget: 5%.

Recovered representative backbone recipe:
- source: OTA;
- feature length: 16,384;
- seed: 0;
- learning rate: 2e-4;
- batch size: 16;
- entropy-loss weight: 0.05;
- epochs: 60;
- patience: 10;
- early-stopping mode: `open_conf`;
- open-validation fraction: 0.15;
- balanced open validation enabled.

This is the source of the familiar “~0.865 U-F1” DQNGuard headline.

## B. Original 20-direction Target–Surrogate Matrix

Recovered accepted matrix:
- 20 ordered target–surrogate cells;
- one seed/config realization;
- all 20 accepted rendered cells match surviving evaluator evidence;
- mean Unknown F1 across the 20 cells: **0.4114**;
- Scan-surrogate mean across Burst/Sustain/Hop/Replay: **0.7908**.

Representative L2O matrix backbone recipe:
- feature length: 16,384;
- seed: 0;
- learning rate: 2e-4;
- batch size: 8;
- entropy-loss weight: 0.05;
- **epochs: 1**;
- early-stopping mode: `open_conf`;
- open-validation fraction: 0.15;
- true open validation required.

The original 20-direction matrix therefore does **not** share the same training recipe as the original fixed-Scan headline experiment.

## C. Present robustness study

Design:
- 20 ordered target–surrogate directions;
- six robustness replications per direction;
- 120 directional cases.

DQNGuard all-120 aggregate:
- Unknown F1: **0.6975 ± 0.3056**;
- Known rejection: **0.0557 ± 0.0090**;
- OSR macro-F1: **0.8037 ± 0.1375**.

Current reference-replication (`partition_seed=0, training_seed=0`) mean over 20 directions:
- Unknown F1: **0.6656**.

Current Scan-surrogate mean:
- reference replication only: **0.6342**;
- across all six robustness replications: **0.8178**.

Current six-replication Scan-surrogate target means:
- Burst: **0.6774**;
- Sustain: **0.9528**;
- Hop: **0.8666**;
- Replay: **0.7744**.

Current backbone recipe (frozen t007-derived robustness configuration):
- feature length: 16,384;
- HPO-selected t007 recipe from known-validation evidence only;
- learning rate: 7.04567293035e-5;
- batch size: 8;
- entropy-loss weight: 0.1;
- label smoothing: 0.1;
- dropout: 0.3;
- gradient clipping: 0.5;
- plateau LR scheduler;
- epochs: 60;
- patience: 10;
- checkpoint selection: known-validation-only best model;
- early stopping: known-only;
- target quarantined until test;
- deterministic training profile;
- five partition seeds plus targeted second training seed;
- DQNGuard evaluator seed fixed at 42.

---

# 2. What the numbers actually say

## The perceived “Scan collapse” depends on which prior result is used

Comparing the present six-replication Scan-surrogate mean (**0.8178**) with the original fixed-Scan headline (**0.8646**) gives a difference of about **−0.0468** U-F1.

But comparing the same present Scan-surrogate mean (**0.8178**) with the **Scan column of the original 20-direction matrix** (**0.7908**) gives about **+0.0270** U-F1.

Therefore the article must not say simply:
> “Scan-surrogate performance fell from 0.865 to the current value.”

The 0.865 headline and the original 20-direction matrix came from different training/evaluation objects.

## The present all-direction result is much stronger than the original 20-direction matrix

- original 20-direction mean U-F1: **0.4114**;
- present reference-replication 20-direction mean: **0.6656**;
- present all-six-replication mean: **0.6975**.

This is consistent with the present study using a substantially different/finalized backbone-training and checkpoint-selection protocol.

However, this is **not** a controlled ablation of training recipe alone. Multiple protocol elements changed simultaneously.

---

# 3. Substantive protocol developments

The present robustness study improves the experimental protocol in ways that should count toward the archival contribution.

### Training recipe
Original 20-direction matrix:
- preliminary one-epoch L2O backbones;
- lr 2e-4;
- entropy weight 0.05.

Present study:
- finalized HPO-selected t007 recipe;
- 60-epoch maximum;
- known-validation checkpoint selection;
- lr ≈ 7.05e-5;
- entropy weight 0.1;
- gradient clipping and plateau scheduling.

### Target isolation
Original configurations use `open_conf` early-stopping/open-validation machinery.

Present study:
- target quarantined until test;
- `open_val_frac=0`;
- known-only early stopping/checkpoint selection;
- target-test feedback explicitly forbidden.

This is an important methodological strengthening and should be described accurately.

### Robustness sampling
Original matrix:
- one seed realization.

Present study:
- five distinct data partitions at fixed backbone-training seed;
- one additional backbone-training-seed realization on the reference partition;
- 120 directional cases.

---

# 4. Safe manuscript claims

Supported:

> The present study re-evaluates the complete Target–Surrogate Matrix using the finalized backbone-training recipe and a stricter target-quarantine protocol, then repeats the analysis across five data partitions and an additional training-seed realization.

Supported:

> The original 20-direction matrix averaged 0.411 U-F1 under its preliminary one-epoch L2O configuration; the present reference replication averages 0.666, and the complete six-replication study averages 0.698.

Supported:

> The original fixed-Scan headline and the original 20-direction matrix are distinct experiments and should not be treated as the same baseline.

Supported:

> Across all six current replications, Scan as the surrogate averages approximately 0.818 U-F1, compared with approximately 0.791 for the Scan column of the original 20-direction matrix.

Supported:

> The current protocol adds independent data-partition variation and targeted backbone-training-seed variation, allowing structural target/surrogate effects to be separated from one favorable split or training realization.

---

# 5. Claims that are not yet justified

Do not state as causal fact:

> “The current matrix is better because we trained longer.”

The training recipe changed in several ways together.

Do not state:

> “The old Scan result dropped because of the random seed.”

The fixed-Scan headline and current robustness matrix differ in more than seed.

Do not treat:
- original fixed-Scan 0.865;
- old matrix Scan 0.791;
- current reference Scan 0.634;
- current six-rep Scan 0.818

as four measurements from one controlled experiment.

They belong to different protocols/aggregation levels.

---

# 6. Recommended archival framing

Use the prior work to establish two facts:

1. the original fixed-Scan study showed that DQNGuard can reach a strong operating point;
2. the original Target–Surrogate Matrix revealed that the choice of surrogate can dominate performance.

Then state the technical need for the present study:

> The present study rebuilds that transfer analysis around the finalized training recipe, strict target quarantine, and repeated data/training realizations. This provides the evidence required to distinguish persistent target–surrogate structure from a single split or training run and to evaluate target-blind surrogate selection under a stronger experimental protocol.

This makes the extension visibly substantive without hiding or over-explaining historical implementation mistakes.

---

# 7. Remaining reconciliation work

Before final prose:
- verify whether any other accepted MILCOM text/table summarizes the original 20-cell mean differently;
- verify exact paper wording for the fixed-Scan result so the manuscript quotes the same metric/aggregation;
- decide how much of the protocol-change table belongs in main text versus supplement;
- decide whether an old-vs-current heatmap earns a figure slot after the new visual-selection audit.

No new experiment is required for these checks.
