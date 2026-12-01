# Reviewer clarity doctrine

This doctrine is carried forward from the final MILCOM DQNGuard revision process and the professor/advisor guidance that materially improved the accepted paper.

It is a **late-stage clarity discipline**, not a substitute for technical correctness or evidence.

## Two reviewer models

Write simultaneously for two difficult but realistic reviewers.

### 1. Hostile / bad-faith nitpicker

Assume this reviewer is skeptical, looking for an easy misunderstanding, and willing to seize on one ambiguous phrase, unfair comparison, undefined assumption, or overbroad claim as a reason to reject.

The defense is not argumentativeness. It is **precision and auditability**:

- major claims should be difficult to misread;
- assumptions should be explicit before they matter;
- evaluation/calibration regimes should be stated plainly;
- baselines should be described symmetrically and fairly;
- limitations should close obvious overclaiming avenues;
- figures/tables should be tied directly to the claim they support;
- terminology should not shift across sections.

### 2. Good-faith but easily lost / low-effort reviewer

Assume this reviewer is fair but rushed, somewhat outside the immediate sub-specialty, and will stop investing effort if the paper repeatedly forces them to reconstruct the logic.

The defense is **orientation and decompression**:

- define specialized terms before using them argumentatively;
- say what the task is in plain language;
- state method input and output explicitly;
- state the operating constraint before interpreting performance;
- tell the reader what each important figure/table is answering;
- use short orientation sentences at section boundaries;
- unpack compressed prose when one extra line materially lowers cognitive load;
- make the abstract and body tell the same story.

## Standing reviewer test

At every major claim, paragraph transition, figure, and section boundary ask:

> Would a lazy/rushed reviewer understand the claim without effort, and would a fair reviewer know why it matters before they get tired?

This is intentionally stricter than ordinary copy-editing.

## Page-budget rule: clarity improvement per added line

The final MILCOM process used both compression **and later decompression**.

Once the draft fits, shorter prose is not automatically better.

For candidate rewrites:

1. identify compressed or ambiguous passages;
2. estimate how much comprehension is being lost;
3. estimate how many lines are needed to restore clarity;
4. prioritize edits with the largest **clarity improvement per added line**;
5. when over budget, cut low-value redundancy before cutting necessary explanation.

Use available space only when it:

- reduces ambiguity;
- lowers reviewer effort;
- strengthens claim/evidence flow;
- restores an important definition, assumption, limitation, or transition.

## Plain-language obligation

A technically correct statement can still fail if the reader must infer too much.

For every major subsection, the reader should be able to state without reverse-engineering:

- what scientific question is being asked;
- what data/condition is being evaluated;
- what the method consumes;
- what the method outputs;
- what is calibrated versus held out;
- what operating constraint applies;
- what the reported metric means;
- what the figure/table demonstrates;
- what remains outside the paper's claim.

## Consumer / benefit framing

The professor also advised thinking about who consumes the method and what benefit it provides.

For DQNGuard this should remain **load-bearing but not loud**:

- the product is RF sensing/triage;
- inputs are OTA RF windows / preliminary-action evidence;
- outputs are known-PA evidence or unknown-behavior routing;
- downstream QR-CWoS / label-making / response systems are consumers/context, not evaluated capabilities.

Use this framing to orient the reader, not as sales language.

## Section-level implications for the journal

### Introduction

- State the operational failure plainly.
- Explain why the prior fixed-surrogate success does not answer robustness/deployment reliability.
- State the archival question early enough that a reviewer cannot mistake this for “the conference paper with more experiments.”

### Methodology

- Define Rules A/B/C and the B/C gate in plain operational terms before equations/details.
- State exactly what information is available at selection time.
- State exactly what held-out target information is **not** used.
- Make the no-leakage boundary impossible to miss.

### Experimental Design

- Put the 20 ordered target-surrogate directions, six replications, 120 directional cases, metrics, and cross-fitting protocol in one auditable story.
- Explain why this design tests robustness rather than merely increasing sample count.

### Results

- For each major figure/table, explicitly state the question it answers.
- Interpret heterogeneity and failure modes, not only means.
- Keep known-rejection behavior visible so improved unknown detection cannot be mistaken for trivial over-rejection.
- State when a diagnostic oracle is non-deployable.

### Discussion

- Separate evidence-supported implications from future work.
- Name residual failures directly.
- State dataset/taxonomy/surrogate-availability limits plainly.
- Do not let limitations become vague boilerplate.

### Abstract / conclusion

- Same story, same scope, same numbers.
- No hidden caveats deferred to later sections.
- No new claims in the conclusion.

## Final hostile/low-effort-reader audit

Before submission, verify:

- acronyms expanded before first use;
- specialized terms defined before argumentative use;
- task, input/output, calibration/evaluation regime, and operating constraint are recoverable without reverse-engineering;
- baseline comparisons are fair and consistently named;
- figures/tables are cited near the prose they support;
- captions explain what is being shown and under what condition;
- abstract and body tell the same story;
- limitations prevent overclaiming without obscuring contribution;
- every major claim is difficult to misread.

This audit is a mandatory final pass after the exemplar-driven composition and reviewer-style quality review.
