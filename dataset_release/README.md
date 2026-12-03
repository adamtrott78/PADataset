# PADataset dataset-release surface

This directory stages the **public dataset package contract**. The complete RF payload is not tracked in Git, so GitHub and the large-data host have different responsibilities.

## GitHub will provide

- dataset purpose and scope;
- schema and field definitions;
- public PA terminology;
- acquisition/preprocessing documentation;
- immutable manifest/checksum metadata;
- loader/interpretation code needed by researchers;
- version/release identity;
- citation and license information once finalized.

## External dataset host will provide

The large RF payload intended for public download. Kaggle is the current planned publication surface, but no upload or external publication has been authorized yet.

## Current status

The release task is preparing the package and metadata only. Final payload selection, checksums, license, Kaggle slug/URL, and immutable release identifier must be validated before publication.

See:

- [DATA_CARD.md](DATA_CARD.md)
- [SCHEMA.md](SCHEMA.md)
- [kaggle/README.md](kaggle/README.md)
