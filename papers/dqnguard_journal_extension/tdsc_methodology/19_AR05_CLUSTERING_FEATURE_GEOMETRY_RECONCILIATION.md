# 19 — AR-05 Reconciliation Candidate: Clustering, K-means, and Feature-Geometry Alternatives

Status: **LOCKED / CLOSED — USER APPROVED 2026-12-04**

Purpose:
reconcile the recurring practitioner question:
**Why not use K-means / feature-space clustering directly for unknown RF detection?**

This note distinguishes:
1. clustering as a legitimate runtime OSR method;
2. its representation/geometry assumptions;
3. multi-domain RF OSR methods;
4. DQNGuard's different use of feature geometry for **pre-deployment surrogate selection**;
5. what the TDSC article may and may not claim without new experiments.

No new experiment is authorized by this note.

---

# 1. Core finding

The paper should **not** argue that K-means or feature-space clustering is inherently inadequate.

The stronger and defensible position is:

**feature-space clustering is one valid OSR strategy, but its success depends on the learned representation making known and unknown behavior geometrically separable. That condition is not guaranteed.**

DQNGuard's present extension therefore does something different:
- it retains DQNGuard as the deployed open-set decision mechanism;
- it uses feature-space geometry only as one **pre-deployment surrogate-selection expert**;
- it pairs that expert with an independent confidence-space view because the two views succeed under different surrogate/target conditions.

The article's claim is complementarity, not universal superiority over clustering.

---

# 2. RF evidence that clustering can work

Shi et al. (DySPAN 2019), *Deep Learning for RF Signal Classification in Unknown and Dynamic Spectrum Environments*:
- extract CNN features;
- apply Minimum Covariance Determinant and K-means for unknown-signal outlier detection;
- report K-means as successfully identifying all inliers and most outliers in the evaluated setup, with approximately 0.88 average accuracy.

Therefore:
**do not dismiss clustering as unserious or categorically ineffective in RF.**

This source is useful precisely because it makes the practitioner objection legitimate.

---

# 3. Why feature-distance OSR is conditional

Distance/centroid-based OSR requires a representation in which:
- known classes occupy coherent regions;
- unknown samples fall sufficiently outside those regions;
- a distance or rejection boundary can separate them.

Class Anchor Clustering (Miller et al., WACV 2021) makes the limitation explicit:
post-hoc distance-based OSR often assumes that cross-entropy-trained known classes form tight clusters and unknowns remain distant, but ordinary cross-entropy training does not guarantee this geometry.

General K-means itself also carries geometric assumptions:
- Euclidean centroid representation;
- approximately compact/spherical cluster behavior;
- sensitivity to cluster shape/density and outliers.

These are generic clustering limitations, but the DQNGuard article should use them cautiously:
our own feature-space selector also uses centroid geometry.

The valid argument is therefore **not**:
> centroids are bad.

It is:
> centroid separation is informative when the learned representation supports it, but it is not a universally reliable proxy for open-set usefulness.

---

# 4. Existing RF evidence from the user's HICSS varMax study

The prior HICSS RF-modulation study already contains the most directly relevant empirical observation.

Its K-means baseline:
- operates in the 256-dimensional latent space;
- uses known-class centroids plus class-specific distance thresholds;
- works when the held-out unknown is sufficiently separated from known latent clusters;
- degrades strongly when unknown samples overlap known-class clusters.

This prior result must be treated as **prior-work evidence**, not imported as a result from the present PADataset study.

Potential TDSC use:
cite the HICSS paper when explaining why feature separation is useful but conditional in RF.

Do not imply that the present PA backbone reproduces exactly the same K-means behavior unless measured.

---

# 5. K-means alone is not yet an OSR decision rule

Standard K-means partitions samples by nearest centroid.

A deployed open-set classifier still needs a rule that says:
**this point is too far from all acceptable known regions and should be rejected.**

In practice, clustering-based OSR therefore adds:
- a distance score;
- a per-cluster or global threshold;
- a density/modeling rule;
- or another rejection mechanism.

This is conceptually important for the article:
“use K-means” does not remove calibration/threshold design; it changes what evidence is calibrated.

---

# 6. Broader OSR precedent for combining geometric and confidence evidence

The broader OSR literature contains strong precedent that feature geometry and output uncertainty can carry different information.

Examples:
- Objectosphere / entropic open-set approaches explicitly manipulate both softmax entropy and deep-feature magnitude;
- OpenMax combines activation-space distance with recalibrated class scores;
- Class Anchor Clustering modifies training specifically because raw cross-entropy geometry is not sufficiently reliable for distance-based OSR.

These works do **not** validate DQNGuard's exact geometry-adaptive selector.

They support the weaker conceptual statement:
**open-set evidence need not be reducible to a single geometric or confidence statistic.**

The present article must earn its stronger complementarity claim from its own RQ3 evidence, especially Fig. 3.

---

# 7. Multi-domain RF detection is not synonymous with K-means clustering

Wei, Saha, and Quach (MILCOM 2024), DUNES:
- use multiple RF representations;
- extract compressed features with autoencoders;
- fuse those features;
- use a GAN/discriminator-based open-set architecture.

Wei et al. (ICC Workshops 2025):
- combine time- and frequency-domain representations;
- use class-specific feature learning and cosine-similarity loss;
- report improved unknown-waveform detection over single-domain variants.

These are strong related works because they show:
**RF unknown detection can improve when multiple signal representations expose complementary structure.**

They should not be described as “multi-domain K-means” unless a specific method actually uses K-means.

The anecdotal NUWC phrase “multi-domain clustering” is too underspecified to characterize scientifically without the exact method.

---

# 8. DQNGuard's feature geometry has a different job

The present method's feature-space geometry is **not** the live unknown detector.

During pre-deployment configuration:
1. the trained PA backbone produces a 256-dimensional embedding;
2. known calibration samples define known-class centroid geometry;
3. each candidate surrogate is scored by its separation from that known geometry;
4. the feature-geometry selector nominates the candidate with strongest separation;
5. confidence-space geometry independently nominates a candidate;
6. the geometry-adaptive selector decides which nomination to trust;
7. the selected surrogate is then used to configure/calibrate DQNGuard.

During live RF inference:
- DQNGuard uses the already configured open-set decision path;
- the feature-geometry surrogate selector is not rerun on each incoming window.

Therefore, replacing DQNGuard with K-means would answer a **different research question**:
runtime unknown rejection from embedding distance,
rather than
target-blind pre-deployment surrogate selection for DQNGuard.

---

# 9. Why confidence geometry matters

The article's own methodology already states the required scientific idea:

- a useful surrogate may not show clean centroid separation;
- confidence-space behavior can still expose an open-like shift;
- conversely, confidence-space evidence can enter regimes where the feature-space nomination is better.

AR-05 literature supports the plausibility of that design, but the paper's RQ3 results must establish it empirically.

Correct argumentative order:

**literature: feature-distance OSR is useful but representation-dependent**
→ **our problem: feature separation may therefore be informative but not sufficient for selecting the best surrogate**
→ **method: add an independent confidence-space expert**
→ **Fig. 3 / RQ3: show when each expert succeeds and why adaptation is needed.**

Do not write:
> K-means fails, therefore confidence geometry is necessary.

That would overstate both the literature and our evidence.

---

# 10. Edge-compute / energy claim

Do **not** claim:
- K-means is inherently computationally expensive;
- K-means is unsuitable for edge devices;
- DQNGuard is more energy-efficient than K-means.

General K-means implementations are commonly fast; computational cost depends on:
- number of samples;
- number of clusters;
- feature dimension;
- iterations;
- whether fitting or only nearest-centroid inference is measured;
- hardware and implementation.

More importantly, the present geometry-adaptive selector runs during pre-deployment configuration rather than per-window live inference.

Thus no runtime-energy experiment is required to make the AR-05 scientific distinction.

Optional future/advisor-gated efficiency work should separate:
1. pre-deployment surrogate-selection/configuration cost;
2. live DQNGuard per-window inference cost;
3. any alternative live clustering detector cost.

---

# 11. Manuscript consequences

## Section II — Related Work

Add a compact family covering:
**feature-/distance-based open-set recognition and RF unknown-waveform detection**.

Candidate lineage:
- OpenMax / distance-based OSR;
- Class Anchor Clustering or equivalent representation-geometry work;
- Shi et al. RF K-means/MCD;
- Trott et al. HICSS RF K-means result;
- Wei et al. multi-domain RF unknown detection.

Purpose:
not to prove our method superior,
but to establish:
- feature geometry is a legitimate open-set signal;
- its utility depends on representation/separation;
- multi-domain RF representations are valuable;
- confidence/output-space uncertainty provides a distinct evidence family.

## Section III — Background and Surrogate-Selection Problem

Define explicitly that:
- surrogate selection happens before deployment;
- feature geometry scores **candidate surrogate suitability**;
- it is not the deployed rejector.

## Section IV — Method

Retain complementary-expert framing:
- confidence-space geometry;
- feature-space geometry;
- adaptive switch.

Avoid anti-clustering rhetoric.

## Section VI — Results / RQ3

Fig. 3 must provide the actual evidence that neither expert alone suffices across the evaluated target–replication conditions.

## Section VII — Discussion

One short paragraph can answer the practitioner question:
clustering-based RF OSR is viable when the embedding supports separation; this study instead uses feature geometry as a pre-deployment configuration signal and combines it with classifier-output geometry because the evaluated surrogate-selection regimes do not make either view universally reliable.

---

# 12. New-experiment decision

**No new clustering experiment is required for the initial TDSC draft.**

Reasons:
1. K-means runtime rejection is a different technical question from surrogate selection;
2. the article already has a feature-geometry expert that captures the relevant geometric selection hypothesis;
3. RQ3 directly tests whether that feature view alone is sufficient;
4. the paper already compares live OSR methods under RQ2;
5. adding a new runtime clustering baseline now would broaden the study and threaten the frozen four-day draft schedule.

Advisor/reviewer-gated option:
a clustering runtime baseline can be proposed later if the advisor believes direct replacement comparison is essential.

---

# 13. Proposed AR-05 disposition

**LOCKED / CLOSED — ACCEPTED WITH BOUNDED RELATED-WORK / DISCUSSION AMENDMENT**

Add clustering/distance-based OSR as a legitimate related-work family and explicitly distinguish its role from DQNGuard's pre-deployment feature-geometry selector.

Freeze these claims:
- clustering can work for RF OSR;
- clustering performance depends on feature-space geometry/separation;
- standard feature representations do not guarantee ideal cluster geometry;
- our method does not use feature geometry as the live rejector;
- confidence and feature geometry are complementary candidate-surrogate evidence sources;
- our own RQ3 evidence, not generic literature, must prove that neither geometry alone suffices in the present task;
- no energy/runtime superiority claim;
- no new clustering experiment before the initial draft.


---

# 14. Final disposition

User explicitly approved AR-05.

AR-05 is locked with these constraints:
- K-means / feature-distance OSR remains a legitimate related-work family;
- the article does not use clustering as a strawman;
- feature geometry is described as representation-dependent, not inherently inferior;
- the DQNGuard feature-geometry selector remains a **pre-deployment surrogate-selection expert**, not the live rejector;
- confidence-space geometry is framed as complementary evidence;
- the present RQ3 evidence must establish complementarity;
- no unmeasured K-means energy/runtime inferiority claim;
- no new K-means experiment before the initial draft.

The question of adding a direct K-means runtime baseline after the first draft is moved to the durable advisor-question queue.
