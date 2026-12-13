# Provenance and Reuse of a Historical Active Inference Literature Archive

A dataset and method note for Knowledge-Engineering. [Pinned source tree](https://github.com/ActiveInferenceInstitute/Knowledge-Engineering/tree/9aee1d311977dd4ec7a811e21862d9cb526a53a5).

- [Abstract](00_abstract.md)
- [Introduction](01_introduction.md)
- [Methods](02_methods.md)
- [Results and limitations](03_results_and_limitations.md)
- [Discussion](04_discussion.md)
- [Bibliography](references.bib)

## Render and validate

Use a clean checkout named `Knowledge-Engineering` and the [pinned docxology renderer](https://github.com/docxology/template/tree/87704feae0a4490ef7dad9c931d268e8c30273c2).
Install Git, uv, Pandoc, XeLaTeX, and the packages listed in the
[template setup guide](https://github.com/docxology/template/blob/87704feae0a4490ef7dad9c931d268e8c30273c2/docs/guides/startup-and-setup.md).
Run from the root of the source checkout.

```sh
source_checkout="$(pwd -P)"
source_name="${source_checkout##*/}"
renderer_checkout="$(mktemp -d)/template"
git init "$renderer_checkout"
git -C "$renderer_checkout" fetch --depth=1 https://github.com/docxology/template.git 87704feae0a4490ef7dad9c931d268e8c30273c2
git -C "$renderer_checkout" checkout --detach FETCH_HEAD

cd "$renderer_checkout"
uv sync --locked
mkdir -p projects/working
ln -s "$source_checkout" "projects/working/$source_name"
uv run --no-sync python scripts/pipeline/stage_03_render.py --project "working/$source_name"
uv run --no-sync python scripts/pipeline/stage_04_validate.py --project "working/$source_name"
```

Stage 3 writes the combined PDF to `output/pdf/Knowledge-Engineering_combined.pdf` in
the source checkout. Stage 4 records its verdict in
`output/reports/validation_report.md`. The source and artifact bindings are
recorded in `output/reports/rendered_provenance.json`. Use a disposable
checkout to keep the generated files separate from source edits.

## Cover artwork

The [provenance ledger](../archive/provenance.md) identifies the two tables. Compare their distinct `COGSEC_ID` values. All 257 metadata keys occur in the mapping. Only key 66 occurs in the mapping alone. A key match establishes a link between records. It says nothing about whether the paper itself is locally available.

The [editable vector](cover.svg) and [print image](cover.png) form the cover. The template reads the print image via `paper.cover` in `config.yaml`. To update it after editing the vector, run `rsvg-convert --width 2400 --output cover.png cover.svg` from this directory. Check the image and author line on the first physical page after rendering.
