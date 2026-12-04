# Public payload strategy

Status: staging design; **no external dataset has been published**.

## Publication decision

The first public dataset unit is the **derived DQNGuard feature-cache representation at L=16,384**.

This is a paper-reproducibility derivative, not raw RF data. The raw/model-ready OTA I/Q banks remain a planned second tier and are not required to block the first release unit while their authoritative storage backing is unavailable through the current read-only evidence surface.

## Tier 1 for first publication: DQNGuard feature cache

The frozen normal cache contains exactly 360 HDF5 files: 120 each for Wi-Fi, Bluetooth, and Zigbee. SHA-256 identity and exact byte sizes are frozen under `dataset_release/checksums/`.

| Protocol | Files | Exact bytes | Decimal GB | GiB |
|---|---:|---:|---:|---:|
| Wi-Fi | 120 | 26,141,750,532 | 26.142 | 24.346 |
| Bluetooth | 120 | 26,220,936,000 | 26.221 | 24.420 |
| Zigbee | 120 | 26,220,411,676 | 26.220 | 24.420 |
| **Total** | **360** | **78,583,098,208** | **78.583** | **73.186** |

The representation is `Xfeat [N,8,16384]` float32 plus labels/provenance. The eight channels are I/Q, FFT real/imaginary, DCT(I/Q), magnitude, and phase.

### Why this is the first release unit

- every one of the 360 files has a frozen SHA-256 identity;
- every file now has an exact byte size;
- it is the model-ready representation used by the surviving DQNGuard experiment lineage;
- its measured 78.58 GB total fits the current Kaggle 200 GB dataset ceiling;
- it can be staged beneath protocol directories so the 360 HDF5 files are not 360 top-level files;
- publication does not require pretending the derivative is raw RF data.

## Tier 2: raw/model-ready OTA I/Q banks

The intended RF-dataset representation remains MATLAB v7.3/HDF5-compatible banks with logical `X [N,2,400000]` single-precision I/Q plus `y`, `proto`, `window_id`, `shard_id`, `record_id`, and `source_id`.

Tracked preprocessing lineage expects these under:

`data/<protocol>/ota/ota_core_high_run01/`

Live read-only checks on 2026-12-04 found those directories absent from the mounted historical evidence surface for Wi-Fi, Bluetooth, and Zigbee. Therefore no raw-bank file identity, byte total, or public payload claim is made yet.

If raw publication is later required, first expose the authoritative bank backing read-only, then generate a separate exact inventory and partition it independently.

## Kaggle staging

Kaggle's official dataset documentation was re-checked on 2026-12-04 and states:

- 200 GB per dataset;
- maximum 50 top-level files;
- uploaded archives are uncompressed server-side and their directory structure is preserved.

The first release unit should therefore use a directory-oriented staging layout such as:

```text
feature-cache-16384/
  wifi/
    *.h5
  bluetooth/
    *.h5
  zigbee/
    *.h5
  FILES.csv
  FILES.summary.json
  DATA_CARD.md
  README.md
```

No final Kaggle upload is authorized by this staging decision.

## Final publication gates

Before external publication:

1. approve code and dataset/content licenses;
2. resolve Kaggle owner/slug;
3. stage the exact 360 payload files under the representation-specific layout;
4. generate and full-hash-validate the final `FILES.csv`;
5. rerun clean-clone, package, link/path, secret, and metadata validation;
6. obtain explicit user authorization for GitHub release/tag and Kaggle publication.
