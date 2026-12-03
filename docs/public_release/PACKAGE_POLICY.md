# Curated public-package policy

The final distributable package should be built from an explicit allowlist. Repository history and the distributable archive serve different purposes.

## Include by default

- public root README;
- `reproducibility/`;
- `dataset_release/`;
- frozen DQNGuard result CSV/JSON inputs required by public renderers;
- deterministic figure/table generators required by the reproduction contract;
- active source needed to interpret/reuse the released dataset;
- final dependency/environment files;
- final citation/license files;
- exact manifest/checksum/version metadata.

## Exclude by default

- Workspace/Lambda/operator workflows not required by external researchers;
- task capsules, handoff notes, operator command records;
- `legacy/` scratch/debug material unless a specific reproducibility dependency requires it;
- smoke/tiny-run manifests and incident reports;
- nonessential diagnostic PNG montages and notebook outputs;
- `.bak` files;
- local-machine-specific command records;
- third-party reference PDFs and OCR derivatives unless redistribution rights are verified;
- ignored caches, checkpoints, training outputs, raw local tapes, temporary files.

## Preserve, do not rewrite

Frozen scientific result inputs and provenance evidence remain preserved in Git even when excluded from the curated archive.

## Package validation

A release candidate is acceptable only when:

- the allowlist resolves to expected files only;
- every included file has a recorded SHA-256;
- no absolute user path/private endpoint/secret is present in the package;
- all relative links resolve;
- clean-clone paper-asset reproduction passes;
- dataset manifest paths/checksums resolve against the staged payload;
- license/citation metadata is present and approved.
