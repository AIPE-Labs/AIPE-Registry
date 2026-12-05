# AIPE PCB Agent

Reproducible KiCad 10 automation for power-electronics PCBs - deterministic hierarchical schematic and footprint-library generation from a shared part model, native board construction with courtyard- and insulation-aware placement, a reusable grid router, native kicad-cli ERC/DRC and export wrappers with hashed manifests, geometric layout checkers, a reference-derived engineering knowledge base, and requirement-file-driven generators (SiC buck V1-V3 and the 10 kW DAB three-board set).

Stage: **graduated**, release `v0.2.1`. Group: design flow.

Repository: https://github.com/AIPE-Labs/AIPE-PCB-Agent. Licence: `MIT`. Validation: `tested`.

Capabilities: kicad-schematic-generation, kicad-footprint-library-preparation, kicad-board-placement, grid-routing, native-erc-drc-verification, manufacturing-export-manifests, pcb-layout-metrics, insulation-coordination-rules, power-electronics-knowledge-retrieval, requirement-driven-pcb-generation.

How to start:

- Not ready to start with one command. Missing in the manifest: `quickstart.install`, `quickstart.self_test`.

- [KiCad 10 (kicad-cli, pcbnew Python)](https://www.kicad.org/): open_source; required; interfaces: cli, python.
- [Python](https://www.python.org/): open_source; required; interfaces: python, cli.
- Limitation: Tested means: the unit tests (pytest), run in CI both without KiCad and on a runner with KiCad 10 where no KiCad-dependent test may skip, plus the DAB boards regenerated from their requirement files in CI with native kicad-cli ERC/DRC; nothing has been fabricated, energised or measured.
- Limitation: Zero native ERC/DRC findings are statements about the generated files under the recorded rule set; they establish neither electrical safety nor insulation compliance nor manufacturability. Insulation-coordination values are IEC 60664-1 reference inputs labelled to-be-reviewed.
- Limitation: Routing is a deterministic grid-router proposal; incomplete routings are reported as unresolved connections and remain visible in the DRC reports (see docs/dab-10kw/review-report.md for the DAB-V1 status).
- Limitation: Several pin tables and the controlCARD contact map of the DAB-V1 example are transcribed assumptions recorded in automation/dab_v1/parts.py and examples/dab-10kw/requirements/interfaces.yaml.
- [Documentation: README.md](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/2d2f539e2bf4c0e3d98a116f4f208ad29ea43942/README.md)
- [Documentation: docs/architecture.md](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/2d2f539e2bf4c0e3d98a116f4f208ad29ea43942/docs/architecture.md)
- [Documentation: docs/agent-workflow.md](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/2d2f539e2bf4c0e3d98a116f4f208ad29ea43942/docs/agent-workflow.md)
- [Documentation: docs/pcb-design-rules.md](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/2d2f539e2bf4c0e3d98a116f4f208ad29ea43942/docs/pcb-design-rules.md)
- [Documentation: docs/knowledge-system.md](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/2d2f539e2bf4c0e3d98a116f4f208ad29ea43942/docs/knowledge-system.md)
- [Documentation: docs/agent-interface.md](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/2d2f539e2bf4c0e3d98a116f4f208ad29ea43942/docs/agent-interface.md)
- [Documentation: docs/scope-and-limits.md](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/2d2f539e2bf4c0e3d98a116f4f208ad29ea43942/docs/scope-and-limits.md)
- [Documentation: docs/dab-10kw/architecture-review.md](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/2d2f539e2bf4c0e3d98a116f4f208ad29ea43942/docs/dab-10kw/architecture-review.md)
- [Documentation: docs/dab-10kw/review-report.md](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/2d2f539e2bf4c0e3d98a116f4f208ad29ea43942/docs/dab-10kw/review-report.md)
- [Documentation: examples/dab-10kw/README.md](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/2d2f539e2bf4c0e3d98a116f4f208ad29ea43942/examples/dab-10kw/README.md)
