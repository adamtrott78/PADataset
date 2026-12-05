# Replication Semantics — Exact Provenance

## Status

**FROZEN for paper-facing terminology.**

This file resolves the internal robustness IDs `p0t0`, `p1t0`, `p2t0`, `p3t0`, `p4t0`, and `p0t1` from the actual accepted robustness execution package.

Do not infer these meanings from the letters alone.

## Source provenance

Execution/plumbing branch inspected:

`mth602-robustness-pipeline-plumbing-v1@7559dcccacb02870cab737199dacd19829093a71`

Accepted seed-freeze candidate recorded by the robustness package:

`3fd1454bc20b89580f14c2e319d9b33766ea14b5`

Primary source artifacts:
- `docs/experiments/mth602_final_robustness_v1/SEED_FREEZE_CANDIDATE.md`
- `manifests/mth602_final_robustness_v1.json`
- `manifests/configs/mth602_final_robustness_v1/<pair>/pXX_tYY.json`
- robustness implementation in `discriminate.py`
- final canonical 120-direction table

## Exact seed ownership

### Partition seed

`partition_seed` controls the **data realization**:

- train/validation/test partition construction;
- open-set partitioning;
- deterministic calibration-subset selection used by the standard DQNGuard evaluator.

In the accepted implementation, `partition_seed` is passed to `DataSetup.seed`, which drives the shuffled known-class train/validation/test split and the open-set split.

### Training seed

`training_seed` controls **backbone-training randomness on a fixed partition**:

- Python RNG;
- NumPy RNG;
- PyTorch RNG;
- CUDA RNG;
- model parameter initialization through the seeded PyTorch RNG;
- stochastic training operations such as dropout;
- deterministic DataLoader ordering and worker RNG.

The robustness implementation uses `training_seed` in `configure_training_reproducibility` and as the DataLoader seed.

### DQNGuard evaluator seed

The standard DQNGuard evaluator keeps its own DQN seed fixed at **42**.

Therefore the `t` axis is **not** a DQN decision-layer seed experiment. It changes backbone/model-training randomness while the DQN evaluator seed remains fixed.

## Six settings used in the final robustness study

The original seed-freeze design defined five partition seeds `0..4` and ten training seeds `0..9`, but the final MTH602 campaign deliberately used a reduced non-Cartesian design.

| Internal ID | Partition seed | Backbone training seed | Paper-facing role |
|---|---:|---:|---|
| `p0t0` | 0 | 0 | reference replication |
| `p1t0` | 1 | 0 | partition replication 1 |
| `p2t0` | 2 | 0 | partition replication 2 |
| `p3t0` | 3 | 0 | partition replication 3 |
| `p4t0` | 4 | 0 | partition replication 4 |
| `p0t1` | 0 | 1 | training-seed replication on the reference partition |

The scientific design therefore contains:

- **five data partitions** (partition seeds 0–4) with backbone training seed fixed at 0; and
- **one additional retraining of the reference partition** with training seed 1.

This separates broad partition sensitivity from a targeted estimate of training-randomness sensitivity without running the full 5×10 factorial.

## Recommended manuscript wording

Preferred compact description:

> Each target–surrogate direction is evaluated under six robustness replications. Five replications vary the train/validation/test partition while holding the backbone training seed fixed; a sixth retains the reference partition and changes the backbone training seed, isolating sensitivity to model-training randomness.

If more detail is needed:

> We use partition seeds 0–4 with a fixed backbone training seed of 0, then retrain the reference partition once with training seed 1. The partition seed changes sample assignment to training, validation, and test sets, whereas the training seed changes model initialization and stochastic training/DataLoader behavior. The DQNGuard evaluator seed remains fixed.

## Reader-facing case labels

Do not print `p#t#` in the article.

For ordinary aggregate prose:
- “across six robustness replications”
- “across five data partitions”
- “under the alternate backbone training seed”

For a case that must be individually labeled in a figure:
- `Reference`
- `Partition 1`
- `Partition 2`
- `Partition 3`
- `Partition 4`
- `Training-seed replication`

If a point annotation needs maximal precision:
- “Hop — Partition 1”
- “Hop — training-seed replication”

Do not call the sixth case “initialization seed” alone, because the training seed also controls other stochastic training and DataLoader RNG.

## Statistical interpretation

The six settings are **not a full factorial sample** of partition × training seeds.

Therefore:
- partition sensitivity is evaluated using the five partition realizations at training seed 0;
- targeted training-seed sensitivity is evaluated by comparing the reference partition under training seeds 0 and 1;
- do not imply five independent training seeds;
- do not imply all partition/training interactions were sampled.

This distinction should remain explicit wherever replication variance is interpreted.
