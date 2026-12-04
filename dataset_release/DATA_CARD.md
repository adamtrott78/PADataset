# PADataset data card

Status: **draft for release preparation; not yet a published dataset**

## Summary

PADataset supports research on RF preliminary actions and open-world recognition. The research framework covers Wi-Fi, Bluetooth, and Zigbee workflows and uses the public action vocabulary Scan, Burst, Sustain, Hop, and Replay.

The **first staged public dataset unit** is the frozen DQNGuard feature-cache derivative at `L=16384`: 360 HDF5 files totaling exactly **78,583,098,208 bytes**. This representation is explicitly **not raw RF data**.

## Intended uses

- RF preliminary-action classification research;
- open-set/open-world recognition evaluation;
- robustness and surrogate-transfer analysis;
- reproducibility of DQNGuard-related experiments.

## Out-of-scope uses

This release is not a security decision system, not a complete cyber-attack labeling dataset, and not a guarantee that preliminary actions map one-to-one to final attack techniques.

## Modalities and release tiers

### First public unit: derived DQNGuard feature cache

The staged first unit contains HDF5 feature files with `Xfeat [N,8,16384]` float32 plus labels/provenance. The eight channels are I, Q, FFT real, FFT imaginary, DCT(I), DCT(Q), magnitude, and phase.

Exact identity is frozen by 360 SHA-256 values and exact byte sizes under `dataset_release/checksums/`.

### Planned second tier: raw/model-ready OTA I/Q banks

The intended RF-dataset representation preserves 400,000-sample OTA I/Q windows and sample-level provenance. Its authoritative payload backing is not currently exposed through the release evidence surface, so it is not part of the first publication unit and no raw payload size claim is made.

## Label vocabulary

| ID | Name |
|---|---|
| PA1 | Scan |
| PA2 | Burst |
| PA3 | Sustain |
| PA4 | Hop |
| PA8 | Replay |

Additional historical generator IDs are not automatically part of the public DQNGuard taxonomy.

## Collection and processing

Acquisition/preprocessing details are taken from tracked protocol, capture, banking, and cache code plus the final release manifest. Local historical filesystem paths are not part of the public data contract.

The retained OTA corpus uses 12.5 MS/s and 400,000-complex-sample raw windows before feature transformation.

## Dataset splits

The final published package must state which records belong to training/calibration/test or other evaluation partitions and preserve the target/surrogate leakage constraints used by the frozen experiments.

## Known limitations

- the first public unit is a derived model-ready feature representation, not raw RF;
- raw/model-ready OTA banks remain a separate future release tier pending authoritative backing;
- historical experiments contain machine-specific path provenance;
- scientific results are tied to specific frozen preprocessing/evaluation chains;
- the release does not claim coverage of all RF behaviors, environments, hardware, or unknown classes.

## Privacy and security

The intended public package must not contain credentials, private endpoints, home-directory paths, or unrelated operational infrastructure metadata. Final publication requires an exact-package secret/path scan.

## License

Pending rights-holder/institutional review. Code and dataset/content licensing may be separate.

## Citation

Final `CITATION.cff` remains a publication gate and will be added before release.
