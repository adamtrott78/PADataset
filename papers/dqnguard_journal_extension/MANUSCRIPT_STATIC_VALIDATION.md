# Manuscript static validation — first complete draft

**Source commit before CI setup:** 7da3be3e01a62d8452e20d18ba4323551b8de63c

## Static LaTeX/source checks

Performed against the exact journal manuscript source:

- citation uses: 23;
- unique citation keys: 13;
- missing bibliography keys: **0**;
- LaTeX labels: 43;
- missing ref/eqref targets: **0**;
- duplicate labels: **0**;
- unresolved manuscript TODO uses: **0**;
- wired figure PDF names: 13 individual PDF assets covering F1–F8;
- wired generated tables: T1 and T2.

F8 is retained in the first complete draft as the replication-level choice diagnostic; T3 and T4 remain page-pressure candidates.

## Evidence/provenance checks

The first draft is grounded in the canonical 120-direction table, six-rep Target–Surrogate summary, 30-group selector outcomes, cross-fitted B/C gate decisions/summary, and recovered Rule-A definition.

The historical MILCOM evidence partition remains explicitly distinct from the expanded journal evidence.

## Runtime-build status

Workspace Shell build execution was attempted against the current manuscript head and failed closed with TASK_SHA_MISMATCH because the durable task projection is stale. This is an authority/projection blocker, not evidence of a LaTeX source failure.

A narrow GitHub-hosted manuscript CI workflow is added at .github/workflows/dqnguard-journal-manuscript.yml. It regenerates F1–F8/T1–T4 from tracked evidence, rejects unresolved section TODOs, compiles the exact IEEE journal source, fails on unresolved citation/reference warnings, records the PDF SHA-256, and uploads the PDF/log/BibTeX output.

## CI trigger note

The manuscript-build workflow was installed in the preceding commit. This follow-up commit touches the journal workspace after the workflow exists, providing an unambiguous push trigger for GitHub Actions.
