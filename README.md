# DQNGuard / PADataset

PADataset is the research framework and data lineage behind **DQNGuard: Towards Open-World RF Preliminary-Action Detection** and the follow-on DQNGuard robustness/reproducibility work.

The repository covers RF preliminary-action generation, over-the-air acquisition, preprocessing, model/evaluation code, frozen open-set-recognition (OSR) result summaries, and deterministic paper-asset generation. The public release is organized so a reader can reproduce reported figures/tables without understanding the project's internal orchestration history.

## Start here

- **Reproduce paper figures and tables:** [reproducibility/README.md](reproducibility/README.md)
- **Understand the frozen result inputs:** [reproducibility/FROZEN_EVIDENCE.md](reproducibility/FROZEN_EVIDENCE.md)
- **PA names and public terminology:** [reproducibility/TERMINOLOGY.md](reproducibility/TERMINOLOGY.md)
- **Dataset release status and schema:** [dataset_release/README.md](dataset_release/README.md)
- **Data card:** [dataset_release/DATA_CARD.md](dataset_release/DATA_CARD.md)
- **Release-design/audit record:** [docs/public_release/](docs/public_release/)

## Scientific scope

DQNGuard studies open-world recognition of RF **preliminary actions**. Public-facing PA names are:

| Internal ID | Public name |
|---|---|
| PA1 | Scan |
| PA2 | Burst |
| PA3 | Sustain |
| PA4 | Hop |
| PA8 | Replay |

The framework spans Wi-Fi, Bluetooth, and Zigbee research workflows. Closed-set PA classification and open-set rejection are separate operations; the public paper reproduction path uses already-frozen result tables and does **not** retrain models.

## What is reproducible from Git alone

The repository contains the frozen machine-readable inputs used by the current DQNGuard figure/table generators:

- `docs/experiments/multisurrogate_dqnguard/results/canonical_final_osr_120_v1.csv`
- `docs/experiments/multisurrogate_dqnguard/results/all_seed_l2o_cell_summary_v1.csv`
- `docs/experiments/multisurrogate_dqnguard/results/final_method_comparison_v1.csv`
- `docs/experiments/multisurrogate_dqnguard/results/surrogate_all_bc_gate_crossfit_v1.csv`
- `docs/experiments/multisurrogate_dqnguard/results/surrogate_all_bc_gate_summary_v1.json`
- `docs/experiments/multisurrogate_dqnguard/results/bc_gate_explanation_v1.csv`
- `docs/experiments/multisurrogate_dqnguard/results/selector_group_outcomes_v1.csv`

The corresponding figure generators are under `papers/dqnguard_journal_extension/figures/`; the core table generator is `papers/dqnguard_journal_extension/tables/make_core_tables.py`.

A minimal render environment is Python 3.11 with NumPy, Pandas, and Matplotlib. See [reproducibility/README.md](reproducibility/README.md) for the exact current commands.

## What is not in Git

The complete RF dataset payload, feature caches, model checkpoints, and large generated training artifacts are not tracked in this repository. The public dataset package is being staged separately under [dataset_release/](dataset_release/). The final large-data hosting URL will be added only after publication is explicitly authorized.

## Repository map

| Path | Purpose |
|---|---|
| `core/`, `protocol/`, `txrx/` | RF generation/acquisition support |
| `scripts/preprocess/` | banking, resplicing, cache/preprocessing operations |
| `experiments/` | training/evaluation implementation and method contexts |
| `docs/experiments/multisurrogate_dqnguard/results/` | frozen DQNGuard robustness/result sources |
| `papers/dqnguard_journal_extension/figures/` | deterministic figure generators |
| `papers/dqnguard_journal_extension/tables/` | deterministic table generator |
| `reproducibility/` | public paper-reproduction entrypoint |
| `dataset_release/` | public dataset-release documentation/staging |
| `legacy/`, older diagnostics, paper-production notes | preserved research history; not required for normal reproduction |

## Historical and internal material

PADataset has a long research history. Older notebooks, smoke runs, incident reports, local-machine manifests, manuscript-production notes, and internal CI/operator artifacts are preserved for provenance but are not part of the intended reader-facing release package.

The pre-public-release operations README is preserved at [docs/archive/ROOT_README_PRE_PUBLIC_RELEASE.md](docs/archive/ROOT_README_PRE_PUBLIC_RELEASE.md).

## Citation

Please cite the DQNGuard archival paper associated with the release. Final citation metadata and any archival identifier will be added before the public release is finalized; this repository does not invent a DOI or publication identifier that has not been issued.

## License

**License selection is not yet finalized for the public code/data package.** Do not assume that repository visibility alone grants reuse rights. Code, data, and third-party reference material require explicit rights review before the final release. See [docs/public_release/LICENSING.md](docs/public_release/LICENSING.md).

## Reproducibility integrity

Scientific result values are frozen under this release task. Public-release work may improve documentation, packaging, portability, and deterministic rendering, but it must not retrain models or silently alter frozen result tables.
