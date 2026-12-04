# Publication decisions still requiring approval

Status: **decision record only; no publication authority is granted here**.

The technical release surface is prepared up to the rights-holder/publication boundary. The first dataset unit is the 360-file DQNGuard feature-cache derivative at L=16,384 (78,583,098,208 bytes), explicitly not raw RF data.

## 1. Code license

The repository currently has no code license.

**Proposed default for approval:** MIT, if consistent with UMass Dartmouth/project ownership and contributor obligations.

Alternatives such as BSD-3-Clause or Apache-2.0 can be used instead if required by institutional or contributor policy. This repository does not treat a recommendation as approval.

## 2. Dataset/content license

The feature-cache payload needs its own approved dataset/content license.

**Proposed default for approval:** CC BY 4.0, represented in current Kaggle metadata as `CC-BY-4.0`, if the rights holders approve attribution-based redistribution.

Kaggle's current dataset metadata documentation was checked on 2026-12-04; `CC-BY-4.0` is an accepted dataset license token. Other supported terms may be selected if required by institutional/data policy.

## 3. Citation authorship

A syntactically staged candidate is at `docs/public_release/CITATION_CANDIDATE.cff`.

It currently mirrors the DQNGuard archival-paper author order:

1. Adam Trott
2. Cameron Popillo
3. Nathaniel D. Bastian
4. Roulin Zhou
5. Gokhan Kul

This list is **not yet asserted as the final software/dataset authorship list**. Confirm whether the repository/data release should use all five paper authors or a different contributor/maintainer set.

No DOI is invented. A preferred archival-paper citation should be added only from issued bibliographic metadata.

## 4. Kaggle identity

Proposed dataset slug:

`padataset-dqnguard-feature-cache-16384`

The owner may be a personal Kaggle account or an organization. Final `owner/slug` must be supplied or confirmed before the metadata template can become publishable.

## 5. Final external publication

Even after metadata is complete, the following remain explicit authorization boundaries:

- creating/publishing the GitHub release/tag;
- changing repository visibility;
- creating/publishing the Kaggle dataset.

Preparation, staging, hashing, and validation do not imply authority for those actions.
