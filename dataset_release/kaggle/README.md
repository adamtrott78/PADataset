# Kaggle staging

No Kaggle publication has been performed.

Kaggle's official dataset documentation was re-checked on 2026-12-04. It currently states a 200 GB per-dataset limit and a maximum of 50 top-level files; uploaded archives are uncompressed server-side while directory structure is preserved.

https://www.kaggle.com/docs/datasets#technical-specifications

## First publication unit

The selected first unit is the **DQNGuard feature-cache derivative at L=16,384**:

- 360 HDF5 files;
- exact total 78,583,098,208 bytes (78.583 decimal GB);
- 120 files per protocol;
- not raw RF data.

The staged layout should keep the payload under protocol directories rather than place 360 files at the dataset root:

```text
staging/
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
  dataset-metadata.json
```

## Prepared tooling and metadata

- `dataset-metadata.feature-cache.template.json`: representation-specific template; deliberately unresolved only for owner/slug and approved license.
- `dataset-metadata.template.json`: generic historical staging template.
- `validate_metadata.py`: fail-closed syntax/placeholder/resource-path validation.
- `../build_file_inventory.py`: exact byte/hash inventory.
- `../validate_file_inventory.py`: exact payload/inventory verification and size-ceiling check.
- `../checksums/feature_cache_16384_*.*`: frozen source identity and measured byte sizes.

## Raw OTA tier

Raw/model-ready OTA banks are a separate future publication unit. They are not silently substituted by the feature-cache derivative and do not block the first unit.

## Publication inputs still required

1. approved dataset/content license;
2. final Kaggle owner/dataset slug;
3. actual staging of the 360 HDF5 payload files under protocol directories;
4. final full-hash `FILES.csv` validation;
5. explicit user authorization to upload/publish.

The staging workflow never calls `kaggle datasets create` or `kaggle datasets version`.
