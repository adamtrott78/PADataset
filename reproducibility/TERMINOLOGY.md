# Public terminology

| Internal term | Public-facing term / explanation |
|---|---|
| PA | preliminary action / precursor RF behavior |
| PA1 | Scan |
| PA2 | Burst |
| PA3 | Sustain |
| PA4 | Hop |
| PA8 | Replay |
| target | held-out unknown class being evaluated |
| surrogate | available class used as surrogate-open calibration evidence |
| U-F1 / Unknown F1 | F1 score for rejection/detection of the held-out unknown class |
| KR | known rejection rate |
| OSR macro-F1 | macro-F1 over the open-set recognition output classes |
| DQN-IDS-style | RF-adapted comparator based on the DQN-IDS line of work; not the same PyTorch backbone as DQNGuard |
| B/C gate | frozen selector that routes between Rule B and Rule C using Rule-B top-1 vs top-2 margin |

Internal task-control terms, runner names, Workspace Control state, and operator authority concepts are not part of the scientific public interface.
