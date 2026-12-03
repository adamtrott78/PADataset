# DQNGuard paper reproducibility

This directory is the public entrypoint for regenerating manuscript-relevant figures and tables from the **already-frozen result summaries** tracked in Git.

This path is intentionally narrower than the full research framework. It does not require Workspace Control, Workspace Shell, Lambda runners, internal task capsules, RF hardware, model training, or private caches.

## Scope

The current deterministic renderers consume tracked CSV/JSON result files under:

`docs/experiments/multisurrogate_dqnguard/results/`

and write figure/table artifacts under:

- `papers/dqnguard_journal_extension/figures/`
- `papers/dqnguard_journal_extension/tables/`

The renderers validate expected row counts, target/surrogate identities, replication counts, and duplicate constraints before plotting.

## Minimal environment

The repository's manuscript CI uses:

- Python 3.11
- NumPy
- Pandas
- Matplotlib

Create an isolated environment from the repository root:

```bash
python3.11 -m venv .venv-repro
. .venv-repro/bin/activate
python -m pip install --upgrade pip
python -m pip install -r reproducibility/requirements-render.txt
```

On Windows PowerShell, activate with:

```powershell
.\.venv-repro\Scripts\Activate.ps1
```

## Reproduce figures

Run from the repository root:

```bash
python papers/dqnguard_journal_extension/figures/make_f01_dqnguard_allseed_ts_uf1.py
python papers/dqnguard_journal_extension/figures/make_f02_three_method_allseed_ts_uf1.py
python papers/dqnguard_journal_extension/figures/make_f03_overall_120_method_comparison.py
python papers/dqnguard_journal_extension/figures/make_f04_selector_progression.py
python papers/dqnguard_journal_extension/figures/make_f05_bc_gate_explanation.py
python papers/dqnguard_journal_extension/figures/make_f06_per_target_bc_gate.py
python papers/dqnguard_journal_extension/figures/make_f07_selector_regret_rank.py
python papers/dqnguard_journal_extension/figures/make_f08_seed_responsiveness_choice_grid.py
```

## Reproduce core tables

```bash
python papers/dqnguard_journal_extension/tables/make_core_tables.py
```

## Reproduce all paper assets with the existing manuscript Makefile

If GNU Make is available:

```bash
make -C papers/dqnguard_journal_extension/manuscript assets
```

This target runs the eight figure scripts and the core table generator. It does **not** train models.

## Expected frozen-input contracts

- the all-seed target-surrogate summary contains 60 rows: 20 directed cells × 3 methods;
- each cell aggregates 6 replications;
- the canonical directional table contains 120 target-surrogate-rep rows;
- the gate explanation contains 30 target×rep groups;
- the selector outcome table supplies the Rule A/B/C/gate/oracle reductions.

See [FROZEN_EVIDENCE.md](FROZEN_EVIDENCE.md) for exact source files and scientific caveats.

## Output location

The current generators write into the paper-production directories. A later release-validation stage will add an isolated clean-clone smoke wrapper and checksums for the exact public release candidate.

## No-training boundary

Do not run training, selector fitting, surrogate experiments, or target-aware tuning as part of paper-asset reproduction. The release task treats scientific evidence as frozen.
