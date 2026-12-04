# PADataset dataset-release surface

This directory stages the public dataset package contract. No external dataset has been published.

## Selected first public dataset unit

The first staged unit is the **derived DQNGuard feature cache at L=16,384**, not raw RF data.

Exact frozen identity:

- Wi-Fi: 120 HDF5 files, 26,141,750,532 bytes;
- Bluetooth: 120 HDF5 files, 26,220,936,000 bytes;
- Zigbee: 120 HDF5 files, 26,220,411,676 bytes;
- total: 360 files, 78,583,098,208 bytes.

Per-file SHA-256 and byte-size manifests are under [checksums/](checksums/).

The raw/model-ready OTA I/Q banks remain a separately planned second tier. Their expected tracked location is `data/<protocol>/ota/ota_core_high_run01/`, but that payload is not currently exposed through the mounted release evidence surface and is not claimed as part of the first unit.

See [PAYLOAD_STRATEGY.md](PAYLOAD_STRATEGY.md), [DATA_CARD.md](DATA_CARD.md), and [SCHEMA.md](SCHEMA.md).

## Build an exact staged-file inventory

From any staged publication-unit directory:

```bash
python dataset_release/build_file_inventory.py \
  --payload-root /path/to/staged/payload \
  --out /path/to/FILES.csv \
  --summary /path/to/FILES.summary.json
```

The output is deterministic and contains relative paths, byte sizes, and SHA-256 digests. The inventory outputs must be outside the payload root so they cannot inventory themselves.

## Validate an inventory

```bash
python dataset_release/validate_file_inventory.py \
  --payload-root /path/to/staged/payload \
  --inventory /path/to/FILES.csv
```

Final validation re-hashes every payload file and fails on missing/extra files, unsafe paths, size/hash mismatches, symlinks, duplicate paths, or a publication unit above the configured Kaggle size ceiling.

Use `--skip-hash` only for a fast structural preflight; it is not release evidence.

## Kaggle staging

The representation-specific feature-cache metadata template is [kaggle/dataset-metadata.feature-cache.template.json](kaggle/dataset-metadata.feature-cache.template.json). It deliberately remains non-publishable until owner/slug and approved dataset license are supplied.

No upload is performed by these tools.

## Current publication gates

- approved code license;
- approved dataset/content license;
- final `CITATION.cff`;
- final Kaggle owner/slug;
- staging of the actual 360 feature-cache files and full-hash final inventory;
- exact final clean-clone/package/link/path/secret/metadata validation;
- explicit user authorization for GitHub release/tag and Kaggle publication.
