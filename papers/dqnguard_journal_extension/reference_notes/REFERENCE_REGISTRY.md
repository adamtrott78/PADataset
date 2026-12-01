# DQNGuard journal exemplar registry

## Current core library

| Slug | Decision | Primary roles | Best use |
|---|---|---|---|
| inherited_searchlight | CARRY_FORWARD / CORE_MODEL | RF framing; pipeline; results narrative | Introduction, methodology organization, practical-result prose |
| inherited_stitching | CARRY_FORWARD / CORE_MODEL | visual hierarchy; OTA experiment exposition | Figures, methodology, experiment design |
| inherited_specforce | CARRY_FORWARD / SECTION_MODEL | component framing; claim boundaries | Introduction, discussion |
| inherited_hyperadv | CARRY_FORWARD / SECTION_MODEL | operating tradeoff; baseline-vs-proposed results | Results, tables |
| inherited_stealth_spectrum | CARRY_FORWARD / SECTION_MODEL | failure analysis; deployment assumption | Results, discussion |
| inherited_sensing_tradeoff | CARRY_FORWARD / SECTION_MODEL | constrained operating-point narration | Method/results |
| 2026_zhou_watching_watts | ANALYZED / CORE_MODEL | robustness study; failure regimes; long-form results; limitations | Overall journal arc, Results, Discussion |
| 2025_rffi_fewshot_open_set_iotj | ANALYZED / SECTION_MODEL | IoT-J RF open-set; venue/method density | Venue style, Methods, Experiments |
| 2024_dqn_open_set_iiot | ANALYZED / TECHNICAL-LINEAGE / SECTION_MODEL | DQN open-set; known-vs-unknown tradeoff; long-form method | Related work, comparator framing, operating-tradeoff exposition |
| 2025_unauthorized_broadcast_open_set | ANALYZED / CORE_MODEL | RF open-set anomaly; IoT-J results sequencing; claim boundaries; update-cost tradeoff | Venue style, Results architecture, hard-condition/generalization narrative, claim boundaries |
| 2026_gretel_spectrum_anomaly | ANALYZED / CORE_MODEL | RF robustness; low-SNR/ISR; calibration; error analysis; computational deployment | Results architecture, fixed-operating-point robustness, ablation/calibration, deployment-cost analysis |
| 2022_hades_iot_extended | ANALYZED / CORE_MODEL | conference-to-journal extension; long-form systems evaluation; attacker/deployment limitations | Introduction extension disclosure, journal-extension architecture, Discussion/limitations, deployment evaluation |

## Technical lineage retained separately

Foundational OSR/OOD/calibration, varMax, DQN-IDS, prior RF varMax, and multi-domain RF references remain under the MILCOM reference library. They should be cited/reused for technical accuracy as appropriate, but they do not automatically dictate journal composition.

## Analysis completion rule

A row is promoted from INGEST_NEXT to an analyzed decision only after:

1. exact PDF is preserved;
2. every page is rendered and visually inspected;
3. real Mathpix MMD is available and checked against PDF beginning/end/equations/captions;
4. an exemplar card records transfer and non-transfer rules;
5. extracted heuristics are synthesized into the journal-specific heuristic file.
