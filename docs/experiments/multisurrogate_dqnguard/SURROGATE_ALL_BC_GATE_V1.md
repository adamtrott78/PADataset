# Surrogate-All B/C Margin Gate v1

**Status: FROZEN — MTH602 stop rule met.**

## Frozen gate

For each target×rep group, compute Rule B (`confidence_geometry_score`) for all four eligible surrogate candidates and define:

`B_margin = RuleB_top1 - RuleB_top2`

Rule B and Rule C each nominate one surrogate. The meta-gate is:

- `TRUST_RULE_C` when `B_margin >= threshold`;
- otherwise `TRUST_RULE_B`.

Outer leave-one-target-out thresholds:

| Held-out target | threshold |
|---|---:|
| PA1 | 43.119873 |
| PA2 | 39.370673 |
| PA3 | 39.370673 |
| PA4 | 39.370673 |
| PA8 | 37.094547 |

Final refit threshold: **39.37067277177854**. It reproduces the same 30 decisions as the cross-fitted thresholds.

## Cross-fitted result

| Metric | Frozen gate |
|---|---:|
| Expert choice | **24/30 (80.0%)** |
| Disagreement-only choice | **22/28 (78.6%)** |
| U-F1 | **0.9104 ± 0.1093** |
| U-F1 95% CI | **[0.8696, 0.9512]** |
| KR | **0.05617 ± 0.00605** |
| KR 95% CI | **[0.05391, 0.05842]** |
| OSR macro-F1 | **0.9039 ± 0.0718** |
| Top-1 surrogate | **18/30** |
| Top-2 surrogate | **24/30** |
| Mean / median / worst U-F1 regret | **0.0314 / 0 / 0.2947** |

Paired U-F1 gains:

- vs Rule B: **+0.05696**, 95% CI **[+0.01934,+0.09458]**
- vs Rule C: **+0.08189**, 95% CI **[+0.00660,+0.15719]**
- vs random/all-surrogate expectation: **+0.21287**, 95% CI **[+0.14367,+0.28207]**

The gate closes **87.14%** of the full four-surrogate oracle gap from random and leaves only **0.01744 U-F1** to the retrospective B/C meta-oracle.

## Tail suppression

Rule C loses to Rule B by at least 0.10 U-F1 in 7 groups. The gate demotes C in **7/7**.

PA2 is `TRUST_RULE_B` on **6/6** reps, eliminating the full Rule-C PA2 catastrophic tail, including p0t1 (C−B = **−0.6690**). PA4 p0t1 (C−B = **−0.5844**) is also correctly demoted.

The residual worst miss is PA4 p1t0, where the gate trusts B and C would improve U-F1 by **0.2947**.

## Stop decision

The predeclared MTH602 stop condition is met: U-F1 approximately >=0.90, KR <=0.06, and catastrophic Rule-C failures are materially suppressed.

**Do not run the shallow tree, logistic gate, direct four-way surrogate-all selector, or generated/synthetic-surrogate experiments for MTH602. Proceed to final-project closeout.**

## Provenance

- PADataset execution SHA: `befe383fd67c8bca8d8ce370344b33c7e13cd52f`
- final non-p0t0 geometry Actions head: `7cfe0ab61cc16785f4d267273b48a63361c595dd`
- candidate-direction inventory: 120
- selector decision groups: 30
- target outcomes are evaluation/tuning labels on training targets only; no target outcomes are inference features.
