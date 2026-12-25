# `.github/`

- [`workflows/ci.yml`](workflows/ci.yml) — CI: two jobs, `docs and scripts`
  (`python .github/scripts/gate.py fast`) and `gnn conformance (pinned)`
  (`python .github/scripts/gate.py gnn --install`). The workflow holds no check
  body of its own.
- [`scripts/gate.py`](scripts/gate.py) — the repository gate entry point: one
  command per arm (`links`, `python`, `notebooks`, `checkpoints`, `archive`,
  `tests`, `gnn`, `fast`, `full`, `timings`). Run
  `python .github/scripts/gate.py --list`.
- [`scripts/archive_checks.py`](scripts/archive_checks.py) — the dependency-free
  archive checks (relative Markdown links, tracked-Python compilation, notebook
  JSON and committed outputs, tracked Jupyter checkpoints).
- [`scripts/gnn_conformance.py`](scripts/gnn_conformance.py) — pin validation, guarded parser execution, and tracked-sketch/exemplar conformance.
- [`scripts/gnn_runtime.py`](scripts/gnn_runtime.py) — pre-import reviewed-bootstrap/full-manifest admission and explicit installed/source lifetime.
- [`gnn/gnn_bootstrap.py`](gnn/gnn_bootstrap.py), [`gnn/v6.0.0-fe5f9cc0-source-manifest.json`](gnn/v6.0.0-fe5f9cc0-source-manifest.json) — exact independently approved producer artifacts, not a local validator fork.
- [`scripts/tests/`](scripts/tests/) — dependency-free gate contracts and controlled CSV/text scraper regressions. PDF fixtures replace extraction; controlled parser fixtures do not qualify installed provenance.
- [`dependabot.yml`](dependabot.yml) — dependency update configuration.
- [`gnn-pin.json`](gnn-pin.json) — the `gnn-importer-pin/v1` pin used by the
  conformance arm: repository, tag `v6.0.0`, revision
  `fe5f9cc0d717e71e3855e0029843da4cc98ef3d4`, recorded `2026-12-06`.
- [`GNN.md`](GNN.md) — what the pinned GNN conformance arm parses.

Arms, job commands, and measured wall times are documented in
[`../docs/RUN_GUIDE.md`](../docs/RUN_GUIDE.md) and the generated
[`../docs/gate-timings.md`](../docs/gate-timings.md).

Repository change rules and conventions are in [`../AGENTS.md`](../AGENTS.md);
the documentation hub is [`../docs/archive/index.md`](../docs/archive/index.md).
