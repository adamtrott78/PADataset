# Public payload strategy

Status: staging design; **no external dataset has been published**.

## Scientific representations

The repository describes two distinct publishable representations. They must not be conflated.

### Raw/model-ready OTA I/Q banks

The bank builder writes MATLAB v7.3 files with:

- `X [N,2,W]` single-precision real/imaginary I/Q, with `W=400000` for the retained OTA corpus;
- `y`, `proto`;
- `window_id`, `shard_id`, `record_id`, `source_id`.

This is the preferred representation when the release is described as the RF dataset itself because it preserves the 400,000-sample OTA windows and sample-level provenance without requiring raw SDR tapes.

### Derived experiment feature caches

The experiment preprocessing chain produces `Xfeat [N,8,L]` float32 with `L=16384` for the surviving final DQNGuard lineage. The eight channels are I/Q, FFT real/imaginary, DCT(I/Q), magnitude, and phase transforms.

This representation is appropriate as a **paper-reproducibility derivative**, not as a silent replacement for raw RF data.

## Planning-size estimate

The paper records a generation target of 10,000 windows for each of five PA classes across three protocols: 150,000 planned windows.

Using the documented representations:

- raw OTA I/Q: `150000 × 400000 × 2 × 4` bytes ≈ **480 GB** uncompressed;
- raw OTA I/Q per protocol at the planning target: ≈ **160 GB**;
- 16,384-length eight-channel feature cache: `150000 × 8 × 16384 × 4` bytes ≈ **78.6 GB** before HDF5/metadata overhead.

These are planning estimates, not claims about the final captured/balanced payload. Capture loss, retained records, HDF5 overhead, and final selection must be measured from the actual payload inventory.

## Kaggle constraint

Kaggle's current dataset documentation states a **200 GB per-dataset limit** and a maximum of 50 top-level files. It also states that uploaded archives are uncompressed server-side, so archive compression does not evade the dataset-size limit.

Source checked 2026-12-02:

- https://www.kaggle.com/docs/datasets#technical-specifications
- https://github.com/Kaggle/kaggle-cli/blob/main/docs/datasets_metadata.md

Re-check these platform limits immediately before publication.

## Recommended staging architecture

Prepare both tiers independently:

1. **Reproducibility derivative:** the exact 16,384 feature-cache files used by the frozen experiment lineage, plus labels/provenance, file inventory, checksums, and source Git bindings. At planning scale this plausibly fits one current Kaggle dataset.
2. **Raw OTA RF data:** model-ready I/Q banks, partitioned by protocol or smaller publication unit as required by the measured uncompressed inventory. At the planning target, one all-protocol raw dataset would exceed the current Kaggle limit, while each protocol is approximately 160 GB before overhead.

The public GitHub repository should index every published data unit and state which representation each one contains.

## What not to publish as the primary dataset

Do not use TX tapes, local caches with absolute-path-only provenance, Workspace/operator files, or raw internal runtime artifacts as the reader-facing dataset package.

TX/RX tapes and resplice intermediates may remain archival provenance, but they are not required for the primary public dataset if the released I/Q bank files retain window/shard/source identities.

## Decision boundary

No final payload identity is asserted until the selected data surface is authoritatively enumerated. The release tools therefore build and validate inventories from actual bytes rather than pre-populating fictional manifest rows.
