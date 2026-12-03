# DQNGuard paper reproducibility

This directory is the public entrypoint for regenerating manuscript-relevant figures and tables from the **already-frozen result summaries** tracked in Git.

The preferred wrapper copies the exact bound inputs and generators into a temporary minimal tree, runs them there, and writes outputs to a separate directory. It does not modify manuscript-production files, train models, or require internal orchestration infrastructure.

## Minimal environment

The repository's manuscript CI uses Python 3.11 with NumPy, Pandas, and Matplotlib.

```bash
python3.11 -m venv .venv-repro
. .venv-repro/bin/activate
python -m pip install --upgrade pip
python -m pip install -r reproducibility/requirements-render.txt
```

On Windows PowerShell:

```powershell
py -3.11 -m venv .venv-repro
.\.venv-repro\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r reproducibility/requirements-render.txt
```

## Verify frozen source bindings only

This uses only Python's standard library and checks Git-blob identities recorded in [frozen_sources.json](frozen_sources.json):

```bash
python reproducibility/reproduce_paper_assets.py --verify-only
```

## Reproduce all frozen paper assets

```bash
python reproducibility/reproduce_paper_assets.py --outdir reproducibility/out
```

The wrapper:

1. verifies the seven frozen result sources and nine generator scripts against exact Git-blob identities;
2. records SHA-256 for every verified source/generator;
3. copies only those files into a temporary minimal tree;
4. runs the eight figure generators and core table generator there;
5. copies generated figures/tables into the requested output directory;
6. writes `REPRODUCTION_MANIFEST.json` with environment versions, commands, input/generator bindings, and SHA-256 for every generated file.

The default `reproducibility/out/` directory is ignored by Git.

## Frozen evidence contract

See [FROZEN_EVIDENCE.md](FROZEN_EVIDENCE.md) for the canonical source files, six-rep contract, terminology, and the documented 16,384-vs-8,192 provenance caveat.

## Direct renderer commands

The underlying scientific renderers remain unchanged and can still be run directly from the repository root. They write into the manuscript-production directories:

```bash
python papers/dqnguard_journal_extension/figures/make_f01_dqnguard_allseed_ts_uf1.py
python papers/dqnguard_journal_extension/figures/make_f02_three_method_allseed_ts_uf1.py
python papers/dqnguard_journal_extension/figures/make_f03_overall_120_method_comparison.py
python papers/dqnguard_journal_extension/figures/make_f04_selector_progression.py
python papers/dqnguard_journal_extension/figures/make_f05_bc_gate_explanation.py
python papers/dqnguard_journal_extension/figures/make_f06_per_target_bc_gate.py
python papers/dqnguard_journal_extension/figures/make_f07_selector_regret_rank.py
python papers/dqnguard_journal_extension/figures/make_f08_seed_responsiveness_choice_grid.py
python papers/dqnguard_journal_extension/tables/make_core_tables.py
```

## No-training boundary

Paper-asset reproduction is a deterministic reduction/rendering step over frozen evidence. Do not run training, selector fitting, surrogate experiments, or target-aware tuning as part of this workflow.
