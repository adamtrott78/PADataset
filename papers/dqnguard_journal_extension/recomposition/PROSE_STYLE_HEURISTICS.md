# Prose and Reader-Effort Heuristics

## Purpose

Remove stylistic artifacts that increase reviewer effort or make technically correct prose read like generated/template text.

---

# 1. Use contrast only when there is a real competing interpretation

Do not habitually write:
- “not X, but Y”
- “not merely X; rather Y”
- “this is not X; it is Y”
- “does not X; instead Y”
- “the problem is not only X, but Y”

Use contrast when the reader could reasonably hold a competing interpretation and rejecting it adds scientific precision.

Do **not** manufacture a weak or obviously false X merely to create a “not X, but Y” construction. In particular, never write that a method/result “is not” something that it plainly **is** just to make the preferred framing sound more dramatic.

Default: state the positive claim directly. If X is also true, write the relationship honestly (for example, that the study both expands robustness evidence and introduces a new geometry-adaptive selection method) instead of denying X.

Bad:
> The experimental design is constructed to test robustness rather than merely increase sample count.

Better:
> The design measures robustness across target-surrogate pairings, data partitions, and model initializations.

Bad:
> Figure 5 explains the gate rather than serving as its performance estimate.

Better:
> Figure 5 visualizes the confidence-margin criterion used to switch between the two geometry selectors.

---


# 1A. Define the positive system semantics before negating a misreading

Before writing a corrective sentence, state the actual system semantics directly:
- what happens;
- when it happens;
- what information is available;
- what role the object plays.

Preferred pattern:
**positive definition → consequence → clarification only if needed**.

Avoid using negation as a substitute for definition.

Weak:
> The surrogate selector is not an online component.

Better:
> Surrogate selection is performed during pre-deployment configuration. Live RF windows are then evaluated by the resulting configured DQNGuard path.

The second form teaches the lifecycle without forcing the reader to infer the positive meaning from a denial.

This rule is related to, but broader than, the anti-strawman rule above:
- a negative contrast may be factually correct and still be poor exposition if the positive semantics have not been established;
- captions and figure labels should not carry first-time methodological corrections that belong in prose;
- reserve “not X” wording for a genuine plausible misunderstanding that remains after direct definition.

# 2. Avoid publication-type adjectives as scientific labels

Remove:
- journal-specific;
- journal novelty;
- journal problem;
- journal method;
- journal performance claims;
- journal evidence;
- conference evidence.

Use:
- present study;
- original DQNGuard study;
- fixed-Scan evaluation;
- expanded robustness evaluation;
- cross-fitted selector evaluation;
- current method.

---

# 3. Topic sentence must earn the paragraph

The first sentence should tell the reader what the paragraph does:
- define;
- motivate;
- specify;
- report;
- interpret;
- bound.

Avoid paragraph-opening throat clearing.

---

# 4. One paragraph, one dominant job

If a paragraph:
- defines a method;
- reports a result;
- interprets it;
- states a limitation;
all at once, split it unless the lines are inseparable.

Conversely, do not create a one-sentence paragraph when the next paragraph is the grammatical/narrative payoff.

Known current defect:
> “No single rule is sufficient, however, because...”
followed by a paragraph break before the gate result.

Repair by joining the causal/result sequence or removing “however.”

---

# 5. No code-shaped prose

Never expose:
- snake_case variable names;
- run IDs;
- internal PA IDs;
- seed shorthand;
- artifact filenames;
- CSV/JSON authority language;
- commit SHA provenance
inside the main scientific narrative.

Move reproducibility implementation details to:
- public repository docs;
- supplement;
- data/code availability statement;
- provenance manifests.

---

# 6. Explain specialized terms before using them as compression

Examples:
- surrogate-open behavior;
- confidence geometry;
- feature geometry;
- confidence margin;
- known-rejection budget;
- retrospective best-surrogate comparison.

If the user can forget a concept and cannot reconstruct it from the manuscript description, the definition is insufficient.

---

# 7. Prefer direct scientific verbs

Prefer:
- measures;
- selects;
- rejects;
- preserves;
- switches;
- increases;
- decreases;
- separates;
- calibrates;
- withholds;
- evaluates.

Avoid turning operations into vague noun phrases:
- “operating semantics”
- “evidence contract”
- “selection opportunity accounting”
unless a precise formal concept truly requires them.

---

# 8. Punctuation discipline

Do not produce:
- “Five-PA taxonomy.:”
- repeated punctuation in list headings;
- lettered list item plus repeated “Rule A:” title;
- semicolons used only to sound formal.

If using a lettered list:
- heading carries the label, body begins directly;
or
- no heading, sentence begins with the named method.

Never both.

---

# 9. Figure/table references

Use reference macros, not hand-typed numbers.

Consistency is more important than choosing “Figure” versus “Fig.” in isolation.

IEEE-style working rule:
- mid-sentence figure reference -> `Fig.~\ref{...}`;
- table -> `Table~\ref{...}`;
- section -> `Section~\ref{...}`.

Audit source for literal numeric references.

---

# 10. Metric prose

When unknown-detection performance is reported:
- keep known rejection nearby;
- use OSR macro-F1 when a joint summary is helpful.

Do not imply Unknown F1 alone is the objective.

The current metric-definition paragraph is a style model:
- direct;
- defines each metric;
- states why KR matters;
- no strawman rhetoric.

Preserve that tone.

---

# 11. Claim-boundary prose

The current Leakage and Deployment Boundary section is a model.

Good boundary writing:
- names what data were available;
- names what data were withheld;
- states when outcomes become visible;
- explains training versus inference;
- avoids defensive rhetorical flourishes.

Use that style elsewhere.

---

# 12. Prior-work references

Prefer:
> The original DQNGuard study [X]...

or:
> In the original fixed-Scan evaluation [X]...

Avoid:
> The conference study...

unless the publication venue itself is the subject.

The user's HICSS varMax paper provides a good precedent: prior work is referred to by authors/framework identity, not generic “previous paper” shorthand.

---

# 13. Ending sections

Discussion may end with bounded future work.

Conclusion should end with significance.

The final sentence should answer:
**why should a reader care after all caveats are acknowledged?**

Desired conceptual landing:
- surrogate dependence is a real open-world RF risk;
- it can be exposed and mitigated without observing the true unknown;
- complementary geometry turns surrogate selection from a hidden calibration assumption into an explicit, auditable design problem.

Do not end with a list of everything the paper did not test.

---

# 14. Low-effort-reader test

After every subsection, ask:
- Can a rushed reviewer state the subsection's claim in one sentence?
- Are all labels understandable without project memory?
- Does every “this/it/they” have an obvious referent?
- Does a figure appear close to the prose that explains it?
- Is the next subsection motivated by the result just established?

If not, revise for orientation before adding detail.

---

# 15. Anti-template search pass

Before final review, search the manuscript for:
- journal
- conference
- rather than
- instead
- not only
- not merely
- PA1 / PA2 / PA3 / PA4 / PA8
- p0t0 / p1t0 / p2t0 / p3t0 / p4t0 / p0t1
- confidence_geometry_score
- sur_centroid_margin_median
- style
- meta-oracle
- six-rep
- target×rep
- CSV
- JSON
- SHA

Every hit must be deliberately justified or rewritten.
