# About this curated package

This directory describes the reader-facing PADataset/DQNGuard source and reproducibility archive.

The archive is intentionally smaller than the full research repository. It contains:

- DQNGuard, VarMax, RF backbone/data-loader, and RF-adapted comparator source;
- frozen manuscript result CSV/JSON evidence;
- deterministic paper figure/table generators;
- the clean paper-reproduction entrypoint;
- dataset-release/data-card/schema/Kaggle staging documentation and public validation tools;
- frozen SHA-256 and exact byte-size metadata for the selected feature-cache dataset unit;
- scientific environment boundaries and licensing status.

It intentionally excludes non-scientific CI/operations material, historical scratch work, third-party reference PDFs/OCR derivatives, model checkpoints, and large RF payload bytes.

## Selected data unit

The first staged external dataset unit is the **derived DQNGuard feature cache at L=16,384**:

- 360 HDF5 files;
- 120 per protocol;
- 78,583,098,208 exact bytes;
- SHA-256 identity and exact sizes frozen under `dataset_release/checksums/`.

It is a paper-reproducibility derivative, **not raw RF data**. Raw/model-ready OTA I/Q banks are a separately planned future tier.

See:

- [../reproducibility/README.md](../reproducibility/README.md) for paper-asset reproduction;
- [../dataset_release/README.md](../dataset_release/README.md) for data-release staging;
- [SCIENTIFIC_ENVIRONMENT.md](SCIENTIFIC_ENVIRONMENT.md) for runtime boundaries;
- [../docs/public_release/LICENSING.md](../docs/public_release/LICENSING.md) for the unresolved publication license gate.

The archive is generated and validated from an explicit allowlist in the source repository. Its `PUBLIC_PACKAGE_MANIFEST.json` binds every packaged file by SHA-256 and byte size.

A final archival release must not be published until approved `LICENSE` and final root `CITATION.cff` files exist and the dataset publication gates are resolved.
