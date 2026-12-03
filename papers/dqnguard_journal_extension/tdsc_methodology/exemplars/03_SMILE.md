# Exemplar 3 — Toward Secure Live Enclave Introspection (Smile)

Status: **TECHNICAL / EXTENSION ANALYSIS COMPLETE; JOURNAL PDF VISUAL AUDIT PENDING**

Do not promote this exemplar to COMPLETE until the exact TDSC PDF has been inspected page-by-page.

---

# 1. Bibliographic identity

## TDSC article

Title:
**Toward Secure Live Enclave Introspection**

Authors:
Lei Zhou, Jiaxin Zhan, Xuhua Ding, Fengwei Zhang

Venue:
IEEE Transactions on Dependable and Secure Computing

Publication:
2026, Vol. 23, No. 6, pp. 12196–12213

DOI:
`10.1109/TDSC.2026.3720276`

Published-page length:
18 pages

The article explicitly states that its conference version was published at IEEE S&P 2022.

## Conference predecessor

Title:
**SMILE: Secure Memory Introspection for Live Enclave**

Authors:
Lei Zhou, Xuhua Ding, Fengwei Zhang

Venue:
2022 IEEE Symposium on Security and Privacy

Pages:
386–401

DOI:
`10.1109/SP46214.2022.9833714`
(IEEE PDF also displays `10.1109/SP46214.2022.00107` in the proceedings footer.)

The conference PDF is fully accessible through IEEE Xplore.

---

# 2. Why this exemplar was selected

Primary roles:

- **D — security mechanism / system design**
- **A — conference-to-TDSC extension**

This paper is unusually valuable because it covers both roles in one traceable lineage.

It provides:
- explicit adversary and trust models;
- precise security requirements;
- a mechanism whose correctness depends on an information/trust boundary;
- security analysis before performance evaluation;
- two concrete system prototypes;
- deployment trade-offs;
- a conference predecessor with clearly identifiable limitations;
- an archival extension that changes the deployment scope and evaluation question rather than merely adding more measurements.

For DQNGuard, this is one of the closest structural models so far for:
**an inherited security mechanism whose archival contribution is a robustness/deployment expansion driven by a limitation exposed in the original system.**

---

# 3. What TDSC problem it claims to solve

Smile addresses a tension created by Intel SGX:

- enclave isolation protects memory from external software;
- that same isolation prevents enclave owners from performing live memory introspection needed for forensics/debugging.

The paper defines secure live introspection through three requirements:

1. **enclave authenticity** — returned bytes must come from the intended live enclave instance;
2. **introspection genuineness** — compromised enclave code must not be able to fake the result;
3. **security preserving** — the introspection mechanism must not weaken the enclave's default secrecy/integrity.

This is a strong TDSC pattern:
the mechanism is introduced only after the security properties it must satisfy are stated explicitly.

---

# 4. Page count

TDSC:
18 published pages (12196–12213 inclusive).

S&P conference predecessor:
16 pages (386–401 inclusive).

Page-count delta alone is not the extension argument.

The scientifically meaningful extension is the change from:
- one SMM-only system with host-wide suspension and limited scaling;

to:
- a two-deployment system family (SMM-Smile + Hyper-Smile) with a reworked virtualization trust/isolation design, bulk introspection, multi-enclave operation, realistic long-lived workloads, and explicit deployment trade-off analysis.

---

# 5. Section architecture

## Conference paper

I. Introduction  
II. Background  
III. Synopsis  
- Models
- Problem Statement
- Approach

IV. Details of Smile  
V. Security Evaluation  
VI. Prototype Implementation  
VII. Evaluation  
VIII. Related Work  
IX. Limitations  
X. Conclusion

## TDSC article

Verified major sequence:

I. Introduction  
II. Background  
III. Synopsis  
IV. Details of Smile  
V. Security Evaluation  
VI. Prototype Implementation  
VII. Evaluation  
VIII. Application of Smile  
IX. Related Work  
X. Limitations and Future Work  
XI. Conclusion

The archival article preserves the recognizable backbone of the conference paper while expanding the implementation/evaluation/application portions around the new Hyper-Smile system.

This is important:
**the extension does not pretend the inherited mechanism is new.**
It keeps the inherited conceptual spine and grows the paper where the scientific scope actually changed.

---

# 6. Page-1 framing

The TDSC introduction starts from the same fundamental SGX introspection contradiction as the conference paper, then explicitly adds the deployment limitation that motivates the archival expansion.

The critical new framing move is:

- SMM-Smile works but requires host suspension and does not support large-scale/continuous introspection well;
- cloud deployment increasingly requires virtualized, scalable introspection;
- Hyper-Smile is introduced specifically to address those limitations.

The extension therefore grows from an **unresolved operational limitation of the prior mechanism**, not from a generic statement that “more evaluation is needed.”

That is directly relevant to DQNGuard.

Possible DQNGuard analogue:
the MILCOM fixed-surrogate mechanism works, but dependence on surrogate identity leaves an unresolved deployment robustness failure; the archival article then changes the scientific question from “can DQNGuard work?” to “can its open-world decision remain dependable when the surrogate is not known to be favorable?”

This remains a candidate transfer until full synthesis.

---

# 7. Threat/system model placement

Both versions place the models early in Section III, before detailed mechanism description.

The model defines:
- platform/environment;
- adversary privileges;
- attack capabilities;
- replay/counterfeit behavior;
- trust in SGX and high-privilege execution layer;
- explicit out-of-scope denial-of-service behavior.

The paper then defines the three security requirements before explaining the protocol.

Sequence:

**system setting → adversary/trust model → security requirements → mechanism overview → detailed protocol**

This is one of the clearest system-security exposition patterns found so far.

---

# 8. Treatment of prior / conference work

This is the major value of the exemplar.

The TDSC article explicitly acknowledges the conference version in the paper.

More importantly, the archival article does **not** merely repeat the conference contribution with more measurements.

## Inherited conference contribution

The S&P paper establishes:

- SMM-Smile;
- confined interrogation;
- anchor/worker trust bootstrap;
- enclave authenticity;
- introspection genuineness;
- security-preserving introspection;
- one SMM-based prototype;
- case studies for code/SSA/stack/location introspection;
- measured overhead;
- the major limitation that SMM execution halts the host and is unsuitable for large-scale/continuous introspection.

## New archival contribution

The TDSC article retains the inherited core mechanism, but adds a new deployment system:

**Hyper-Smile**

This requires more than relocating code.

The article states that the virtualization version requires:

1. redesigning the trust chain, isolation environment, and interrogation protocol for hypervisor privileges, EPT, vCPU scheduling, and VM isolation;
2. restructuring the Smile-Manager and control flows around hypercall/per-VM isolation and concurrency;
3. architectural refactoring for bulk and multi-enclave introspection.

The archival evaluation then studies questions the conference system could not answer well:

- virtualization overhead;
- large/bulky introspection;
- realistic long-lived workloads;
- multi-enclave concurrent introspection;
- system continuity;
- SMM-Smile versus Hyper-Smile security/performance trade-offs.

This is a strong extension pattern:

**conference mechanism → exposed deployment limitation → new architectural variant → new security boundary → new evaluation regime → comparative deployment trade-off**

That is substantially stronger than:
**conference mechanism → more seeds / more rows / more datasets**.

---

# 9. Method exposition sequence

The paper separates three levels cleanly:

## Level 1 — security contract

Defines authenticity, genuineness, and security preservation.

## Level 2 — mechanism

Explains:
- Smile-Manager;
- confined environment;
- anchor;
- worker;
- confined interrogation;
- session/result binding.

## Level 3 — deployment realization

Explains:
- SMM-Smile implementation;
- Hyper-Smile implementation;
- how virtualization changes the trust/isolation/control-flow design.

This ordering prevents implementation details from obscuring the security mechanism.

---

# 10. Equation / algorithm staging

Smile is not equation-heavy.

Its rigor comes from:
- explicit adversary/trust models;
- protocol steps;
- memory-layout constraints;
- code-level invariants;
- security reasoning;
- implementation details.

This is useful for DQNGuard because it reinforces that TDSC technical depth does **not** require gratuitous mathematics.

Formalism should be used where it makes the mechanism auditable.

For DQNGuard, the analogous rigor may come from:
- exact information boundary;
- selector inputs;
- threshold fitting;
- cross-fitting protocol;
- operating-budget definition;
- failure/regret semantics.

---

# 11. Experimental-design exposition

The TDSC evaluation is organized around deployment properties rather than a single headline metric.

Verified evaluation dimensions include:

- zero-load session overhead;
- introspection overhead;
- SMM-Smile versus Hyper-Smile;
- realistic long-lived SGX workload;
- bulky introspection;
- system continuity;
- large-scale application introspection;
- multi-enclave parallel introspection;
- case studies demonstrating actual security/forensic applications.

This is another TDSC example where evaluation asks:
**under what system conditions does the mechanism remain useful?**

---

# 12. Baseline / comparator organization

The most important comparison is not an unrelated SOTA algorithm race.

It is:
**SMM-Smile versus Hyper-Smile**

That comparison directly tests the extension's claimed deployment improvement.

The paper treats the two mechanisms as a trade-off:
- SMM-Smile: stronger isolation / native execution, but host suspension and scaling constraints;
- Hyper-Smile: better continuity, bulk/multi-enclave support, lower operational disruption, but a larger virtualization attack surface.

This is a useful reminder that the most persuasive comparator may be the predecessor mechanism when the archival contribution is explicitly fixing a predecessor limitation.

---

# 13. Metric hierarchy

Primary evaluation quantities include:

- session time;
- per-page introspection overhead;
- workload performance impact;
- bulk introspection duration;
- multi-enclave/system-continuity effects.

But the article does not treat lower overhead as the sole objective.

The evaluation repeatedly returns to:
- security boundary;
- functionality;
- scalability;
- deployment fit.

The main comparison is multi-objective:
**security / functionality / performance / scalability**.

---

# 14. Figure inventory and rhetorical jobs

**Full page-by-page visual inventory pending exact TDSC PDF upload.**

Verified from accessible article text:

- Fig. 2 — enclave/application memory layout;
- Fig. 3 — confined-interrogation memory layout;
- figure(s) illustrating anchor/worker attacks and integrity checking;
- Fig. 7 — Hyper-Smile implementation components/control flow;
- Fig. 8 — timing/execution overlap for a Smile session;
- Fig. 9 — long-lived SGX SQLite workload benchmark;
- Fig. 10 — large-scale Hyper-Smile application benchmark;
- Fig. 11 — multi-enclave introspection benchmark;
- Fig. 12 — code-integrity case study;
- Fig. 13 — SSA introspection;
- Fig. 14 — stack/ROP analysis.

The figure system appears to progress:

**mechanism state/layout → implementation → timing/performance → scaling → security applications**

Final figure count, exact page placement, and page-area use require PDF inspection.

---

# 15. Table inventory and rhetorical jobs

Verified:

- Table I — CPU context passed into enclave;
- Table II — code lines / implementation size;
- Table III — default SMM/hypervisor handling overhead;
- Table IV — per-page introspection overhead;
- Table V — SMM-Smile versus Hyper-Smile prototype comparison;
- Table VI — zero-load session overhead comparison.

Notable pattern:
the tables make the system auditable.

They expose:
- protocol state;
- implementation size;
- cost decomposition;
- predecessor-versus-extension trade-offs.

No historical “conference paper versus journal paper” publication table is needed.

---

# 16. Results progression

The archival results ladder is approximately:

1. establish basic session overhead;
2. decompose introspection overhead;
3. compare native and virtualized variants;
4. test realistic long-lived workload;
5. test bulk/large-scale introspection;
6. test system continuity;
7. test multi-enclave concurrency;
8. demonstrate forensic/security applications.

This progression moves from:
**micro-cost → comparative mechanism behavior → realistic deployment → scaling → security usefulness**.

---

# 17. Negative / failure-regime treatment

Smile explicitly preserves trade-offs rather than claiming Hyper-Smile dominates SMM-Smile.

Hyper-Smile improves:
- continuity;
- bulk introspection;
- concurrency;
- session overhead.

But virtualization also:
- broadens the hypervisor attack surface;
- changes trust assumptions;
- cannot fully replace SMM-Smile.

This is a strong TDSC pattern:
a new mechanism variant is allowed to be **better for some deployment properties while weaker for another security property**.

The paper explains when each should be used.

---

# 18. Security / dependability argument

The paper's core dependability argument is not “the tool is accurate.”

It is:

- the result comes from the intended live enclave;
- the compromised enclave cannot fake it;
- the introspection mechanism does not weaken enclave security;
- the system remains usable under realistic deployment conditions;
- the new virtualization variant expands applicability while preserving an explicit security trade-off.

This is mechanism-centered security evidence.

---

# 19. Limitations and deployment boundary

The TDSC article includes an explicit **Limitations and Future Work** treatment.

Verified limitations include:

- absence of complete formal proof for all anchor behavior;
- SMM execution-time constraints;
- the need to halt the target enclave during introspection;
- suitability for periodic audits rather than persistent long-term monitoring;
- x86 specificity;
- theoretical exposure to microarchitectural side channels;
- virtualization attack-surface concerns.

This is valuable because limitations are framed as the boundary of the security claim, not as an apology.

---

# 20. Reproducibility

The TDSC article links public artifacts:

`https://github.com/Compass-All/smile.git`

It also reports:
- hardware;
- OS/kernel;
- SGX SDK;
- QEMU-KVM version;
- component code sizes;
- implementation structure.

This is another exemplar supporting a public reproducibility surface for DQNGuard.

---

# 21. Writing style

The paper is unusually explicit about the security contract.

Strong stylistic traits:
- terms are defined before being used as claims;
- adversary/trust assumptions are localized;
- security requirements are named;
- mechanism components map directly to those requirements;
- implementation variants are compared through deployment consequences;
- limitations are concrete.

The prose is sometimes mechanically phrased and should not be copied stylistically.

The valuable transfer is the **clarity of security structure**, not sentence-level diction.

---

# 22. Conclusion landing

The conclusion returns to:
- the security properties;
- the core confined-interrogation mechanism;
- two prototypes;
- the trade-off between SMM-Smile and Hyper-Smile;
- the fact that Hyper-Smile expands application scenarios without simply replacing SMM-Smile.

It closes on a balanced security/performance deployment interpretation.

It does not end with a long list of limitations.

---

# 23. Do-emulate

Candidate practices:

1. Define explicit security/dependability requirements before describing the mechanism.
2. State adversary, trust, and out-of-scope assumptions in one auditable place.
3. Let the archival extension grow from a concrete limitation of the conference mechanism.
4. Preserve inherited mechanism exposition where necessary for a self-contained article instead of pretending inherited concepts are new.
5. Make the new archival mechanism identifiable as a technical object.
6. Redesign evaluation around the new mechanism's actual deployment claim.
7. Compare predecessor and extension mechanisms through real security/performance trade-offs.
8. Use implementation/protocol tables to expose technical state rather than publication history.
9. Include realistic workloads after microbenchmarks.
10. Include explicit limitations that bound the security claim.
11. End on the mechanism's deployment significance and trade-off.
12. Provide public artifacts.

---

# 24. Do-not-transfer

1. Do not copy Smile's SGX-specific section structure mechanically.
2. Do not infer that DQNGuard needs a second implementation variant merely because Smile does.
3. Do not confuse a new evaluation regime with a new technical contribution.
4. Do not use a historical conference-versus-journal table as the main extension proof.
5. Do not treat page-count growth as novelty.
6. Do not overload DQNGuard with security formalism that does not clarify its actual information boundary.
7. Do not imitate awkward sentence-level prose.
8. Do not hide a known trade-off in order to claim universal dominance.

---

# 25. Transferable heuristic candidates

These remain provisional until cross-exemplar synthesis.

### H-SMILE-1 — Archival extension should be driven by a predecessor limitation

The conference system's scaling/continuity limitation becomes the motivation for Hyper-Smile.

### H-SMILE-2 — New archival work should exist as a named technical object

Hyper-Smile is visibly new and technically separable from inherited SMM-Smile.

### H-SMILE-3 — Extension novelty should change the evaluation question

The journal version evaluates bulk introspection, continuity, realistic workloads, multi-enclave scaling, and the new native-versus-virtualized trade-off.

### H-SMILE-4 — Preserve enough inherited mechanism for self-contained reading

The archival paper still explains the shared Smile mechanism instead of assuming every reader has the S&P paper.

### H-SMILE-5 — Define security properties before mechanism components

Authenticity, genuineness, and security preservation create the contract against which the design is judged.

### H-SMILE-6 — Mechanism comparison should expose trade-offs rather than force a single ranking

Hyper-Smile improves scalability/continuity but introduces virtualization security concerns.

### H-SMILE-7 — Implementation detail is persuasive when it makes trust and overhead auditable

Code size, privilege boundary, memory/control flow, and timing are part of the security argument.

### H-SMILE-8 — Realistic workload follows microbenchmark

Micro-cost establishes mechanism overhead; application workloads test operational plausibility.

### H-SMILE-9 — Limitations define the boundary of the claim

The paper explicitly states what Smile does not solve and where its deployment is constrained.

### H-SMILE-10 — Conference-to-journal differentiation can be structural rather than rhetorical

The paper does not need to repeatedly call something “journal novelty.” The new architecture, deployment regime, and evaluation make the extension visible.

---

# 26. Extension-delta summary for DQNGuard

The most important lesson from Smile is not “add a lot more experiments.”

It is:

> The archival article should answer a more demanding deployment/security question that the conference mechanism could not answer, and it should introduce a technical object that directly resolves the predecessor's exposed limitation.

Potential DQNGuard analogy, pending synthesis:

Conference:
- fixed-surrogate DQNGuard demonstrates feasibility.

Archival:
- surrogate identity is shown to be a structured dependability failure;
- target-blind surrogate selection becomes the new technical problem;
- geometry-adaptive selection becomes the new technical object;
- cross-fitted information quarantine becomes part of the method contract;
- evaluation changes from fixed-surrogate performance to robustness across target/surrogate/replication conditions plus operating cost and residual failure.

This is much closer to Smile's extension pattern than a “MILCOM plus 120 experiments” framing.

---

# 27. PDF visual-audit blocker

The exact TDSC PDF is still required before this card can be marked COMPLETE.

Needed:
- exact PDF/version verification;
- page-by-page render;
- page pacing;
- page-1 visual framing;
- exact figure/table inventory;
- figure/table page area;
- float placement;
- visual grammar;
- section page boundaries;
- confirmation of how much inherited versus new material occupies the 18-page article.

Requested source:
**Toward Secure Live Enclave Introspection**
DOI `10.1109/TDSC.2026.3720276`

Once the PDF is available, complete the visual layer of this card before opening Exemplar 4.
