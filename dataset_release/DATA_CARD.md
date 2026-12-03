# PADataset data card

Status: **draft for release preparation; not yet a published dataset**

## Summary

PADataset supports research on RF preliminary actions and open-world recognition. The research framework covers Wi-Fi, Bluetooth, and Zigbee workflows and uses the public action vocabulary Scan, Burst, Sustain, Hop, and Replay.

## Intended uses

- RF preliminary-action classification research;
- open-set/open-world recognition evaluation;
- robustness and surrogate-transfer analysis;
- reproducibility of DQNGuard-related experiments.

## Out-of-scope uses

This release is not a security decision system, not a complete cyber-attack labeling dataset, and not a guarantee that preliminary actions map one-to-one to final attack techniques.

## Modalities

The repository contains generation/acquisition/preprocessing code for deterministic/digital and over-the-air RF workflows. The exact payload selected for the public dataset host will be enumerated in the final manifest rather than inferred from historical repository paths.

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

Authoritative acquisition/preprocessing details will be taken from the tracked protocol, capture, banking, and cache code plus the final release manifest. Local historical filesystem paths are not part of the public data contract.

## Dataset splits

The final published package must state which records belong to training/calibration/test or other evaluation partitions and must preserve target/surrogate leakage constraints used by the frozen experiments.

## Known limitations

- the repository does not currently track the full large RF payload;
- historical experiments contain machine-specific path provenance;
- scientific results are tied to specific frozen preprocessing/evaluation chains;
- the release does not claim coverage of all RF behaviors, environments, hardware, or unknown classes.

## Privacy and security

The intended RF dataset package should not contain credentials, private endpoints, operator authority records, home-directory paths, or unrelated internal infrastructure data. Final publication requires an exact-package secret/path scan.

## License

Pending rights-holder/institutional review. Code and dataset licensing may be separate.

## Citation

Final archival citation metadata will be added before publication.
