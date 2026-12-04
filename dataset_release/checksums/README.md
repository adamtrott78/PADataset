# Frozen 16,384 feature-cache identity

These manifests bind the **derived DQNGuard feature-cache representation** used by the surviving final experiment lineage. This representation is not raw RF data.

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

Each TSV row binds protocol, exact byte count, the already-frozen SHA-256, and filename.

The size inventory was generated read-only through task-authorized Workspace Shell execution. Validation receipts:

- Wi-Fi: `job-48f53f90-e1be-4e9c-84a2-e5f8a57d767b`
- Bluetooth: `job-6b684cc6-5a9d-4f78-a46e-ce282fb8864a`
- Zigbee: `job-c59492d4-d16f-4598-9473-6ada8860bb51`

All three executions returned 120 rows, exit code 0, clean source, and SHA-256 values matching the committed checksum manifests.

## Evidence boundary

The measured files are the normal cache under:

`_feature_cache_nvme/len16384/norm/ota__ota_core_high_run01__high_run01`

The separate `norm_stfttracks64_v1` derivative is not part of this release identity.

## What remains unresolved

- raw/model-ready OTA bank publication is a separate second-tier problem;
- final external hosting URLs are not assigned;
- code/data licensing and final citation metadata are unresolved;
- final staged payload still requires full-hash publication-unit validation before upload.
