# Curated public source/reproducibility package

The repository retains scientific history, but the archival-paper release package is built from an explicit allowlist so external researchers do not need internal CI, operator records, scratch experiments, manuscript-production history, or machine-specific infrastructure.

## Build

From a clean checkout:

```bash
python release/build_public_package.py --outdir release/out/public
```

Optional ZIP:

```bash
python release/build_public_package.py \
  --outdir release/out/public \
  --zip release/out/padataset-dqnguard-public.zip
```

The builder copies only paths listed in [public_package_files.json](public_package_files.json) and writes `PUBLIC_PACKAGE_MANIFEST.json` containing SHA-256 and byte size for every packaged source file.

## Validate

```bash
python release/validate_public_package.py --package-root release/out/public
```

Validation checks:

- exact allowlisted file set;
- package-manifest SHA-256 and byte sizes;
- user-specific/internal-control strings and common secret prefixes;
- repository-relative Markdown links;
- no symlinks.

## Publication gate

The staging package is **not yet a final public release**. Final validation additionally requires approved license and citation files:

```bash
python release/validate_public_package.py \
  --package-root release/out/public \
  --require-publication-metadata
```

That command must fail until real `LICENSE` and `CITATION.cff` files are approved and included. The CI workflow explicitly verifies that this gate remains closed rather than inventing metadata.

## Scientific scope

The package includes:

- DQNGuard, VarMax, RF backbone/data-loader, and RF-adapted comparator source;
- frozen manuscript result CSV/JSON evidence;
- deterministic figure/table generators;
- public reproduction wrapper;
- public dataset/Kaggle staging tools and documentation.

It does not include model checkpoints, large RF payloads, internal Lambda/Workspace workflows, task state, third-party reference PDFs/OCR derivatives, or historical scratch assets.

The complete repository remains the provenance history; the curated package is the reader-facing release artifact.
