# Methods

The study read the provenance ledger, archive inventory, stored notebook and PDF script documentation at the cited revision. Artifacts were classified by what is preserved: a fixed export, a producer, or an input required from outside the archive. We treated keys such as PMID, DOI and COGSEC_ID as source-specific identifiers and looked for the explicit mapping supplied by the archive before assuming correspondence.

For the PDF path, we traced the project documentation from parameter data through PDF loading, normalization, non-overlapping substring counting and CSV export. For the notebook, we traced the combination of live Entrez retrieval with local CSV input. The review neither called Entrez nor regenerated an archive artifact.
