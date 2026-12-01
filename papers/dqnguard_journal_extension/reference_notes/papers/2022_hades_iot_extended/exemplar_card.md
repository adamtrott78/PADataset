# Exemplar Card — HADES-IoT: A Practical and Effective Host-Based Anomaly Detection System for IoT Devices (Extended Version)

## Identity

**Authors:** Dominik Breitenbacher, Ivan Homoliak, Yan Lin Aung, Yuval Elovici, Nils Ole Tippenhauer  
**Venue:** IEEE Internet of Things Journal  
**Year:** 2022  
**Volume / issue:** 9(12)  
**Pages:** 9640–9658  
**DOI:** 10.1109/JIOT.2021.3135789  
**Analyzed version:** published IEEE Xplore PDF  
**Rendered length:** 19 pages  
**PDF SHA-256:** 7b9573e8c1fba4f7a67061a36c1721056330714e688d3f4ee0552b805c6aa65d  
**Mathpix MD SHA-256:** a56f2473fbcf4630b90b4c6ac4e03ee4012ac641e13be055d584a9729be3e3ac

Three-view verification details: manifest_verified.json.

## Decision

**ANALYZED / CORE_MODEL**

Primary roles:

- CONFERENCE_EXTENSION_MODEL
- JOURNAL_EXTENSION_STRUCTURE_MODEL
- LONG_FORM_SYSTEM_EVALUATION_MODEL
- DISCUSSION_LIMITATIONS_MODEL
- ATTACKER_MODEL / CLAIM_BOUNDARY_MODEL
- DEPLOYMENT_EVALUATION_MODEL
- PAGE_BUDGET_NEGATIVE_MODEL

HADES-IoT is the strongest direct conference-to-journal extension exemplar in the current DQNGuard library.

Its main value is not its anomaly-detection method. It is the way the journal paper explicitly distinguishes the preliminary conference contribution from the archival extensions, then spends the additional pages answering deployability, usability, attacker-model, operational-cost, and limitation questions that the short paper could not fully address.

## Why this paper is in the library

This paper fills four communication gaps.

1. **Conference-to-journal disclosure:** the Introduction separately lists the original HADES-IoT contributions and seven extensions beyond the preliminary AsiaCCS paper.
2. **Long-form system evaluation:** the evaluation moves from deployment compatibility to profiling sufficiency, real-malware attack prevention, and CPU/memory overhead.
3. **Discussion/limitations:** a full Discussion section examines firmware updates, scope beyond IoT, attacks the system does not fully stop, and practical future extensions.
4. **Claim boundaries:** the paper repeatedly distinguishes what is implemented, what is assumed, what is out of scope, and what is left for future work.

For DQNGuard, this is the clearest model for proving that the journal extension is a new archival question rather than the MILCOM paper with more rows.

## Verified source / completeness

The uploaded PDF and Mathpix pair exactly match the frozen fingerprints in reference_notes/REMAINING_EXEMPLAR_SOURCE_MANIFEST.md.

- PDF: 19 pages, US Letter, IEEE Xplore published version.
- PDF metadata DOI: 10.1109/JIOT.2021.3135789.
- All 19 pages rendered at 200 DPI and visually inspected at readable scale.
- Contact sheet created and used for page-order / pacing orientation.
- Mathpix begins with the exact title, authors, abstract, DOI, and Introduction.
- Mathpix ends with reference [68] and all five author biographies.
- 7 figure captions present and visually matched to the PDF.
- 5 table captions present and visually matched to the PDF.
- No numbered equation sequence is used; key inline/display cryptographic expressions in Section VI were cross-checked against the PDF.
- Major section/subsection headings match the published layout.

## Verified page / section architecture

Approximate published-PDF flow:

- **p. 1–2:** Introduction.
  - problem framing;
  - core contributions;
  - explicit seven-item journal-extension list;
  - article organization.
- **p. 2–5:** Related Work and explicit comparison with HADES-IoT.
  - p. 3 is dominated by a full-page comparison table.
- **p. 5–6:** Problem Statement.
  - attacker model;
  - six defense requirements;
  - design-option analysis.
- **p. 7–8:** Background and Preliminaries.
  - system calls;
  - process spawning;
  - loadable kernel modules.
- **p. 8–10:** Proposed Approach.
  - deployment/profiling;
  - interception/detection;
  - whitelist design;
  - tamper resistance;
  - user-facing extensions.
- **p. 11–12:** Detailed remote-control/authentication extension.
  - Lamport one-time signatures;
  - Merkle signature scheme;
  - firmware-update workflow.
- **p. 12–15:** Evaluation.
  - precompilation/deployability;
  - profiling duration;
  - real-malware prevention;
  - CPU/memory/storage overhead.
- **p. 15–17:** Discussion.
  - firmware-update burden;
  - white-list repair;
  - non-IoT/PC deployment;
  - unhandled attack classes;
  - physical-access scope;
  - practical extensions.
- **p. 17:** Conclusion + start of references.
- **p. 18–19:** References and author biographies.

Approximate information-budget share:

- Introduction: ~1.7 pages.
- Related Work: ~3 pages.
- Problem Statement / requirements: ~1.5 pages.
- Background / preliminaries: ~1.5 pages.
- Proposed Approach + remote-control extension: ~4 pages.
- Evaluation: ~3.2 pages.
- Discussion: ~2.3 pages.
- Conclusion: ~0.5 page.
- References / biographies: ~2 pages.

### DQNGuard transfer

The important lesson is not to copy the 19-page budget.

Our MTH602 working target is approximately 10–12 IEEE-style pages. The transfer is structural:

- disclose the prior conference paper;
- state the new journal questions explicitly;
- spend new space on new evidence and new claim boundaries;
- compress inherited machinery aggressively;
- reserve real space for Discussion.

## Page-1 framing analysis

Page 1 starts from a practical systems constraint rather than an abstract detection problem.

The argument is:

1. low-cost IoT devices are vulnerable and often under-maintained;
2. conventional protection can be too expensive for their hardware;
3. IoT behavior is unusually stable compared with general-purpose PCs;
4. this stability makes host-based anomaly detection plausible;
5. HADES-IoT is positioned as a lightweight last line of defense.

The abstract already exposes the full claim stack:

- proactive prevention;
- tamper resistance;
- broad Linux-IoT applicability;
- low resource demand;
- seven-device evaluation;
- named malware.

### DQNGuard transfer

DQNGuard should similarly make the operational failure visible before the selector machinery:

- MILCOM established strong fixed-surrogate feasibility;
- the unresolved problem is that surrogate identity can radically change transfer;
- the journal contribution is robustness characterization and target-blind selection under a controlled known-rejection operating point.

## Explicit conference-to-journal extension pattern

This is the paper's highest-value feature.

The Introduction first lists four core HADES-IoT contributions.

Then it introduces a distinct paragraph:

**Extensions: In addition to the work described in our preliminary paper introducing HADES-IoT [26], we extend our work as follows.**

It then lists seven extension items covering:

- additional preliminaries;
- deployment/precompilation analysis;
- reporting;
- honeypot/signature-generation discussion;
- remote control;
- authenticated firmware/deployment use cases;
- signal monitoring.

The preliminary paper is explicitly cited as the 2019 AsiaCCS HADES-IoT paper, pp. 479–484.

### Strong transfer — highest priority

The DQNGuard journal Introduction should include a similarly explicit extension boundary, likely after the main contribution summary.

Possible structure:

**Prior conference result.** MILCOM established fixed-surrogate DQNGuard feasibility.

**This journal extension asks a different archival question:** how robust is that result to target/surrogate/replication choice, and can target-blind selection recover strong behavior without target leakage or excessive known rejection?

Then list the journal additions:

1. complete 20-direction × six-rep transfer characterization;
2. DQNGuard / RF-adapted DQN-IDS-style / VarMax comparison under the expanded evidence partition;
3. target-blind Rules A/B/C analysis;
4. leakage-safe B/C expert gate with outer leave-one-target-out threshold fitting;
5. tail-risk / catastrophic-failure analysis with KR kept visible;
6. explicit residual-failure, claim-boundary, and reproducibility discussion.

The exact wording should be written later from the frozen evidence map, but the structural lesson is strong.

## Related Work / comparison pattern

Related Work is long and taxonomy-driven.

It groups approaches by:

- anomaly based;
- classification based;
- misuse based.

Table I compares systems across:

- detection principle;
- technique;
- data source;
- OS;
- devices;
- device count;
- best TPR/FPR;
- need for an external detection device.

The section then includes an explicit **Comparison With HADES-IoT** subsection focused on differentiating properties such as autonomous operation, dependency burden, and proactive prevention.

### Transfer

A capability-oriented table can be useful when the comparison axes are truly load-bearing.

For DQNGuard, however, the current 10–12-page target likely cannot afford a full-page Related Work table. A compact prose synthesis or small table should be used only if it materially reduces ambiguity among:

- prior fixed-surrogate DQNGuard;
- VarMax;
- RF-adapted DQN-IDS-style;
- general OSR/OOD/calibration work;
- target-blind surrogate/model-selection work.

## Problem statement before implementation

Before describing HADES-IoT internals, the paper states:

- attacker model;
- assumptions;
- six defense requirements;
- resource/scheduler constraints;
- competing implementation options;
- why LKM interception is selected.

This is a strong systems-paper pattern:

**requirements -> design constraints -> rejected options -> chosen mechanism.**

### DQNGuard transfer

The analogous selector/gate section should state before equations:

- selection-time information available;
- held-out target information forbidden;
- known-rejection operating constraint;
- why one fixed surrogate is insufficient;
- why B and C represent complementary target-blind evidence;
- why the gate needs outer target-held-out threshold fitting.

## Method exposition analysis

The paper is prose/diagram driven rather than equation driven.

Reader order is:

1. system-call mechanics;
2. process spawning;
3. LKM deployment;
4. HADES deployment/profiling;
5. interception flow;
6. white-list design;
7. tamper-resistance cases;
8. usability extensions;
9. authenticated remote control / firmware update.

Figures appear exactly when the control flow becomes difficult to hold mentally.

There are no numbered equations. Section VI introduces only the cryptographic relations needed to explain key/signature sizes and verification cost.

### Transfer

Do not force equations where a decision-flow diagram and precise prose are clearer.

For DQNGuard, formalism is warranted for:

- selector scores;
- B-margin;
- gate decision;
- cross-fitting protocol.

The inherited DQN backbone does not need to be mathematically re-derived.

## Figure / table inventory and rhetorical job

### Figures

1. **Fig. 1 — system-call execution flow:** background control flow needed to understand interception.
2. **Fig. 2 — process-spawn example:** concrete fork/clone/execve sequence.
3. **Fig. 3 — HADES deployment:** profiling phase versus protection phase.
4. **Fig. 4 — execve with HADES interception:** core decision path and whitelist check.
5. **Fig. 5 — authenticated deployment:** user-deployed versus manufacturer-deployed Merkle-signature setup.
6. **Fig. 6 — firmware update procedure:** authenticated disable/update/reprofile/reenable sequence.
7. **Fig. 7 — resource utilization:** CPU, memory, and storage cost across devices.

### Tables

1. **Table I — related-work comparison:** capability taxonomy and positioning.
2. **Table II — seven IoT devices:** freezes hardware/kernel/resource diversity.
3. **Table III — profiling duration / whitelist size:** asks how much calibration/profiling is enough and how user interaction changes coverage.
4. **Table IV — firmware-update intervals:** supports a Discussion claim about operational reprofiling burden.
5. **Table V — IoT devices versus PCs:** supports the scope boundary that the method is poorly suited to volatile PC environments.

### DQNGuard transfer

The key visual lesson is that **Discussion can have evidence of its own**.

Table IV and Table V are not headline detection results; they exist to support deployment/scope arguments.

For DQNGuard, Discussion may similarly cite existing frozen per-target/tail evidence when explaining:

- residual PA4/Hop weakness;
- taxonomy limits;
- surrogate dependence;
- diagnostic oracle gap.

Do not invent new experiments solely to decorate Discussion.

## Evaluation progression analysis

The Evaluation section follows a strong systems sequence.

### Stage 1 — deployability / precompilation

Can the method actually be compiled and deployed across heterogeneous legacy devices?

The paper first tests manufacturer-supported builds, then generic Linux resources, and identifies the small set of configuration options that must match.

### Stage 2 — profiling sufficiency

How much profiling is needed to build a usable whitelist?

The paper compares one, two, and four hours, then separately tests user interaction.

A useful nuance appears here: one hour may capture stable background behavior, but user interaction can materially increase the whitelist on some devices.

### Stage 3 — effectiveness against real malware/exploits

The paper walks through five attack scenarios involving Mirai, IoT Reaper, Persirai, and VPNFilter.

Rather than reporting one aggregate score, it explains **where in the exploit chain** HADES stops the attack.

### Stage 4 — operating/resource cost

CPU, memory, and storage overhead are measured across the seven devices.

The paper also explains why overhead varies: devices that spawn many processes impose more checking work.

### DQNGuard transfer

This is another version of reviewer-question decomposition:

- can it be used?
- how much calibration/training is enough?
- does it stop the target failure?
- what does it cost?

Our analogous Results sequence should keep asking one operational question per subsection.

## Negative results / failure-regime treatment

HADES does not hide awkward cases.

Examples include:

- user interaction can enlarge the profile substantially after an apparently sufficient one-hour background profile;
- some devices incur much more CPU overhead because they spawn many processes;
- firmware updates require reprofiling;
- generic deployment still has model-specific configuration exceptions;
- if an attack only modifies the memory of an already-whitelisted process and never executes a new binary, HADES may not detect the initial attack;
- living-off-the-land attacks using whitelisted programs are not fully prevented;
- side-loaded dynamic libraries require additional interception logic;
- physical-access attacks are outside the model.

### DQNGuard transfer

Negative cases should be treated as scientific structure, not embarrassment.

For DQNGuard:

- Rule C's catastrophic Burst/Hop-like regimes are part of the story;
- the gate's residual PA4/Hop miss must be named;
- the five-PA / one-dataset limitation must be explicit;
- target-blind selection is improved, not universally solved.

## Discussion / limitations analysis

This is one of the strongest Discussion sections in the exemplar set.

It does work that Results does not.

### A. Firmware updates

The paper asks how often the system must be reprofiled in realistic use and supports the argument with firmware-release intervals.

### B. Expanding the whitelist

It explains how a false rejection / missed legitimate process can be repaired operationally.

### C. Deployment on Linux-based machines

It deliberately tests a tempting generalization and rejects it:

HADES could technically run on PCs, but the much more volatile process environment and update frequency make it inappropriate there.

This is excellent claim-boundary writing.

### D. Potential attacks

The authors enumerate attack classes rather than hiding them behind a generic "limitations" sentence:

- code injection / buffer overflow;
- disguised binaries;
- whitelisted-program chaining;
- /dev/kmem writes;
- dynamic-library side loading;
- physical access.

For each, they say whether HADES blocks it, partially mitigates it, would need an extension, or considers it outside scope.

### E. Practical extensions

The paper explicitly says these proposed ideas are **not part of the proof-of-concept**.

That sentence is a high-value claim-boundary model.

### DQNGuard transfer — high priority

Our Discussion should similarly distinguish:

- evaluated contribution;
- residual observed failure;
- diagnostic-only quantities;
- assumption;
- untested future work.

In particular:

- full four-surrogate oracle = diagnostic, not deployable;
- generated surrogates = future work, not evaluated;
- multiple simultaneous unknowns = future work;
- broader protocols/datasets = future work;
- residual PA4/Hop miss = observed limitation;
- five-PA taxonomy / one capture lineage = evidence scope.

## Reproducibility analysis

### Strong points

The paper gives unusually concrete systems detail:

- exact IoT device models;
- Linux kernel versions;
- CPU architectures;
- CPU performance and memory;
- deployment/precompilation process;
- kernel options that must match;
- profiling durations;
- exploit/CVE narratives;
- named malware;
- resource plots;
- update-frequency evidence.

### Weak points

- much implementation detail is prose rather than a compact reproducibility artifact;
- the paper reports an estimated upper bound for signature-verification time rather than measured timing;
- some claims of broad deployability are stronger than the seven-device proof-of-concept alone establishes;
- exact source/code artifact linkage is not made as auditable as our tracked DQNGuard evidence package can be.

### DQNGuard transfer

Keep the paper-facing protocol concise, but preserve exact machine-readable provenance in the repository/evidence map. We should exceed this exemplar's reproducibility auditability without spending comparable page space.

## Writing-style analysis

### Strengths

- unusually explicit contribution/extension distinction;
- numbered requirements and attack cases make long prose navigable;
- frequent section-opening orientation sentences;
- assumptions stated before they affect interpretation;
- figures are used for control flows rather than decoration;
- Discussion uses concrete nouns and attack names rather than boilerplate limitation language;
- phrases such as "out of the scope of this study" and "not part of the proof-of-concept" create clear claim boundaries.

### Weaknesses

- long Related Work and preliminaries consume substantial page budget;
- some prose is repetitive and could be compressed;
- the journal paper re-explains large amounts of system-call/kernel background that would be expensive in our shorter target;
- strong labels such as "tamper-proof" and "100% effectiveness" can be read more broadly than the attacker/lab scope supports;
- some proposed extensions receive substantial exposition despite limited direct evaluation.

### DQNGuard style transfer

Use HADES's **explicitness**, not its verbosity.

The highest-value phrases are structural:

- prior contribution versus extension;
- evaluated versus proposed;
- assumption versus demonstrated fact;
- covered attack versus outside scope.

## Explicit DO EMULATE

- separate original/conference contributions from journal extensions in the Introduction;
- cite the preliminary paper at the exact extension boundary;
- state the archival additions as concrete, auditable items;
- map each extension to a later section/evaluation/discussion question;
- define attacker/information assumptions before method details;
- organize long systems reasoning with numbered requirements/cases;
- evaluate deployability before headline effectiveness;
- make calibration/profiling burden an explicit empirical question;
- pair effectiveness with computational/resource cost;
- use a real Discussion rather than embedding all interpretation in Results;
- name unhandled attack classes specifically;
- test a tempting generalization and explicitly reject it when evidence says no;
- say when an idea is not part of the proof-of-concept;
- use evidence in Discussion when it clarifies deployment/scope.

## Explicit DO NOT EMULATE

- three pages of Related Work in a 10–12-page working draft;
- a full-page comparison table unless it replaces substantial ambiguity/prose;
- lengthy inherited technical preliminaries that do not carry journal novelty;
- absolute "tamper-proof" language when the attacker model has explicit exclusions;
- "100% effectiveness" phrasing that can outgrow the narrow lab/evidence scope;
- estimated latency/cost stated with the same evidentiary force as measured results;
- extensive proposed features without repeatedly labeling them unevaluated;
- broad platform claims from a small device sample;
- repeating conference-era implementation details merely because journal space exists.

## Transferable heuristics extracted

1. **A journal extension should explicitly identify the preliminary conference paper and state what is genuinely new.**
2. **Separate prior contributions from archival extensions; do not make the reviewer infer the difference.**
3. **Every extension item should earn page space through a concrete section, experiment, figure/table, or Discussion question.**
4. **"More experiments" is not a journal story; new operational questions, mechanisms, failure boundaries, and implications are.**
5. **State the attacker/information model before interpreting protection or robustness claims.**
6. **Systems evaluation is strongest when ordered deployability -> calibration/profiling sufficiency -> effectiveness -> operating cost.**
7. **Discussion should stress-test assumptions that Results cannot settle.**
8. **A strong limitation names the exact attack/regime that is not covered and explains what would be required to cover it.**
9. **Reject unsupported generalization explicitly when a nearby domain behaves differently.**
10. **Label proposed-but-unevaluated ideas as outside the proof-of-concept/future work.**
11. **Evidence can belong in Discussion when it supports an operational-boundary argument.**
12. **Use numbered cases/requirements to keep long systems prose auditable.**
13. **Do not let an absolute label such as "tamper-proof" or "100%" outrun the stated threat/evaluation scope.**
14. **A longer journal budget is permission to answer unresolved questions, not permission to re-derive inherited machinery.**
15. **Preserve a real Discussion section even when Results already contain interpretation.**

## DQNGuard-specific synthesis from this exemplar

HADES resolves the most important remaining architectural question for the DQNGuard journal: **how to make the extension relationship explicit.**

A strong DQNGuard front-matter structure is:

1. operational RF/open-set problem;
2. concise statement of what MILCOM established;
3. explicit statement of what MILCOM did not establish: robustness to surrogate identity, target identity, and replication;
4. journal-extension list tied to the frozen evidence package;
5. short organization paragraph.

The journal-extension list should be evidence-bound, likely covering:

- all 20 ordered target-surrogate directions and six replications;
- expanded method comparison;
- target-blind selector analysis;
- leakage-safe cross-fitted B/C expert gate;
- tail-risk and failure-regime characterization;
- explicit KR operating-cost interpretation;
- limitations/reproducibility boundaries.

The strongest HADES Discussion lesson is equally direct:

**Discussion is where the paper tells the reviewer what the method does not solve.**

For DQNGuard, that means naming the residual PA4/Hop failure, five-PA taxonomy, one dataset/capture lineage, surrogate-availability assumption, diagnostic oracle boundary, and synthetic/multi-unknown future work without diluting the central contribution.
