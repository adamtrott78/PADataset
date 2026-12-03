# Frozen evidence contract

The public release must reproduce figures/tables from tracked evidence without changing scientific values.

## Canonical tracked sources

| File | Contract |
|---|---|
| `docs/experiments/multisurrogate_dqnguard/results/canonical_final_osr_120_v1.csv` | 120 directional target←surrogate×rep evaluations across DQNGuard, DQN-IDS-style, and VarMax metrics |
| `docs/experiments/multisurrogate_dqnguard/results/all_seed_l2o_cell_summary_v1.csv` | 60 rows: 20 directed target-surrogate cells × 3 methods, each aggregated over six reps |
| `docs/experiments/multisurrogate_dqnguard/results/final_method_comparison_v1.csv` | method/selector/oracle progression |
| `docs/experiments/multisurrogate_dqnguard/results/surrogate_all_bc_gate_crossfit_v1.csv` | 30 cross-fitted gate decisions |
| `docs/experiments/multisurrogate_dqnguard/results/surrogate_all_bc_gate_summary_v1.json` | frozen gate protocol/summary |
| `docs/experiments/multisurrogate_dqnguard/results/bc_gate_explanation_v1.csv` | Rule-B margin versus C-minus-B outcome |
| `docs/experiments/multisurrogate_dqnguard/results/selector_group_outcomes_v1.csv` | per-group selector choice, rank, regret, and oracle identity |

## Naming

Internal identifiers are translated only for presentation:

- PA1 → Scan
- PA2 → Burst
- PA3 → Sustain
- PA4 → Hop
- PA8 → Replay

Do not rewrite the source tables merely to replace IDs with display names.

## Replication contract

The robustness study uses six replication settings per directed cell:

- `p0t0`
- `p1t0`
- `p2t0`
- `p3t0`
- `p4t0`
- `p0t1`

A renderer must fail rather than silently omit a replication.

## Provenance caveat

The surviving final OTA/DQNGuard experiment chain uses pooled length **16,384**. Some later manuscript/figure wording reports **8,192** without a corresponding surviving rerun provenance chain. The release must preserve this discrepancy transparently; it must not relabel the 16,384 evidence chain to force agreement.

## Authority boundary

Generated plots are not the numerical authority. The tracked input tables and their upstream provenance are.

No public-release edit may change the values in these frozen result files except through a separately authorized scientific-correction process.
