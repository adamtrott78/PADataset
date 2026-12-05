# Journal-extension figure build

The publication figures under this directory should be reproducible from tracked
source. Figure 1 follows the same vector-figure pattern used by the final MILCOM
DQNGuard hero:

**standalone TikZ `.tex` → vector PDF → `\includegraphics` in the manuscript.**

## Figure 1

Authoritative source:

`hero_dqnguard_geometry_pipeline_v4.tex`

Build from `papers/dqnguard_journal_extension`:

```bash
latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error \
  -outdir=figures \
  figures/hero_dqnguard_geometry_pipeline_v4.tex
```

Expected vector output:

`figures/hero_dqnguard_geometry_pipeline_v4.pdf`

For manuscript inclusion:

```latex
\begin{figure*}[t]
    \centering
    \includegraphics[width=\textwidth]
        {../figures/hero_dqnguard_geometry_pipeline_v4.pdf}
    \caption{...}
    \label{fig:dqnguard_lifecycle}
\end{figure*}
```

The manuscript should include the compiled **PDF**, not a review PNG. PNGs are
only convenience renders for visual review.

## Overleaf package

Include both:
- the authoritative TikZ `.tex` source;
- the compiled vector `.pdf` referenced by the manuscript.

This keeps ordinary Overleaf manuscript compilation simple while preserving an
editable/reproducible source for the figure.

## Reproducibility rule

Do not hand-edit the compiled PDF or substitute an image-generation preview for
the publication asset. Any visual change must be made in the tracked TikZ source
and regenerated with the command above.

The final publication asset is accepted only after the standalone PDF is
rendered at manuscript scale and reviewed under the Figure 1 component protocol.
