# 22 — Remaining Architecture Closure

Status: **LOCKED / CLOSED — 2026-12-04**

This record closes the remaining article-architecture questions after AR-01 through AR-07 were resolved.

## AR-08 — Edge compute / energy

Deferred; no measurement campaign scheduled.

No new latency, compute, memory, or energy campaign blocks the initial draft.
AQ-02 owns the later decision.
Any future measurement must distinguish:
- pre-deployment surrogate-selection/configuration cost;
- live per-window DQNGuard inference cost.

No unmeasured efficiency claim is permitted.

## AR-09 — Figure 1 operational context

Locked by the AR-01 resolution.

Figure 1 retains:
- a visually subordinate outer **CWoS operational context**;
- an inner evaluated mechanism with explicit pre-deployment and live-inference phases;
- one downstream **cyber/EMS reasoning** consumer.

The context/mechanism semantics are frozen.
Exact visual rendering remains subject to the holistic figure-review protocol.

## AR-10 — Geometry complementarity figure

Locked.

Figure 3 is the visual center of RQ3 and must show:
- cases favoring confidence geometry;
- cases favoring feature geometry;
- the switching threshold/direction;
- correct switches;
- incorrect switches;
- why adaptation improves over either expert alone.

The present study's evidence must establish this claim.

## AR-11 — Residual-risk figure

Locked after AR-06.

Figure 4 has one job:
**localize surrogate-selection residual risk and U-F1 regret.**

It must not become a general error-decomposition figure.
Backbone error / KR decomposition remains behind AQ-03.

## AR-12 — Minimal figure count

Locked.

No new main-text figure is admitted unless holistic review proves that the frozen evidence inventory cannot perform a necessary reviewer-facing job.

## AR-13 — Holistic figure review

Locked.

Each figure is reviewed as:
prose introduction → figure → caption → figure → continuation/interpretation.

A figure passes only if the reviewer can explain:
- the question;
- encodings;
- evidence;
- RQ answer;
- limitation/exception.

## AR-14 — Contributions / RQs / evidence

Locked.

Maintain the existing alignment without forcing artificial one-RQ/one-contribution symmetry.

## AR-15 — Data and Code Availability

Locked as a small manuscript surface.

Place one concise **Data and Code Availability** paragraph at the end of Discussion immediately before Conclusion.

The paragraph should:
- name/link the public code/PADataset repository;
- name/link or formally cite the public dataset;
- use a persistent DOI where available;
- describe regeneration availability at a reader-facing level.

Do not include:
- CSV/JSON filenames;
- commit SHAs;
- run IDs;
- checkpoints/receipts;
- internal provenance narrative;
- a reproducibility contribution bullet.

Exact public URLs/citations remain open until the release package is finalized.

Current IEEE Computer Society author guidance encourages code/data sharing and persistent dataset citation but does not require a large standalone reproducibility section; this small surface is therefore consistent with both the source guidance and the user's composition preference.

## AR-16 — Conclusion / CWoS return

Locked.

Conclusion returns to:
- target-blind unknown handling;
- preservation of known RF evidence;
- geometry-adaptive robustness;
- time-sensitive downstream cyber/EMS reasoning.

It remains bounded by AR-01:
DQNGuard is an RF sensing/triage component, not an end-to-end CWoS system.

## AR-17 — Discussion wording

Locked.

Discussion should explain why surrogate dependence threatens **reliable open-world operation**.
Avoid awkward repeated-root phrasing.
Exact sentence-level wording remains for drafting.

## Result

The architecture queue is now closed except for:
- actual component/figure rendering and holistic review;
- exact public data/code URLs at release time;
- later revisions and optional additions tracked in [Second-draft additions](30_SECOND_DRAFT_ADDITIONS.md).

No new experiment is required to begin article drafting/component construction.
