# Public-release architecture recommendation

## Decision

**Recommend option 2: a curated release-oriented surface inside PADataset, backed by a whitelist-based reproducibility package.**

Do not create a second repository by default. Do not treat the entire historical PADataset tree as the release artifact.

## Why

The existing repository already contains the authoritative source lineage, frozen result tables, figure/table generators, capture/preprocessing code, and paper evidence. Splitting those into a second repository would introduce synchronization drift and duplicate provenance.

At the same time, the whole repository is not an appropriate archival-paper entry surface: it is large, contains substantial historical/scratch/manuscript material, exposes local-machine assumptions and internal runner/workflow details, and includes third-party reference material whose redistribution status should not be presumed.

A curated in-repository surface gives readers a clean path while retaining one authoritative code history.

## Target public layout

The planned reader-facing contract is:

```text
README.md
reproducibility/
  README.md
  FROZEN_RESULTS.md
  environment/
  scripts/
  checksums/
dataset_release/
  README.md
  DATA_CARD.md
  SCHEMA.md
  MANIFEST.csv
  CHECKSUMS.sha256
  kaggle/
    dataset-metadata.json
    README.md
docs/public_release/
  INVENTORY.md
  RELEASE_ARCHITECTURE.md
  SECURITY_AND_PORTABILITY_AUDIT.md
```

Exact filenames may be adjusted during implementation, but the separation of concerns should remain.

## Reproduction contract

The public reproduction entrypoint should support deterministic regeneration of manuscript-relevant figures and tables from tracked frozen result sources. It must:

- name the exact frozen input files;
- translate internal PA IDs to Scan/Burst/Sustain/Hop/Replay at presentation time;
- run without Workspace Control, Workspace Shell, task capsules, or operator authority concepts;
- document Python/Matplotlib and any other required versions;
- write outputs to a disposable output directory rather than tracked source paths;
- verify source checksums before rendering;
- compare generated outputs structurally/numerically where feasible;
- never launch training or change scientific results.

## Dataset contract

The repository does not currently contain the full dataset payload. The public dataset surface should therefore separate:

1. dataset schema and acquisition/preprocessing methodology;
2. immutable manifest/checksum metadata;
3. code required to interpret/load released records;
4. the externally hosted payload (planned Kaggle publication, only after explicit authorization).

The GitHub repository should remain useful even when the large dataset is hosted elsewhere.

## Packaging policy

Build the final release archive from an explicit allowlist, not by assuming every tracked file is publication material. The packaging manifest should include public source, reproducibility inputs/scripts, dataset metadata, license/citation files, and checksums; it should exclude internal workflows, operator docs, task handoffs, scratch/smoke material, private/local path records that are not required provenance, third-party reference PDFs/OCR derivatives, and nonessential generated diagnostics.

Historical scientific evidence remains in Git. Exclusion from the distributable package is not deletion.

## Why not option 1

Linking the repository exactly as it stands would expose an operations-oriented README, local paths, internal CI details, and a large amount of unrelated historical material. A reader would have difficulty identifying the minimal reproduction path.

## Why not option 3 yet

A dedicated DQNGuard repository would be cleaner visually but would duplicate code/results and require an ongoing synchronization contract. Reconsider a new repository only if one of these becomes true:

- licensing/redistribution constraints cannot be isolated within PADataset;
- the curated package cannot be generated cleanly without copying a large fraction of the repository;
- maintenance ownership requires DQNGuard to evolve independently of PADataset;
- the user explicitly prefers a new public identity after seeing the prepared in-repo surface.

Creating a new public repository remains a publication-stage user decision.

## Paper linkage

The eventual paper should link to:

- the cleaned PADataset repository/reproducibility entrypoint;
- an immutable release/tag or release-candidate commit after authorization;
- the separately published dataset URL (for example Kaggle) after authorization.

The manuscript task should receive only those final URLs plus concise Data and Code Availability wording; it should not inherit internal release machinery.
