# Frozen 16,384 feature-cache checksums

These manifests bind the **derived DQNGuard feature-cache representation** used by the surviving final experiment lineage.

The cache was inspected through the already-authorized read-only PADataset evidence mount owned by the parent MTH602 task. The public-release task itself remains GitHub-owned; the shared Workspace Shell PADataset execution snapshot was **not** moved, because doing so would break the still-active MTH602 task bound to the frozen scientific source SHA.

## Exact file geometry

The normal 16,384 cache contains exactly **360 HDF5 files**:

| Protocol | PA1 parts | PA2 | PA3 | PA4 | PA8 | Total |
|---|---:|---:|---:|---:|---:|---:|
| Wi-Fi | 40 | 20 | 20 | 20 | 20 | 120 |
| Bluetooth | 40 | 20 | 20 | 20 | 20 | 120 |
| Zigbee | 40 | 20 | 20 | 20 | 20 | 120 |
| **Total** | **120** | **60** | **60** | **60** | **60** | **360** |

This matches the repository's expected cache geometry.

## Manifests

- `feature_cache_16384_wifi.sha256` — 120 files
- `feature_cache_16384_bluetooth.sha256` — 120 files
- `feature_cache_16384_zigbee.sha256` — 120 files

Each line is:

```text
<sha256><two spaces><public-relative cache filename>
```

No machine-local absolute path is recorded.

## Evidence boundary

Checksums were computed from the preserved read-only Lambda evidence tree while the clean Workspace Shell execution source remained pinned to PADataset `ff8446b43bfa8a550845a9e3be24f9d2287a1a82`.

The release branch may advance independently because these checksum files are publication metadata, not scientific-result mutations.

## What remains unresolved

These checksum manifests do **not** yet provide:

- exact byte sizes for the 360 files;
- the raw/model-ready OTA bank payload inventory;
- final external hosting URLs;
- final dataset license.

The feature-cache identity is now fixed; raw-bank publication remains a separate staging problem.
