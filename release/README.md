# About this curated package

This directory describes the reader-facing PADataset/DQNGuard source and reproducibility archive.

The archive is intentionally smaller than the full research repository. It contains:

- DQNGuard, VarMax, RF backbone/data-loader, and RF-adapted comparator source;
- frozen manuscript result CSV/JSON evidence;
- deterministic paper figure/table generators;
- the clean paper-reproduction entrypoint;
- dataset-release/data-card/schema/Kaggle staging documentation and public validation tools;
- scientific environment boundaries and licensing status.

It intentionally excludes internal CI/operator machinery, task-control state, historical scratch work, third-party reference PDFs/OCR derivatives, model checkpoints, and large RF payloads.

See:

- [../reproducibility/README.md](../reproducibility/README.md) for paper-asset reproduction;
- [../dataset_release/README.md](../dataset_release/README.md) for data-release staging;
- [SCIENTIFIC_ENVIRONMENT.md](SCIENTIFIC_ENVIRONMENT.md) for runtime boundaries;
- [../docs/public_release/LICENSING.md](../docs/public_release/LICENSING.md) for the unresolved publication license gate.

The archive is generated and validated from an explicit allowlist in the source repository. Its `PUBLIC_PACKAGE_MANIFEST.json` binds every packaged file by SHA-256 and byte size.

A final archival release must not be published until approved `LICENSE` and `CITATION.cff` files exist and the dataset publication gates are resolved.
