# Documentation index

Flat index of this repository's long-lived documentation. `README.md` in each
directory is that directory's user-facing guide; this page lists them in one
place. Generated pages are marked as such and are refreshed by a script.

## Entry points

- [README.md](../README.md) — repository overview, contents table, citation, license.
- [AGENTS.md](../AGENTS.md) — agent-facing layout, change rules, verification.
- [CONTRIBUTING.md](../CONTRIBUTING.md) — contribution, provenance, and data-preservation rules.
- [CITATION.cff](../CITATION.cff) — machine-readable citation metadata (Zenodo DOI).

## Documentation hub

- [docs/README.md](README.md) — hub: guides, gate, and the recorded gate failure mode.
- [docs/archive/index.md](archive/index.md) — the same map rendered as guide and reference tables.
- [docs/RUN_GUIDE.md](RUN_GUIDE.md) — gate entry point, arms, CI jobs, GNN pin.
- [docs/gate-timings.md](gate-timings.md) — **generated** per-arm wall times.
- [docs/workflows/publishing.md](workflows/publishing.md) — member migration, canonical contract pointer, and artifact digests.
- [docs/workflows/record-identity.schema.json](workflows/record-identity.schema.json) — digest-pinned canonical Publishing identity schema.

## Guides

- [docs/operations/quickstart.md](operations/quickstart.md) — browse the archive, run the PubMed notebook, run the PDF extractor.
- [docs/archive/provenance.md](archive/provenance.md) — per-dataset inventory: formats, dates, sizes, caveats.
- [docs/archive/architecture.md](archive/architecture.md) — how the literature-analysis components relate.

## Area guides

- [Literature_Analysis/README.md](../Literature_Analysis/README.md) — folder-level guide to the four literature-analysis subareas.
- [Literature_Analysis/PDF_Scrape/README.md](../Literature_Analysis/PDF_Scrape/README.md) — keyword counting inputs, invocation, dependencies.
- [Literature_Analysis/Pubmed_to_Coda/README.md](../Literature_Analysis/Pubmed_to_Coda/README.md) — PubMed notebook, inputs, outputs, provenance.
- [Literature_Analysis/ResearchRabbit/README.md](../Literature_Analysis/ResearchRabbit/README.md) — ResearchRabbit export inventory.
- [Literature_Analysis/CitationSearch_PublishOrPerish/README.md](../Literature_Analysis/CitationSearch_PublishOrPerish/README.md) — Publish-or-Perish export inventory.
- [Ontology_Snapshot/README.md](../Ontology_Snapshot/README.md) — ontology term and definition snapshots.

## Continuous integration

- [.github/WORKFLOWS.md](../.github/WORKFLOWS.md) — workflow, gate scripts, Dependabot, pin file.
- [.github/GNN.md](../.github/GNN.md) — what the pinned GNN conformance arm validates.
- [.github/gnn-pin.json](../.github/gnn-pin.json) — the `gnn-importer-pin/v1` pin.

## InstituteOS sidecar

- [.aii/README.md](../.aii/README.md) — sidecar metadata overview.
- [.aii/docs/INTEGRATION.md](../.aii/docs/INTEGRATION.md) — integration notes and portable tasks.
- [.aii/docs/README.md](../.aii/docs/README.md) — sidecar documentation index.

## Audit trail

- [TO-DO.md](../TO-DO.md) — scoped findings and their completion state.
- [REVIEW_LOG_2026-08-02.md](../REVIEW_LOG_2026-08-02.md) — dated review and verification record.

## Manuscript

- [Source and render instructions](manuscript/README.md)

## Documentation areas

- [Research archive and data provenance](archive/README.md)
- [Reusing and validating the archive](operations/README.md)

## Section sources and maintenance guides

- [Research archive and data provenance guidance](archive/AGENTS.md)
- [Abstract](manuscript/00_abstract.md)
- [Introduction](manuscript/01_introduction.md)
- [Methods](manuscript/02_methods.md)
- [Results and limitations](manuscript/03_results_and_limitations.md)
- [Discussion](manuscript/04_discussion.md)
- [References](manuscript/99_references.md)
- [Manuscript guidance](manuscript/AGENTS.md)
- [LaTeX preamble](manuscript/preamble.md)
- [Reusing and validating the archive guidance](operations/AGENTS.md)
