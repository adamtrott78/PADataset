# CW-05 — “Better Be Computer or I’m Dumb”: A Large-Scale Evaluation of Humans as Audio Deepfake Detectors

## Status

**COMPLETE — SOURCE, WRITING/COMPOSITION, AND 15/15 PAGE VISUAL AUDIT COMPLETE**

Stream:
**Composition / writing exemplar**

Primary role:
**empirical-study narrative / human-signal security exemplar**

Selection signal:
**ACM CCS 2024 Distinguished Paper Award** (selection signal from the methodology candidate pool only; writing/composition independently evaluated below).

Important boundary:
this is a conference-paper craft exemplar. Its empirical narrative, quantitative/qualitative triangulation, human-vs-model comparison, and Discussion craft are useful, but its CCS section order and page pressure do **not** override the separate TDSC technical heuristic system.

---

# 1. Bibliographic identity

**Title:** “Better Be Computer or I’m Dumb”: A Large-Scale Evaluation of Humans as Audio Deepfake Detectors

**Authors:** Kevin Warren, Tyler Tucker, Anna Crowder, Daniel Olszewski, Allison Lu, Caroline Fedele, Magdalena Pasternak, Seth Layton, Kevin Butler, Carrie Gates, Patrick Traynor

**Venue:** 2024 ACM SIGSAC Conference on Computer and Communications Security (CCS ’24)

**Dates:** October 14–18, 2024

**Location:** Salt Lake City, UT, USA

**Published length:** 15 formatted pages including references.

**DOI:** 10.1145/3658644.3670325

---

# 2. Exact source provenance

Exact source identities used from the transferred exemplar corpus:

- PDF SHA-256:
  `2cf56688f8b7b9634d02f05ede48c22a68d6924561dbbaf8ac7ac0425aa4f9ff`
- Mathpix Markdown SHA-256:
  `add3d3fae24829e8b2f520aca5783702958b176911c52861dd2ab33f0ccedfd5`
- PDF page count: 15
- exact PDF rendered locally at 200 DPI: 15 PNG pages
- every rendered PNG page visually inspected individually: 15/15
- PDF metadata confirms title, CCS 2024 identity, authorship, and DOI
- Mathpix hierarchy, equations, figures, tables, RQs, quantitative user-study analysis, thematic analysis, model comparison, Discussion, reproducibility, and Conclusion cross-checked against the PDF

The PDF metadata reports creation on 17 July 2024 and modification on 15 October 2024.

---

# 3. Why this is a writing/composition exemplar

This paper has to support several different empirical claims without collapsing them into one result:

1. how accurately humans detect audio deepfakes;
2. how human performance varies by dataset and by real/fake class;
3. what cues humans say they use;
4. which reported cues correlate with correct versus incorrect decisions;
5. how humans and ML models differ on the same samples;
6. which sample characteristics create complementary or shared failures;
7. what those differences mean for real defensive pipelines and human training.

Its strongest craft is **evidence triangulation**.

The paper separates:

**quantitative human performance**
→ **qualitative human reasoning**
→ **human-vs-model comparison**
→ **cross-evidence interpretation**
→ **deployment/training implications**

It does not ask one evidence type to carry all claims.

This is the primary reason to retain CW-05.

---

# 4. Overall craft scorecard

Scale:
- **5 — exemplary**
- **4 — strong**
- **3 — adequate/mixed**
- **2 — weak**
- **1 — poor**

| Dimension | Score | Evidence-based assessment |
| --- | ---: | --- |
| Opening compression | 5 | Abstract and first two pages establish deepfake risk, missing human baseline, three contribution classes, three RQs, and the human/ML comparison problem. |
| Problem funnel | 5 | Deepfake threat → detector benchmarks → users omitted → unknown human susceptibility → unknown human/model complementarity → need for a large multidataset study. |
| Contribution visibility | 5 | Largest user study, qualitative reasoning analysis, and human/ML comparison are separated as distinct contributions. |
| Threat/information boundary clarity | 3 | Not an adversarial-mechanism paper; study population, dataset/sample boundaries, survey controls, and IRB/data boundaries are explicit instead. |
| Section architecture | 5 | Background → methodology → quantitative human evaluation → thematic analysis → ML comparison → Discussion → Conclusion. |
| Paragraph function | 4 | Most paragraphs have one clear empirical or interpretive job; some Discussion and thematic prose is long. |
| Transitions | 5 | Section openings state which RQ is being answered and why the next evidence layer is necessary. |
| Terminology discipline | 5 | “human,” “computer-generated,” deepfake, false positive, false negative, dataset, code/theme, model, consensus voting remain stable; “deepfake” is deliberately avoided in participant-facing prompts to reduce bias. |
| Equation staging | 5 | Sampling and margin-of-error equations appear only after the study design and sampling purpose are explained. |
| Figure rhetoric | 5 | Eight figures progress from study design to human performance, thematic distributions, human/model error structure, and cross-evidence explanation. |
| Table rhetoric | 5 | Four tables carry statistical tests, metric vectors, coding taxonomy, and human/model significance comparisons. |
| Results ladder | 5 | individual performance → consensus → statistical metrics → reasoning themes → data-type reasoning → confounds → model comparison → thematic model comparison. |
| Negative-result handling | 5 | Humans are not simply bad; models are not simply better; training is not guaranteed to help; both have distinct error asymmetries and shared failure cases. |
| Cost coupling | 5 | Deployment meaning is tied to false-positive versus false-negative asymmetry, alert fatigue, missed fraud, call-center availability, and human/model pipeline order. |
| Discussion quality | 5 | Cross-evidence findings are converted into deployment pipeline choices, human-training cautions, and reproducibility implications. |
| Limitations boundary | 4 | Sampling population, three datasets, survey setting, self-training controls, IRB restrictions, and reproducibility limits are explicit, but there is no standalone Limitations section. |
| Conclusion landing | 4 | Concise synthesis of human accuracy, reasoning factors, human/model differences, and reproducibility; broader significance is present but not maximally sharp. |
| Sentence-level economy | 4 | Generally direct and readable; some long thematic-analysis paragraphs and repeated framing remain. |
| Visual pacing | 5 | prose/RQs → methodology/equations → quantitative plots → qualitative codebook/findings → human/model comparison → prose Discussion/Conclusion. |
| Reviewer navigability | 5 | RQ1, RQ2, and RQ3 are answered in distinct section blocks, with boxed Findings 1–7 providing stable landmarks. |

**Overall craft assessment:** **exceptional empirical-security exemplar for mixed-method evidence sequencing, RQ traceability, error-asymmetry interpretation, and quantitative/qualitative triangulation.**

---

# 5. Opening compression and problem funnel

The Introduction moves efficiently through five jobs.

## Job 1 — establish the threat

Audio deepfakes can support fraud and disinformation and will increasingly appear in business, social, and political contexts.

## Job 2 — acknowledge the existing technical response

The research community has created:
- datasets;
- benchmarks;
- detection methods.

## Job 3 — identify the missing system component

The central pivot is that **users have been left out of detector design/evaluation**.

Without a large-scale human baseline:
- it is unknown which benchmark samples actually fool people;
- it is unknown which attacks models catch that users miss;
- it is unclear how automated defenses should be incorporated into real systems.

## Job 4 — define three contribution classes

The paper separates:
1. large-scale quantitative user study;
2. qualitative reasoning study;
3. human/ML comparative analysis.

## Job 5 — freeze three research questions

- **RQ1:** human performance metrics;
- **RQ2:** human classification reasoning;
- **RQ3:** human versus ML classification differences and common themes.

### Craft lesson

The Introduction creates a clean evidence contract:

**measure humans**
→ **explain humans**
→ **compare humans with models**

The remainder of the paper preserves this decomposition.

---

# 6. Contribution ordering

The contribution bullets are ordered by evidence dependency.

## Contribution 1 — quantitative baseline

More than 1,200 participants across:
- Wavefake;
- ASVspoof2021;
- FakeAVCeleb.

This establishes the baseline phenomenon.

## Contribution 2 — qualitative explanation

More than 24,000 free-text responses are manually categorized to explain user reasoning.

This explains the baseline.

## Contribution 3 — comparative human/ML analysis

Only after humans are characterized does the paper compare their errors with ML detectors.

This contextualizes where automation may help.

### Craft heuristic

When several evidence modalities depend on each other, contributions should be ordered in the same dependency direction as the argument.

---

# 7. RQ-to-section traceability

The RQs are not decorative.

## RQ1 — Evaluate Human Accuracy

Answered primarily by Section 4:
**USER STUDY EVALUATION**

Subsections:
- 4.1 Individual User Performance;
- 4.2 Application of Voting Scheme;
- 4.3 Model Metrics on Human Performance.

## RQ2 — Determine Human Classification Reasonings

Answered primarily by Section 5:
**THEMATIC ANALYSIS**

Subsections:
- 5.1 Coding Process;
- 5.2 Reasoning Themes;
- 5.3 Thematic Reasoning by Data Type;
- 5.4 Confounding Variables.

## RQ3 — Compare Human and ML Classification

Answered primarily by Section 6:
**COMPARISON WITH ML DETECTORS**

Subsections:
- 6.1 Model Training Process;
- 6.2 Detection Models vs. Human Performance;
- 6.3 Thematic Analysis in Models.

### Craft lesson

This is one of the cleanest examples in the writing stream of:
**RQ → dedicated evidence block → explicit finding.**

VeriFi uses a similar pattern, but CW-05 adds a mixed-method progression across RQs.

---

# 8. Method validity as part of the narrative

The paper does not treat methodology as boilerplate.

Several validity threats are explicitly designed against.

## Statistical sample sizing

The authors derive required sample counts from:
- desired margin of error;
- estimated class accuracy;
- dataset class imbalance;
- 95% confidence interval.

The formulas are staged after the sampling goal is explained.

## Stratified dataset sampling

The deepfake/real imbalance in each source dataset is accounted for so the user-study subset contains balanced human/deepfake opportunities.

## Independent judgments

Each sample is heard by at least three independent participants.

A voting scheme reduces sensitivity to one outlier participant.

## Self-training control

Participants:
- see samples from only one dataset;
- receive no correctness feedback;
- cannot compare across all datasets;
- are not told whether a previous decision was correct.

Fig. 3 later tests whether accuracy changes with question number.

## Attention/action checks

Participants must:
- choose a correct transcription for an audio clip;
- listen to the entire audio;
- satisfy attention checks.

## Exclusion/replacement

Responses are excluded for:
- failed attention checks;
- automated-looking responses;
- unrealistically fast completion;
- hearing problems.

Excluded sample assignments are re-run with new participants until the design target is met.

### Craft lesson

A large empirical claim is easier to trust when the paper explicitly connects each control to a specific validity threat.

---

# 9. Participant-facing terminology as bias control

The study deliberately avoids the term **“deepfake”** in the participant survey.

Instead, participants classify:
- **Human**
or
- **Computer generated**.

The authors explain that “deepfake” carries stigma/preconceptions that could bias participant decisions.

### Craft lesson

Terminology can be part of experimental control.

This is useful beyond human studies:
publication terms should be selected not only for elegance but also for whether they imply information or assumptions the method does not actually have.

---

# 10. Quantitative Results progression

Section 4 builds RQ1 in three levels.

## 4.1 — Individual User Performance

Fig. 2 shows participant-level accuracy distributions.

Key writing job:
establish heterogeneity before collapsing users into an average.

The paper reports:
- Wavefake lowest mean;
- ASVspoof2021 intermediate;
- FakeAVCeleb highest;
- at least one perfect participant per dataset.

## Training check

Fig. 3 plots accuracy versus question number.

Job:
test whether the survey itself trains users.

The lack of trend supports the design claim.

## 4.2 — Consensus voting

Fig. 4 moves from individuals to sample-level majority behavior.

The paper distinguishes:
- complete agreement;
- split 2-of-3 decisions.

Complete-agreement cases are substantially more accurate.

## 4.3 — Full metric vector

The paper then computes:
- accuracy;
- precision;
- recall;
- F1;
- FPR;
- FNR.

Table 1 gives the real-versus-fake accuracy z-test.
Table 2 gives the complete “human model” metric vector.

### Craft heuristic

Results become more credible when they progress:

**raw/individual variation**
→ **aggregation method**
→ **statistical test**
→ **operating metric vector**

rather than presenting one aggregate score immediately.

---

# 11. Error asymmetry as a first-class finding

Table 2 is rhetorically important.

Across all datasets:
- FNR is consistently higher than FPR.

The paper interprets this as a human tendency toward trusting audio as human-generated.

This gives the later model comparison a meaningful baseline:
humans and models do not merely differ in accuracy;
they differ in **what kind of error they make**.

### DQNGuard transfer candidate

Unknown F1 and Known rejection similarly need to be interpreted as different error/cost dimensions rather than collapsed into one “better model” narrative.

---

# 12. Thematic-analysis methodology

Section 5 answers RQ2 with a transparent coding process.

The authors:
- code 24,240 open-text responses;
- develop eight codes;
- group them into three broader themes;
- use two independent raters;
- measure agreement with Cohen’s kappa;
- add a third rater when strong agreement is not initially achieved;
- remove “Bad Response” and “No Reason” cases from thematic statistics.

Resulting major themes:

1. **Linguistic Elements**
   - Speaking Style
   - Prosody
   - Disfluency
   - Speed

2. **External Features**
   - Quality
   - Liveliness

3. **Intuition**
   - Human-Like
   - Robotic

Table 3 makes the codebook auditable.

### Craft lesson

Qualitative interpretation is stronger when:
**coding taxonomy + agreement procedure + exclusion logic**
are explicit before quotes/themes are presented.

---

# 13. Boxed findings as reviewer landmarks

The paper uses **Finding 1** through **Finding 7** as boxed callouts.

This is one of the strongest navigational devices in CW-05.

Examples include:

- preconceptions about what computer voices can generate;
- audio artifacts influencing human decisions;
- intuition still playing a meaningful role;
- humans misclassifying “organic” fake samples and “robotic” real samples;
- confounding/environmental variables;
- humans/models showing different error asymmetries;
- specific themes explaining human/model disagreement.

### Why this works

Long mixed-method Results can become hard to summarize.

The boxed findings convert several pages of:
- quotes;
- code distributions;
- statistical tests;
- sample comparisons

into stable propositions the Discussion can reference directly.

### Transfer candidate

DQNGuard's final Results may benefit from short explicit answer sentences after each RQ or major evidence cluster, even if formal “Finding N” boxes are not used.

---

# 14. Reasoning cue versus measured outcome

CW-05 repeatedly avoids a subtle empirical mistake:
**a participant mentioning a cue does not mean the cue improves accuracy.**

Examples:

- accents can cause users to assume audio is human;
- breathing/liveliness can make fake audio seem human;
- robotic sound can cause real audio to be called fake;
- background noise/quality can push classification decisions;
- prosody can be associated with failures for both humans and models.

The paper therefore moves from:

**reported reasoning**
to
**data-type-conditioned correctness/error distributions**.

Fig. 6 is especially important:
it shows code distribution split by real/fake and correct/incorrect classifications.

### Craft heuristic

Explanatory/qualitative variables should be tested against outcomes before being treated as causal or beneficial.

---

# 15. Confounding-variable treatment

Section 5.4 explicitly discusses factors outside the intended deepfake signal itself:

- survey participants expecting to be tricked;
- preceding samples affecting later decisions;
- dataset-specific semantic content;
- participants rationalizing artifacts as filters/recording problems;
- contextual assumptions about what content “sounds human.”

These are not hidden as inconvenient noise.

### Craft lesson

A strong empirical paper distinguishes:
- the phenomenon being measured;
- the study context;
- the participant's own adaptive reasoning.

This strengthens rather than weakens the findings.

---

# 16. Human-versus-model comparison

Section 6 is staged only after human behavior has been characterized.

## 6.1 — Model Training Process

The paper trains four detector families on each of the three datasets, creating 12 model instances.

The study protects comparability by:
- keeping survey-selected audio out of training when needed;
- following published training procedures;
- making trained models available for reproducibility.

## 6.2 — Detection Models vs. Human Performance

The comparison is sample-by-sample, not merely mean accuracy.

Fig. 7 decomposes samples into:
- both correct;
- human correct/model wrong;
- human wrong/model correct;
- both wrong.

Table 4 then uses (chi^2) tests for real and fake sample behavior.

The result is deliberately nuanced:

**models do not strictly perform better than humans.**
Instead:
- humans skew toward false negatives;
- models skew toward false positives;
- error structures differ by dataset/data type.

This is a stronger conclusion than a leaderboard.

---

# 17. Cross-evidence synthesis in Section 6.3

Section 6.3 returns to the qualitative code system to explain the quantitative human/model disagreements.

Three cases are analyzed:

1. humans correctly classify deepfakes models miss;
2. models correctly classify deepfakes humans miss;
3. humans and models both miss.

Fig. 8 associates these cases with codes such as:
- Robotic;
- Quality;
- Liveliness;
- Prosody.

This is the paper's most important triangulation step.

### Craft heuristic

When two systems show different performance, the paper should ask:
**what characteristics concentrate in the disagreement sets?**

This moves comparison from ranking to diagnosis.

---

# 18. Figure rhetoric

The main article uses **eight figures**, with a clear progression.

## Fig. 1 — study construction and data collection

Shows:
- dataset sampling;
- per-participant random sampling;
- listening/classification;
- manual analysis;
- full analysis.

Job:
**make the large user-study lifecycle auditable.**

## Fig. 2 — individual user accuracy

Boxplots by dataset.

Job:
**show participant heterogeneity and dataset difficulty.**

## Fig. 3 — accuracy versus question number

Job:
**validate the claim that survey progression does not train participants.**

## Fig. 4 — consensus accuracy

Job:
**move from individual users to “average human” sample decisions and real/fake asymmetry.**

## Fig. 5 — thematic code prevalence

Job:
**compress what users say they rely on.**

## Fig. 6 — thematic codes conditioned on true data type/outcome

Job:
**connect reported reasoning to real/fake classification behavior.**

## Fig. 7 — human versus model classification breakdown

Job:
**show the structure of agreement/disagreement rather than only mean accuracy.**

## Fig. 8 — themes within human/model disagreement cases

Job:
**diagnose why the two systems differ or fail together.**

### Visual-system lesson

The figure sequence mirrors the epistemic ladder:

**study validity**
→ **human behavior**
→ **human reasoning**
→ **human/model disagreement**
→ **explanation of disagreement**

---

# 19. Table rhetoric

The article uses **four major tables**.

## Table 1 — real vs. fake human-accuracy z-tests

Job:
**statistically validate class-dependent human performance.**

## Table 2 — human “model” metrics

Includes:
- accuracy;
- precision;
- recall;
- F1;
- FPR;
- FNR.

Job:
**expose human operating behavior as a detector, not just a participant average.**

## Table 3 — qualitative codebook

Includes:
- theme;
- code;
- keywords.

Job:
**make the thematic-analysis vocabulary auditable.**

## Table 4 — human versus ML (chi^2) tests

Job:
**test whether human/model differences are statistically significant by real/fake data type.**

### Craft lesson

Each table corresponds to a different evidence obligation:
- class asymmetry;
- metric vector;
- qualitative taxonomy;
- system comparison.

No table is a decorative repetition of a figure.

---

# 20. Negative-result handling

The paper is particularly strong here.

## Humans are not simply bad

Humans achieve meaningful accuracy and can outperform models on some sample subsets.

## Models are not simply better

Average model accuracy may be higher in aggregate, but models have a different error profile and do not dominate every dataset/data type.

## Training is not automatically beneficial

The Discussion cites prior work showing that training can reduce one error while increasing another.

## Human cues can be misleading

Accents, breathing, liveliness, background noise, “robotic” qualities, and intuition can produce both useful and harmful decisions.

## Dataset difficulty is not uniform

Human performance varies substantially across the three benchmark datasets.

## Both humans and models share failures

A nontrivial subset is misclassified by both.

### Craft lesson

A strong empirical security paper should resist the narrative:
**“our main actor/system is uniformly better.”**

Different error structures are scientifically more informative.

---

# 21. Discussion architecture

Section 7 is compact but high-value.

## 7.1 — Deploying Defensive Pipelines

The paper converts human/model error asymmetry into system design.

It reasons through two broad deployment modes:

- human first / model support;
- automated model decision before human involvement.

The consequences differ:
- model false positives can create alert fatigue or reject legitimate calls;
- human false negatives can miss attacks.

The paper then states that a single metric such as accuracy/EER/precision is insufficient for pipeline design.

### Strong craft move

It does not say:
“combine humans and models because diversity is good.”

It explains **how pipeline order changes which error matters.**

## 7.2 — Human Training

The paper uses Findings 1–5 to propose possible training targets.

But it immediately adds a trade-off:
training users to distrust more samples may lower false negatives while increasing false positives and harming call-center availability.

This is careful recommendation writing.

## 7.3 — Reproducibility

The paper makes available:
- coded data;
- trained models;
- figure code;
- companion website;
- sample audio.

It explicitly cannot release direct participant responses because of IRB limits.

### Craft lesson

Reproducibility claims should state both:
**what is released**
and
**what cannot be released and why.**

---

# 22. Operational interpretation

CW-05 provides a strong model for translating detector metrics into workflow consequences.

Examples:

- **model false positives** → potentially excessive warnings / alert fatigue;
- **human false negatives** → missed deepfake fraud;
- **automated directory model** → model may terminate legitimate calls;
- **human call-center decision** → operator remains final decision-maker;
- **training toward suspicion** → may reduce false negatives but increase false positives and reduce service availability.

### DQNGuard transfer

Known rejection should similarly be explained as a cost imposed on legitimate known preliminary actions.

The paper should not merely say:
“KR is 5.6%.”

It should explain:
**what kind of operating burden that metric represents**, while avoiding unsupported conversions into traffic/mission counts.

---

# 23. Reproducibility as a scientific boundary

The reproducibility subsection is not an afterthought.

It explicitly distinguishes:

## Public

- coded data;
- models;
- figure code;
- companion website;
- sample audio.

## Not public

- direct individual participant responses, due to IRB limitations.

### Craft heuristic

A reproducibility statement is stronger when it states the boundary rather than claiming vague “full reproducibility.”

This maps well to DQNGuard's eventual data/code availability statement.

---

# 24. Limitations and boundary setting

There is no dedicated Limitations section, but boundaries are distributed and visible.

## Population boundary

Participants are:
- U.S.-located;
- English first-language;
- no reported hearing difficulty.

## Dataset boundary

The study covers:
- Wavefake;
- ASVspoof2021;
- FakeAVCeleb.

These are selected as widely cited datasets, not asserted to represent every deepfake population.

## Survey-context boundary

The study intentionally removes performance feedback to minimize self-training.

Survey behavior is not identical to a live call-center interaction.

## Qualitative boundary

Open-text reasoning is coded into a finite taxonomy and cannot perfectly capture every participant thought process.

## Reproducibility/privacy boundary

Raw participant responses cannot be publicly released because of IRB constraints.

### Craft judgment

Boundary handling is strong but distributed.

For DQNGuard's more technical information-boundary problem, a more centralized limitations/threat surface will likely be clearer.

---

# 25. Conclusion landing

The Conclusion is one paragraph and performs five jobs:

1. restates the human-baseline problem;
2. summarizes the large-scale study;
3. gives headline human accuracy;
4. summarizes reasoning factors;
5. rejects a simplistic model-dominance conclusion;
6. closes on better human training / contextualized model evaluation / reproducibility.

### Strength

It returns to the exact questions introduced on page 1.

### Weakness

The ending is broad and somewhat recap-heavy; it is less rhetorically sharp than Alert Alchemy's “root cause rather than symptom” landing.

### Transfer judgment

Emulate the RQ closure and evidence compression.
Use a stronger significance final sentence for DQNGuard.

---

# 26. Sentence-level economy

The prose is generally direct.

Strong characteristics:
- explicit RQ labels;
- explicit “Finding N” callouts;
- short transition sentences between evidence layers;
- quantitative claims followed quickly by interpretation;
- participant quotations are selective rather than dominating every page.

Weak characteristics:
- some long thematic-analysis paragraphs;
- repeated descriptions of datasets and sample categories;
- occasional promotional scale language (“largest”);
- some discussion statements could be compressed.

### Transfer judgment

The article is a strong paragraph/section architecture exemplar and a reasonably good sentence-level exemplar, but not the primary source for DQNGuard sentence style.

---

# 27. Visual pacing

The 15-page paper has a strong mixed-method pacing profile.

## p. 1

Title, abstract, Introduction.

No major figure.

The abstract already states the human/model error asymmetry and human reasoning themes.

## p. 2

Introduction continues.

Contribution bullets and RQ1–RQ3 appear.
Background/Related Work begins.

This page freezes the evidence contract before methodology.

## p. 3

Background/Related Work closes.
Methodology begins.
Datasets and sampling rationale appear.

No major figure.

## p. 4

Large Fig. 1 across the top.

Sampling equations (1)–(4) dominate the lower left.
Experimental Design begins lower right.

This page visually unifies:
**dataset selection → participant assignment → analysis.**

## p. 5

Dense methodology prose.

Participant task, sample selection, voting, self-training controls, attention checks, ethics, recruitment, exclusions.

Section 4 begins at lower right.

The paper deliberately earns trust before presenting any performance plot.

## p. 6

Figs. 2–4 dominate.

Individual accuracy, question-order stability, and consensus accuracy appear together.

This is the quantitative human-performance page.

## p. 7

Tables 1–2 occupy the top.
RQ1 statistical/metric interpretation fills the left.
Section 5 Thematic Analysis begins on the right.

This is the quantitative→qualitative handoff.

## p. 8

Table 3 codebook upper-left.
Fig. 5 thematic prevalence upper-right.
Quotes and Finding 1 below.

The reader sees the coding vocabulary and its frequency before deeper interpretation.

## p. 9

Quote-rich thematic prose.
Findings 2–4.
Section 5.4 begins at lower-right.

This is the densest qualitative page.

## p. 10

Fig. 6 dominates upper-left.
Finding 5 appears upper-right.
Section 6 begins mid-right.

The paper transitions:
**what humans report → how those cues behave by data type → model comparison.**

## p. 11

Fig. 7 upper-left.
Table 4 upper-right.
Finding 6 mid-right.
Section 6.3 begins lower-right.

The human/model comparison is visually concentrated.

## p. 12

Fig. 8 upper-left.
Finding 7 below.
Discussion begins lower-left/right.

The final comparative diagnostic flows directly into deployment interpretation.

## p. 13

Discussion 7.2–7.3.
Conclusion.
Acknowledgments.
References begin.

No result figure.

The paper deliberately slows down to interpretation and closure.

## pp. 14–15

References only.

### Visual-pacing lesson

The paper groups evidence by modality:

**method validity**
→ **quantitative results**
→ **qualitative results**
→ **comparative results**
→ **interpretation**

This avoids visual/epistemic whiplash.

---

# 28. Caption design

Captions are unusually interpretive.

Examples:

- Fig. 2 states both the dataset ordering and what the boxplot means.
- Fig. 3 explicitly states that no correlation with question number suggests the survey does not train participants.
- Fig. 4 states the real/fake performance asymmetry.
- Fig. 6 explains the real/fake + correct/incorrect stack semantics and the main result.
- Fig. 7 states humans are more prone to false negatives while models are more prone to false positives.
- Fig. 8 states the three disagreement cases.

### Craft heuristic

When a figure encodes a complex empirical comparison, the caption should state:
- what is encoded;
- what the reader should notice;
- why it matters.

This is a strong model for DQNGuard's eventual matrix/regime/failure captions.

---

# 29. Reviewer-question map

A skeptical reviewer can navigate the article as follows.

1. **Why is human performance missing from audio-deepfake security evaluation?**
   - Introduction.

2. **What exact questions are being answered?**
   - RQ1–RQ3, page 2.

3. **Why these three datasets?**
   - Section 3.1.

4. **How many samples/participants are needed and why?**
   - Section 3.2 / equations (1)–(4).

5. **How does the survey avoid self-training/order effects?**
   - Section 3.3 / Fig. 3.

6. **How are bad participant responses handled?**
   - Section 3.4.

7. **How well do individual humans perform?**
   - Section 4.1 / Fig. 2.

8. **How does “average human” consensus perform?**
   - Section 4.2 / Fig. 4.

9. **What is the human detector's full metric/error profile?**
   - Section 4.3 / Tables 1–2.

10. **What cues do people report using?**
    - Section 5.2 / Table 3 / Fig. 5.

11. **Do those cues correspond to correct or incorrect classifications?**
    - Sections 5.3–5.4 / Fig. 6 / Findings 1–5.

12. **Do models simply beat humans?**
    - Section 6.2 / Fig. 7 / Table 4 / Finding 6.

13. **Why do humans/models disagree?**
    - Section 6.3 / Fig. 8 / Finding 7.

14. **What does the disagreement mean for deployment?**
    - Section 7.1.

15. **Can humans be trained to do better without creating another error?**
    - Section 7.2.

16. **What is publicly reproducible?**
    - Section 7.3.

This is exceptional reviewer navigability.

---

# 30. DO EMULATE

1. **Separate quantitative performance, qualitative explanation, and system comparison into distinct evidence layers.**
2. **Order those layers by dependency: measure → explain → compare → interpret.**
3. **State RQs that correspond to genuinely different evidence obligations.**
4. **Map each RQ to an obvious section block.**
5. **Make study/sample validity part of the scientific narrative rather than boilerplate.**
6. **Connect each experimental control to a specific validity threat.**
7. **Use participant-facing terminology deliberately to avoid inducing the phenomenon being measured.**
8. **Show individual/condition heterogeneity before collapsing to an aggregate.**
9. **Validate aggregation/voting assumptions rather than silently introducing them.**
10. **Expose the complete error vector around a headline accuracy.**
11. **Make qualitative coding taxonomy and inter-rater procedure auditable.**
12. **Distinguish a reported reasoning cue from whether that cue actually helps performance.**
13. **Use boxed/explicit findings to give long empirical sections stable reviewer landmarks.**
14. **Compare systems on the same samples when diagnosing complementary failure behavior.**
15. **Analyze disagreement sets rather than only leaderboard means.**
16. **Treat different error asymmetries as more informative than a simplistic “A beats B” claim.**
17. **Use Discussion to convert error asymmetry into pipeline/deployment consequences.**
18. **When recommending training/intervention, state the countervailing error it may create.**
19. **State exactly what reproducibility artifacts are released and what cannot be released.**
20. **Let complex captions explain both encoding and takeaway.**

---

# 31. DO NOT EMULATE

1. Do not copy CCS conference section/page conventions into TDSC.
2. Do not add human-study language to DQNGuard where no human study exists.
3. Do not treat qualitative cues as causal without outcome evidence.
4. Do not use “largest” or similar scale language unless it is necessary and defensible.
5. Do not report only aggregate OSR performance if directional/condition heterogeneity matters.
6. Do not claim one selector “beats” another if the error/cost structure is more nuanced.
7. Do not add a qualitative taxonomy merely for rhetorical richness.
8. Do not turn internal experiment labels into reader-facing categories.
9. Do not let a reproducibility section substitute for method explanation in the main paper.
10. Do not hide data-release limitations behind vague “available online” claims.
11. Do not recommend deployment/training changes without identifying their countervailing cost.
12. Do not conflate evaluation-time access with deployment-time information.
13. Do not assume a single operating metric represents the entire security decision.
14. Do not over-transfer the conference paper's lack of a dedicated Limitations section.

---

# 32. Provisional writing/composition heuristic candidates

These remain provisional until the full composition/writing exemplar stream is synthesized.

### CW-H61 — Mixed-method evidence should be layered by epistemic role

Quantitative performance answers **what happens**.
Qualitative analysis helps answer **why**.
System comparison shows **where behaviors differ**.
Discussion explains **what the difference means operationally**.

### CW-H62 — Research questions should correspond to different evidence obligations

RQ1, RQ2, and RQ3 require different data/analysis surfaces rather than three variants of one metric.

### CW-H63 — Empirical validity controls deserve narrative visibility

Sampling, class balance, self-training control, attention checks, and exclusions are scientific evidence about the study's trustworthiness.

### CW-H64 — Test whether the study procedure changes the phenomenon being measured

Fig. 3 explicitly checks whether question order/training changes participant accuracy.

### CW-H65 — Show heterogeneity before aggregation

Individual accuracy distributions precede consensus voting and “average human” metrics.

### CW-H66 — Headline accuracy should be followed by error asymmetry

The human detector's FPR/FNR structure is more useful than accuracy alone.

### CW-H67 — A qualitative code should be evaluated against outcome behavior before being treated as a useful cue

Reported reasoning and actual correctness are separate claims.

### CW-H68 — Boxed/explicit findings can make a long empirical paper reviewer-navigable

Findings 1–7 become stable destinations for later Discussion.

### CW-H69 — Compare systems on identical cases when the scientific question is complementarity

Human/model disagreement sets reveal more than independent aggregate scores.

### CW-H70 — Diagnose disagreement sets

The paper asks what themes concentrate where:
human wins, model wins, or both fail.

### CW-H71 — Different error asymmetries should drive deployment reasoning

Humans skew false-negative; models skew false-positive.
Pipeline order therefore changes operational risk.

### CW-H72 — Intervention recommendations should expose the error they may trade for another

Training humans to be more suspicious may reduce misses but reject more legitimate calls.

### CW-H73 — Reproducibility boundaries should be explicit

Released artifacts and privacy/IRB-protected artifacts are listed separately.

### CW-H74 — Captions can carry interpretive burden in complex empirical figures

Several captions state the main scientific consequence, not only the plot title.

### CW-H75 — Evidence modalities should hand off cleanly

RQ1 quantitative results end before RQ2 thematic analysis begins; RQ2 ends before RQ3 model comparison begins.

---

# 33. Specific transfer candidates for DQNGuard

These remain craft candidates, not final manuscript architecture.

## 33.1 Preserve evidence modality boundaries

DQNGuard's final manuscript should distinguish:

- evidence that fixed-surrogate dependence exists;
- mechanism/information-boundary definition;
- selector operating results;
- residual/failure/regret analysis;
- deployment interpretation.

Do not blend them so early that a reviewer cannot tell what is observation, mechanism, or interpretation.

## 33.2 Show directional heterogeneity before aggregate selector means

CW-05 strongly reinforces the idea that:
**the distribution of errors/conditions matters before the average.**

For DQNGuard:
target-surrogate direction structure should remain visible before or alongside aggregate selector metrics.

## 33.3 Analyze disagreement/failure sets

The human/model comparison suggests a direct craft analogy:

when the confidence-space and feature-space experts differ—or when the adaptive selector fails—ask what conditions concentrate in those disagreement/failure cases.

Only existing frozen evidence should be used; no new experiment is implied.

## 33.4 Keep Unknown F1 and Known rejection as an error asymmetry, not one ranking

The paper's human FNR/model FPR lesson reinforces:

**benefit and cost may fail in different directions.**

DQNGuard should explain what kinds of errors the selector reduces and what burden remains on known evidence.

## 33.5 Discussion should convert error structure into deployment consequences

The eventual DQNGuard Discussion should follow the pattern:

**measured operating difference**
→ **what kind of decision/error it represents**
→ **where it matters**
→ **what trade-off remains**
→ **what deployment assumption bounds the interpretation**

## 33.6 Reproducibility statement should name boundaries

PADataset/public code/data availability can be strong, but the manuscript should clearly distinguish:
- what is public;
- what is regenerated;
- what is supplemental;
- what is not part of the deployed information boundary.

---

# 34. Comparison with CW-01 through CW-04

The five selected composition/writing exemplars now cover complementary craft modes.

## CW-01 vCNN

Strongest at:
- technical bottleneck funnel;
- Main Idea before prerequisites;
- formal proof versus experiment separation;
- dense technical reviewer navigation.

## CW-02 VeriFi

Strongest at:
- explicit question-to-evidence contract;
- method taxonomy;
- core Results versus stress conditions;
- negative evidence;
- explicit Limitations.

## CW-03 Invisible Finger

Strongest at:
- physical mechanism → security consequence causal chain;
- operational threat model;
- monotonic realism ladder;
- practical obstacle decomposition.

## CW-04 Alert Alchemy

Strongest at:
- operational root-cause reframing;
- context-dependent metric interpretation;
- cross-theme Discussion;
- recommendations with exceptions.

## CW-05 Better Be Computer

Strongest at:
- quantitative/qualitative/comparative evidence layering;
- empirical validity controls;
- error-asymmetry interpretation;
- disagreement-set diagnosis;
- mixed-method reviewer navigation.

## Shared convergence

All five:
- establish the reason before details;
- preserve a small number of stable reader questions;
- map evidence to those questions;
- expose unfavorable or nontrivial behavior;
- interpret metrics through consequences rather than leaderboard rank;
- make the claim boundary visible;
- avoid allowing one headline number to carry the whole security argument.

---

# 35. Final craft verdict

**Why retain CW-05:**  
It is an exceptional model for a large empirical security paper that must combine statistical performance, qualitative reasoning, and machine comparison without confusing their evidentiary roles. Its strongest craft is the sequence **measure → explain → compare → diagnose disagreement → interpret deployment**.

**What not to overlearn:**  
Its conference section order, human-study-specific methods, lack of a dedicated Limitations section, and some long thematic prose are not direct templates for DQNGuard.

**Best DQNGuard lesson:**  
When a paper contains several evidence types, clarity comes from making each answer a different scientific question, then synthesizing them only after each layer has independently earned its conclusion.

---

# 36. Verification manifest

- exact CCS 2024 PDF: verified
- DOI: verified
- authorship: verified
- PDF SHA-256: `2cf56688f8b7b9634d02f05ede48c22a68d6924561dbbaf8ac7ac0425aa4f9ff`
- Mathpix Markdown SHA-256: `add3d3fae24829e8b2f520aca5783702958b176911c52861dd2ab33f0ccedfd5`
- PDF page count: 15
- exact PDF rendered locally at 200 DPI: verified
- every rendered page visually inspected individually: 15/15
- Introduction/contributions/RQs: verified
- Background/Related Work: verified
- sampling equations and study design: verified
- ethics/participant controls: verified
- Section 4 quantitative user study: verified
- Section 5 thematic analysis: verified
- Section 6 ML comparison: verified
- Section 7 Discussion: verified
- reproducibility subsection: verified
- Conclusion: verified
- figures: 8, visually cross-checked
- tables: 4, visually cross-checked
- boxed Findings 1–7: verified
- all 20 composition/writing protocol dimensions scored

**CW-05 completion gate: PASS.**
