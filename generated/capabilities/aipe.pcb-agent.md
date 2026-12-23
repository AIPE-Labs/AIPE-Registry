# AIPE PCB Agent

Reproducible KiCad 10 automation for power-electronics PCBs - deterministic hierarchical schematic and footprint-library generation from a shared part model, native board construction with courtyard- and insulation-aware placement, a reusable grid router, native kicad-cli ERC/DRC and export wrappers with hashed manifests, geometric layout checkers, a reference-derived engineering knowledge base, and requirement-file-driven generators (SiC buck V1-V3 and the 10 kW DAB three-board set).

Stage: **graduated**, release `v0.4.1`. Group: design flow.

Repository: https://github.com/AIPE-Labs/AIPE-PCB-Agent. Licence: `MIT`. Validation: `tested`.

Capabilities: kicad-schematic-generation, kicad-footprint-library-preparation, kicad-board-placement, grid-routing, native-erc-drc-verification, manufacturing-export-manifests, pcb-layout-metrics, insulation-coordination-rules, power-electronics-knowledge-retrieval, requirement-driven-pcb-generation.

How to start:

- Install: `python -m pip install "aipe-pcb-agent @ git+https://github.com/AIPE-Labs/AIPE-PCB-Agent@v0.4.1"`
- Needs, not installed by the command above: python>=3.10
- Needs, not installed by the command above: git (the package is installed from its release tag, not from PyPI)
- Needs, not installed by the command above: a clone of this repository at the tag, for the board generators, the knowledge base and the tests (the wheel carries the code and the DAB requirement files, not examples/ or knowledge/)
- Needs, not installed by the command above: KiCad 10 with kicad-cli, only for generating boards and running ERC, DRC and exports (pip cannot install it; on Ubuntu 24.04 automation/setup/install_kicad_ubuntu.sh does)
- Self-test: `aipe-pcb self-test` (verified 2026-12-23)
- First command: `aipe-pcb describe`
- Documentation: https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/v0.4.1/docs/agent-interface.md

Tasks:

- Generate the three boards of a 10 kW dual-active-bridge converter as KiCad 10 projects from requirement files (`requirement-driven-pcb-generation`). Usual next step: `aipe.workflows`.
- Make the generated boards carry the MOSFETs chosen by a design run, refused when a rating is below the bus voltage (`requirement-driven-pcb-generation`). Usual next step: `aipe.workflows`.
- Run KiCad ERC and DRC on a generated board and get the finding counts with hashed reports (`native-erc-drc-verification`). Usual next step: `aipe.workflows`.
- Look up the clearance and creepage spacing the board rules use for a working voltage (`insulation-coordination-rules`).
- Find engineering rules and reference-design lessons for a power-electronics layout question (`power-electronics-knowledge-retrieval`).

Used by (derived from declared dependencies): `aipe.workflows`.

- [KiCad 10 (kicad-cli, pcbnew Python)](https://www.kicad.org/): open_source; required; interfaces: cli, python.
- [Python](https://www.python.org/): open_source; required; interfaces: python, cli.
- Limitation: Tested means: the unit tests (pytest), run in CI both without KiCad and on a runner with KiCad 10 where no KiCad-dependent test may skip, plus the DAB boards regenerated from their requirement files in CI with native kicad-cli ERC/DRC; nothing has been fabricated, energised or measured.
- Limitation: Zero native ERC/DRC findings are statements about the generated files under the recorded rule set; they establish neither electrical safety nor insulation compliance nor manufacturability. Insulation-coordination values are IEC 60664-1 reference inputs labelled to-be-reviewed.
- Limitation: Routing is a deterministic grid-router proposal; incomplete routings are reported as unresolved connections and remain visible in the DRC reports (see docs/dab-10kw/review-report.md for the DAB-V1 status).
- Limitation: The wheel installs one top-level Python package named automation; the name is generic, so install it into an environment of its own. From the installed wheel: self-test, describe, doctor, new-project and summary without KiCad; build and verify with KiCad 10 on the machine. The knowledge base and the tests need a clone of the repository.
- Limitation: Several pin tables and the controlCARD contact map of the DAB-V1 example are transcribed assumptions recorded in automation/dab_v1/parts.py and examples/dab-10kw/requirements/interfaces.yaml.
- [Documentation: README.md](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/b20ae9ebc4bcb076524dca0d722154b1f491782b/README.md)
- [Documentation: docs/architecture.md](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/b20ae9ebc4bcb076524dca0d722154b1f491782b/docs/architecture.md)
- [Documentation: docs/agent-workflow.md](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/b20ae9ebc4bcb076524dca0d722154b1f491782b/docs/agent-workflow.md)
- [Documentation: docs/pcb-design-rules.md](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/b20ae9ebc4bcb076524dca0d722154b1f491782b/docs/pcb-design-rules.md)
- [Documentation: docs/knowledge-system.md](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/b20ae9ebc4bcb076524dca0d722154b1f491782b/docs/knowledge-system.md)
- [Documentation: docs/agent-interface.md](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/b20ae9ebc4bcb076524dca0d722154b1f491782b/docs/agent-interface.md)
- [Documentation: CHANGELOG.md](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/b20ae9ebc4bcb076524dca0d722154b1f491782b/CHANGELOG.md)
- [Documentation: docs/scope-and-limits.md](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/b20ae9ebc4bcb076524dca0d722154b1f491782b/docs/scope-and-limits.md)
- [Documentation: docs/dab-10kw/architecture-review.md](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/b20ae9ebc4bcb076524dca0d722154b1f491782b/docs/dab-10kw/architecture-review.md)
- [Documentation: docs/dab-10kw/review-report.md](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/b20ae9ebc4bcb076524dca0d722154b1f491782b/docs/dab-10kw/review-report.md)
- [Documentation: examples/dab-10kw/README.md](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/b20ae9ebc4bcb076524dca0d722154b1f491782b/examples/dab-10kw/README.md)
