# Security, privacy, and portability audit

Authority baseline: `ff8446b43bfa8a550845a9e3be24f9d2287a1a82`

This is a stage-1 repository-surface audit, not a claim that Git history has been exhaustively secret-scanned.

## Confirmed branch findings

### Local filesystem coupling

Hard-coded or example paths rooted at `/home/atrott/adamArchives/Adam/varMax/PADataset` or `~/adamArchives/...` occur in active and historical material, including:

- `README.md`
- `core/pa_setup_paths.m`
- `txrx/pa_setup_paths.m`
- `runValidate.m`
- training/evaluation/preprocessing shell scripts
- stage manifests
- many experiment JSON configs
- diagnostic provenance CSV/JSON files
- historical paper/reference manifests
- command-record scripts

Public active code and documentation should become repository-relative or use documented environment variables. Frozen provenance files may retain the original path when it is evidence, but the public docs must explain that such paths are historical and non-portable.

### Internal infrastructure

The release branch contains five workflows. Four are infrastructure-oriented:

- `.github/workflows/lambda-ci-cpu.yml`
- `.github/workflows/lambda-ci-gpu.yml`
- `.github/workflows/workspace-ci-v3-migration-canary-padataset-cpu-public-v1.yml`
- `.github/workflows/workspace-ci-v3-migration-canary-padataset-gpu-single-public-v1.yml`

These expose internal runner labels, home/service paths, and Workspace CI implementation details. The CPU/GPU workflows also use a runtime `$GH_TOKEN` variable. No token value was found, but these workflows are not needed by an external researcher and should be excluded from the curated public package.

The DQNGuard journal manuscript workflow is scientifically adjacent and should be reviewed separately rather than grouped automatically with infrastructure workflows.

### Secret-prefix scan

Branch-path-filtered GitHub code searches found no hits for:

- `OPENAI_API_KEY`
- literal `PASSWORD`
- `PRIVATE_KEY`
- `id_rsa`
- `ghp_`
- `github_pat_`
- `AKIA`
- a literal private-key header

`MATHPIX_OCR_API_KEY` appears only as an environment-variable name in paper tooling documentation. `Authorization: Bearer $GH_TOKEN` appears in internal workflows as a runtime variable, not a committed token value.

This is sufficient for stage-1 risk classification, but a final publication candidate still requires a clean-clone secret scanner over the exact release contents and, ideally, repository history where appropriate.

## Privacy / identity notes

The repository contains author names/emails inside papers and third-party reference conversions. Those are scholarly-source metadata rather than operational secrets, but only publication-necessary identity information should appear in the curated package.

## Third-party redistribution risk

`papers/milcom2026/reference_notes/` includes third-party PDFs and OCR/Mathpix derivatives. Their presence is useful historical research context but redistribution rights are not established by this task. Exclude them from the distributable release package unless rights are separately verified.

## Missing release metadata

No repository-level license or citation file is present. No portable dependency/environment manifest is present. These are publication blockers, not stage-1 blockers.

## Final-release checks required

Before publication:

1. scan the exact curated package for credential/token/private-key patterns;
2. scan for absolute user/home paths and private endpoints;
3. verify no Workspace Control/Workspace Shell/operator material is included;
4. verify external links and repository-relative links;
5. validate a clean clone in an isolated environment;
6. verify frozen result checksums before figure/table reproduction;
7. review third-party and dataset licensing;
8. record the exact release commit/tag and package checksum.
