# 02 — Candidate TDSC Exemplar Shortlist

Status: **TECHNICAL CORE FROZEN — six complete exemplars cover roles A–F**

The six-paper technical core has passed full-source and page-by-page visual verification. Supplemental candidates remain available only if later synthesis exposes a named uncovered composition gap.

---

# Candidate A — Perception-Aware Attack Against Music Copyright Detection: Impacts and Defenses

TDSC:
- 2025
- DOI: 10.1109/TDSC.2024.3522849
- pages 2959–2977

Why it is valuable:
- signal-processing security problem;
- attack + defense structure;
- article metadata explicitly references a conference version;
- long-form TDSC treatment (~19 pages in published pagination);
- likely best candidate for Role A (conference→TDSC extension);
- useful for studying how signal-level behavior is elevated to a security contribution.

Primary role:
**A — conference extension**

Secondary:
C — signal/security framing.

---

# Candidate B — CARD: Robustness-Preserving Transfer Learning for Network Intrusion Detection via Contrastive Adversarial Representation Distillation

TDSC:
- 2025
- DOI: 10.1109/TDSC.2025.3562600
- pages 5134–5151

Why it is valuable:
- robustness and transfer are explicit scientific objectives;
- network intrusion detection;
- modern ML security system;
- useful for studying how TDSC distinguishes accuracy from robustness and practical deployment constraints.

Primary role:
**B — robustness / transfer**

Secondary:
E — intrusion detection.

---

# Candidate C — IS-WARS: Intelligent and Stealthy Adversarial Attack to Wi-Fi-Based Human Activity Recognition Systems

TDSC:
- 2022
- DOI: 10.1109/TDSC.2021.3110480
- vol. 19 no. 6

Why it is valuable:
- Wi-Fi / physical-signal security;
- explicit adversarial/security threat rather than generic sensing;
- balances wireless signal mechanics, attack constraints, stealth, and system consequences;
- unusually close to DQNGuard's RF domain while remaining a security article.

Primary role:
**C — RF / wireless / physical-signal security**

Secondary:
D — threat/mechanism framing.

---

# Candidate D — Air-Gap Electromagnetic Covert Channel

TDSC:
- 2024
- DOI: 10.1109/TDSC.2023.3300035
- pages 2127–2144

Why it is valuable:
- electromagnetic phenomenon directly connected to a cybersecurity attack;
- attack model + signal generation/modulation + implementation + evaluation + countermeasures;
- 18-page archival treatment;
- strong example of turning RF/EM measurements into a systems-security argument.

Primary role:
**C — RF / electromagnetic security**

Secondary:
D — system-security mechanism/evaluation.

Note:
If IS-WARS and Air-Gap provide redundant heuristics after full reading, retain only the stronger one in the core six and keep the other as a supplemental exemplar.

---

# Candidate E — Toward Secure Live Enclave Introspection

TDSC:
- 2026
- DOI: 10.1109/TDSC.2026.3720276
- pages 12196–12213

Why it is valuable:
- very recent TDSC system-security article;
- clear system view, trust assumptions, threat/security arguments, prototype implementation, and overhead evaluation;
- useful as a model for what TDSC expects from a mechanism paper beyond ML benchmark performance.

Primary role:
**D — security mechanism / system design**

---

# Candidate F — RearView: Secure Two-Stage Malicious Traffic Identification With Dynamic Relationship Awareness

TDSC:
- 2026
- DOI: 10.1109/TDSC.2026.3720570
- pages 12165–12180

Why it is valuable:
- modern two-stage malicious-traffic detector;
- explicitly balances detection quality with latency/memory/practicality;
- evaluates four benchmark datasets plus a custom dataset;
- reports F1, false positives, false negatives, latency, mimicry resistance, and data-pollution robustness.

Primary role:
**E — intrusion/anomaly detection**

Secondary:
B — robustness.

---

# Candidate G — KARMA: Lightweight Anomaly Detection for Industrial Control Systems via Knowledge Distillation

TDSC:
- 2026
- pages 12153–12164

Why it is valuable:
- recent security anomaly-detection article;
- published length is close to the nominal 12-page transaction baseline;
- potentially excellent Role F exemplar for compact TDSC composition.

Primary role:
**F — compact/page-efficient TDSC article**

Secondary:
E — anomaly detection.

---

# Candidate H — Anomaly Detection in Event-Triggered Traffic Time Series via Similarity Learning

TDSC:
- 2025
- DOI: 10.1109/TDSC.2024.3418906
- pages 888–902

Why it is valuable:
- anomaly detection and IoT/security;
- representation learning;
- qualitative + quantitative evaluation;
- explicit focus on explainable/visualized similarity.

Possible role:
E or F if KARMA/RearView proves less useful compositionally.

---

# Frozen six-paper technical core

1. **Perception-Aware Attack...** — Role A conference-extension model
2. **CARD** — Role B robustness/transfer model
3. **IS-WARS** — Role C RF/wireless security model
4. **Toward Secure Live Enclave Introspection / SMILE lineage** — Role D system-security mechanism + extension model
5. **RearView** — Role E modern intrusion/anomaly-detection model
6. **KARMA** — Role F compact/page-efficient TDSC model

All six have complete durable exemplar cards with exact-source provenance and page-by-page visual audits.

Supplemental only:
- Air-Gap Electromagnetic Covert Channel
- Anomaly Detection in Event-Triggered Traffic Time Series...

**Stop rule is active:** do not analyze another technical exemplar unless the completed synthesis in `08_TDSC_TECHNICAL_HEURISTICS.md` or later methodology work identifies a concrete uncovered gap.
