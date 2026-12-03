# Dataset schema contract

This document defines the **release requirements** for the public payload. It does not claim that the final Kaggle archive has already been assembled.

Every released record/shard must be traceable through a manifest with enough metadata to interpret the sample without local-machine state.

## Required manifest fields

At minimum, the final manifest should provide:

| Field | Meaning |
|---|---|
| `record_id` | stable record identifier within the release |
| `protocol` | Wi-Fi, Bluetooth, or Zigbee |
| `pa_id` | internal PA identifier |
| `pa_name` | public name: Scan/Burst/Sustain/Hop/Replay |
| `source_type` | digital/synthetic-generation or OTA capture category as applicable |
| `snr_regime` | named SNR/noise regime when applicable |
| `shard_id` | source shard/tape identity |
| `window_id` | window identity within the source |
| `sample_rate_hz` | effective sample rate for the released sample |
| `num_samples` | sample/window length |
| `dtype` | numeric representation |
| `payload_path` | relative path inside the published archive |
| `sha256` | payload checksum |
| `split` | published split/partition role if assigned |
| `provenance_version` | release/source provenance identifier |

Optional fields may include capture hardware/profile, channel/frequency metadata, normalization/preprocessing state, and source-generation parameters where they can be published safely.

## Portability rules

- paths are archive-relative, never `/home/<user>/...` or another local absolute path;
- public names are included alongside internal IDs;
- a released sample does not require an ignored local cache to interpret;
- checksums bind manifests to payload bytes;
- scientific provenance can reference Git commit IDs without requiring internal task-control systems.

## Finalization requirement

The actual package inventory must be generated from the selected dataset payload and validated before this schema is declared final.
