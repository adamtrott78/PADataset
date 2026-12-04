# Frozen 16,384 feature-cache identity

These manifests bind the **derived DQNGuard feature-cache representation** used by the frozen experiment lineage. This representation is not raw RF data.

## Exact file geometry and size

The normal cache contains exactly **360 HDF5 files**:

| Protocol | PA1 parts | PA2 | PA3 | PA4 | PA8 | Total files | Exact bytes |
|---|---:|---:|---:|---:|---:|---:|---:|
| Wi-Fi | 40 | 20 | 20 | 20 | 20 | 120 | 26,141,750,532 |
| Bluetooth | 40 | 20 | 20 | 20 | 20 | 120 | 26,220,936,000 |
| Zigbee | 40 | 20 | 20 | 20 | 20 | 120 | 26,220,411,676 |
| **Total** | **120** | **60** | **60** | **60** | **60** | **360** | **78,583,098,208** |

## SHA-256 manifests

- `feature_cache_16384_wifi.sha256`
- `feature_cache_16384_bluetooth.sha256`
- `feature_cache_16384_zigbee.sha256`

Each line is:

```text
<sha256><two spaces><public-relative cache filename>
```

## Exact byte-size manifests

- `feature_cache_16384_wifi.sizes.tsv`
- `feature_cache_16384_bluetooth.sizes.tsv`
- `feature_cache_16384_zigbee.sizes.tsv`
- `feature_cache_16384_sizes_summary.json`

Each TSV row binds protocol, exact byte count, the frozen SHA-256, and filename. The three files contain exactly 120 rows apiece and agree with the corresponding checksum manifests.

## Representation boundary

The measured files are the normal cache generated for the frozen `L=16384` DQNGuard lineage.

The separate STFT-track derivative is not part of this release identity. The raw/model-ready OTA I/Q banks are also a separate future data tier and must not be conflated with this feature-cache derivative.

## Publication boundary

These manifests provide file identity and exact size metadata only. Final external hosting URLs, approved dataset licensing, and final release/version identifiers are added only at publication.
