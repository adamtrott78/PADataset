# Initial Draft Status

## Completed

- Abstract and eight-section IEEE journal manuscript drafted.
- Locked terminology, comparison units, experiment design, and headline values propagated.
- Figure 1 retained as the locked hero figure and introduced before its float.
- Figures 2--4 reduced to a compact evidence sequence and specified for reproducible generation.
- Tables I--II specified from canonical result files.
- Citation keys and internal LaTeX references checked locally; no missing keys or labels were found.

## Deliberately deferred to the final audit

- Sentence-level prose and transition refinement.
- Full claim-to-source verification and bibliography normalization.
- Advisor-gated decisions: KR discussion during training, exact extension-distinctness wording relative to the MILCOM paper, and the final amount of operational framing.
- Figure-by-figure visual audit after generation.
- IEEE page-layout tuning and strategic compression after advisor feedback.
- Final dataset DOI/archival availability wording.

## Page policy

The hard submission limit is 12 pages including references. Allow the first composed draft to expand only as needed, aiming below 12.25 pages and never accepting 12.5 pages or more. After the first advisor critique, compress strategically to exactly 12 pages where possible. Compression must first remove redundancy, shorten captions/transitions, and consolidate evidence; it must not weaken the central argument or hide limitations.

## Build state

The prose is ready for composition, but the new Figure 2--4 assets and Table I--II fragments do not yet exist under their final filenames. Figure 1's reproducible TikZ source is present as `figures/hero_dqnguard_geometry_pipeline_v4.tex`; the matching PDF must be compiled or supplied. Therefore the current package is not expected to compile successfully until those assets are generated.
