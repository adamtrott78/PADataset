# PADataset public-release inventory

Status: stage-1 non-destructive inventory  
Authority baseline: `ff8446b43bfa8a550845a9e3be24f9d2287a1a82`  
Tree: `33e3a229c21a13c8ff8f7a133d5bed25646e7883`  
Working branch: `padataset-public-reproducibility-release-v1`

## Repository snapshot

The authorized release branch contains 751 Git tree entries: 632 blobs and 119 directories. GitHub reports the repository at roughly 1.2 GB. The branch is a dedicated release lane and is not interchangeable with current `main`; at inventory time `main` was `7cfe0ab61cc16785f4d267273b48a63361c595dd` and the histories were diverged. Do not rebase, reset, or merge this lane merely to match `main`.

High-density areas include:

- `papers/milcom2026/`: 145 tracked files
- `manifests/configs/`: 96 tracked files
- `docs/experiments/`: 82 tracked files
- `papers/dqnguard_journal_extension/`: 67 tracked files
- root: 24 tracked files

No raw dataset/model payloads with `.mat`, `.h5`, `.npy`, `.npz`, `.pt`, or `.pth` are tracked on this branch. The repository therefore contains source, manifests, frozen result summaries, diagnostics, paper assets, and provenance—not the complete publishable dataset payload.

No root code/data license, `CITATION.cff`, Python dependency manifest, Conda environment file, `pyproject.toml`, or container definition is present.

## Classification

| Category | Primary material | Public-release treatment |
|---|---|---|
| Public / reader-facing | active RF generation, preprocessing, model/evaluation source; project overview | Keep, but route through a new public-first README and portable setup instructions. |
| Paper reproducibility | `docs/experiments/multisurrogate_dqnguard/results/`; DQNGuard journal figure generators; `tables/make_core_tables.py`; selected method/config documentation | Promote into a simple reproduction entrypoint with frozen inputs, commands, expected outputs, and checksums. |
| Dataset / release material | protocol generators, dataset manifests, schema-relevant source, capture/banking/preprocessing code | Keep; add a data card, schema, manifest/checksum contract, and Kaggle package layout. |
| Archival scientific history | `papers/milcom2026/`; `legacy/`; diagnostic runs; incident reports; old experiment inventories | Preserve in Git history/current research tree, but keep out of the default reader path and curated release archive unless explicitly needed. |
| Internal orchestration | Lambda/Workspace CI workflows; `docs/cleanup/PHASE10_OPERATOR_VALIDATION.md`; task/handoff documents; operator command records | Exclude from the public reproduction package. Preserve historically; do not make readers depend on them. |
| Generated / cache-like | diagnostic PNG montages, notebook outputs, rendered figures, `.bak` paper files | Keep only when they are frozen evidence; otherwise exclude from curated release packaging and regenerate from tracked sources. |
| Stale scratch / smoke | `legacy/scratch/`; tiny/smoke manifests/results/incidents; temporary templates/debug scripts | Archive or exclude from release packaging. Do not delete scientific history in the release task. |
| Local-machine-specific | hard-coded `/home/atrott/...` and `~/adamArchives/...` paths in active scripts, manifests, docs, provenance exports | Active public commands must become repo-relative/environment-driven. Frozen evidence may retain original paths but must be labeled historical provenance. |
| Secret / privacy / security risk | internal runner names, Workspace paths, home paths, runtime token variable usage | Exclude internal runtime surfaces from the curated package. No literal credential was found in the stage-1 prefix scan. |
| Requires review | third-party reference PDFs/OCR derivatives; licensing of code/data; manuscript-production assets | Keep out of final distributable package until redistribution/licensing status is resolved. |

## Reader-facing assets worth promoting

The strongest frozen reproducibility inputs already exist:

- `docs/experiments/multisurrogate_dqnguard/results/canonical_final_osr_120_v1.csv`
- `docs/experiments/multisurrogate_dqnguard/results/all_seed_l2o_cell_summary_v1.csv`
- `docs/experiments/multisurrogate_dqnguard/results/final_method_comparison_v1.csv`
- `docs/experiments/multisurrogate_dqnguard/results/surrogate_all_bc_gate_crossfit_v1.csv`
- `docs/experiments/multisurrogate_dqnguard/results/surrogate_all_bc_gate_summary_v1.json`
- `docs/experiments/multisurrogate_dqnguard/results/bc_gate_explanation_v1.csv`
- `docs/experiments/multisurrogate_dqnguard/results/selector_group_outcomes_v1.csv`
- eight DQNGuard journal figure generators under `papers/dqnguard_journal_extension/figures/`
- `papers/dqnguard_journal_extension/tables/make_core_tables.py`

These should be wrapped by a public reproduction contract rather than forcing readers through internal task/state documentation.

## Large or confusing tracked artifacts

The largest tracked blobs are diagnostic spectrogram montages (approximately 5.6–7.1 MB each) and a legacy notebook (approximately 5.3 MB). They are useful historical evidence but are poor default entrypoints. The repository also tracks three `.bak` MILCOM section files and substantial third-party reference-note material.

## Immediate hygiene priorities

1. Replace the current operations-heavy root README with a public-first project/reproducibility overview while preserving internal operational history elsewhere.
2. Create a dedicated `reproducibility/` reader surface that consumes frozen result files and figure/table generators without task-capsule terminology.
3. Create a dedicated `dataset_release/` surface for schema, data card, manifest, checksums, usage/license notes, and Kaggle metadata.
4. Remove local absolute-path assumptions from active public commands and setup logic; preserve raw historical provenance separately.
5. Exclude internal CI/operator surfaces, scratch work, third-party reference material, and nonessential diagnostics from the curated release package.
6. Add explicit dependency/environment documentation and a deterministic clean-clone smoke path.
7. Resolve code/data licensing and citation metadata before publication.

No files were deleted or scientifically modified during this inventory.
