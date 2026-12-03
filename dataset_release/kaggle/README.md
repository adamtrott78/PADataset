# Kaggle staging

No Kaggle publication has been performed.

Kaggle currently documents a 200 GB per-dataset limit and a maximum of 50 top-level files; archives are uncompressed server-side. Re-check the service limits at publication time:

https://www.kaggle.com/docs/datasets#technical-specifications

The current metadata format is documented by the official Kaggle CLI project:

https://github.com/Kaggle/kaggle-cli/blob/main/docs/datasets_metadata.md

## Prepared tooling

- `dataset-metadata.template.json`: deliberately unresolved template; it must not pass publication validation.
- `validate_metadata.py`: fail-closed syntax/placeholder/resource-path validation.
- `../build_file_inventory.py`: exact byte/hash inventory.
- `../validate_file_inventory.py`: exact payload/inventory verification and size ceiling check.

## Planned publication units

See [../PAYLOAD_STRATEGY.md](../PAYLOAD_STRATEGY.md). Raw OTA I/Q and derived feature caches are distinct representations and should be labeled as such.

## Publication inputs still required

1. actual selected payload bytes;
2. exact file inventory and SHA-256 checksums;
3. approved dataset license;
4. final owner/dataset slug;
5. final description/version notes;
6. explicit user authorization to upload/publish.

The staging workflow never calls `kaggle datasets create` or `kaggle datasets version`.
