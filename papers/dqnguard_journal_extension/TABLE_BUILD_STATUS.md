# Core table build status — v1

Status: **COMPLETE**

Generated from frozen tracked sources with no new experiments.

## T1 — all-120 method summary

Files:
- `tables/t01_all120_method_summary.csv`
- `tables/t01_all120_method_summary.tex`

Rows:
- DQNGuard
- DQN-IDS-style
- VarMax

Metrics:
- Unknown F1 mean ± SD
- known rejection mean ± SD
- OSR macro-F1 mean ± SD

## T2 — selector progression summary

Files:
- `tables/t02_selector_summary.csv`
- `tables/t02_selector_summary.tex`

Rows:
- random surrogate expectation
- Rule A
- Rule B
- Rule C
- frozen B/C gate
- retrospective B/C meta-oracle
- full four-surrogate oracle

The CSV additionally carries top-1/top-2 and regret fields where defined.

## T3 — frozen gate per target

Files:
- `tables/t03_gate_per_target.csv`
- `tables/t03_gate_per_target.tex`

Contains per-target six-rep U-F1/KR/OSR statistics, regret, rank counts, and B/C route counts.

## T4 — MILCOM reference vs journal evidence

File:
- `tables/t04_milcom_vs_journal_evidence.csv`

This table deliberately distinguishes three evidence partitions:
1. historical MILCOM fixed-Scan reference;
2. journal all-direction robustness study;
3. journal cross-fitted B/C gate.

It must not be converted into a naive head-to-head table that implies identical experimental partitions.

## Next step

The shared numerical package is complete.

Proceed to manuscript/presentation composition using:
- `papers/CONTEXT.md`
- `papers/milcom2026/` as historical source/material
- `PAPER_GROUND_TRUTH.md`
- `PAPER_EVIDENCE_MAP.md`
- `PAPER_PLAN.md`

Draft order:
1. journal Methodology additions: target-blind surrogate selection and B/C expert gate;
2. journal Experimental Design expansion: 20 directions × six reps, selectors, cross-fitting, uncertainty;
3. journal Results keyed to F1-F8 and T1-T4;
4. Discussion/limitations/Future Work;
5. adapt those same technical sections into MTH602 report and presentation;
6. revise Introduction/Related Work/Abstract only after the new result narrative is stable.
