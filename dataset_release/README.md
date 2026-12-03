# PADataset dataset-release surface

This directory stages the public dataset package contract. The complete RF payload is not tracked in Git; final file identities and checksums therefore come only from the actual selected payload bytes.

## Representations

Two tiers are prepared separately:

1. **raw/model-ready OTA I/Q banks** — the RF dataset representation, preserving 400,000-sample windows and sample provenance;
2. **derived 16,384 feature caches** — the exact type of representation used by the frozen DQNGuard experiment lineage.

See [PAYLOAD_STRATEGY.md](PAYLOAD_STRATEGY.md), [SCHEMA.md](SCHEMA.md), and [checksums/README.md](checksums/README.md).

## Build an exact file inventory

From any staged publication-unit directory:

```bash
python dataset_release/build_file_inventory.py \
  --payload-root /path/to/staged/payload \
  --out /path/to/FILES.csv \
  --summary /path/to/FILES.summary.json
```

The output is deterministic and contains only relative paths, byte sizes, and SHA-256 digests. The output files must be outside the payload root so they cannot inventory themselves.

## Validate an inventory

```bash
python dataset_release/validate_file_inventory.py \
  --payload-root /path/to/staged/payload \
  --inventory /path/to/FILES.csv
```

Final validation re-hashes every payload file and fails on missing/extra files, unsafe paths, size/hash mismatches, symlinks, duplicate paths, or a publication unit above the configured Kaggle size ceiling.

Use `--skip-hash` only for a fast structural preflight; it is not release evidence.

## Kaggle staging

The Kaggle metadata template remains intentionally non-publishable until the owner/slug and approved license are supplied. Validate resolved metadata with:

```bash
python dataset_release/kaggle/validate_metadata.py /path/to/dataset-metadata.json \
  --staging-root /path/to/kaggle/staging
```

No upload is performed by these tools.

## Frozen feature-cache identity

The complete 360-file 16,384 feature-cache file set has been enumerated and SHA-256 bound by protocol under [checksums/](checksums/). This resolves the derived paper-reproducibility payload identity without changing scientific values.

## Current gates

- final raw/cache payload inventory is unavailable in Git;
- final code/data license is unresolved;
- final Kaggle owner/slug is unresolved;
- actual publication requires explicit user authorization.

See [DATA_CARD.md](DATA_CARD.md) for scope and limitations.
