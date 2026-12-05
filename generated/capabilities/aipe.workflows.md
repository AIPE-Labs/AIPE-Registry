# AIPE Workflows

System-level engineering workflow engine executing typed, checkpointed task graphs over AIPE specialist capabilities (electrical, thermal and magnetics design, simulation skills, semiconductor and magnetics databases, field simulation, CAD and PCB agents), with local tool qualification, Engineering State provenance, cross-module feedback iterations, verification gates and report assembly; first benchmark is the simulation-driven 10 kW dual-active-bridge converter.

Stage: **graduated**, release `v0.3.0`. Group: design flow.

Repository: https://github.com/AIPE-Labs/AIPE-Workflows. Licence: `MIT`. Validation: `tested`.

Capabilities: engineering-workflow-execution, workflow-task-graph, capability-discovery-client, environment-tool-qualification, engineering-state-provenance, verification-gate-ledger, engineering-report-assembly, workflow-run-comparison.

How to start:

- Not ready to start with one command. Missing in the manifest: `quickstart.install`, `quickstart.self_test`.

- [Elmer FEM](https://github.com/ElmerCSC/elmerfem): open_source; optional; interfaces: cli, sif.
- [FreeCAD](https://www.freecad.org/): open_source; optional; interfaces: cli, python.
- [Gmsh](https://gmsh.info/): open_source; optional; interfaces: python, cli.
- [KiCad](https://www.kicad.org/): open_source; optional; interfaces: cli.
- [ngspice](https://ngspice.sourceforge.io/): open_source; optional; interfaces: cli.
- [Python](https://www.python.org/): open_source; required; interfaces: cli, python.
- Limitation: Continuous integration executes 13 of the 14 DAB tasks on a clean Linux runner against tagged releases (requirements, analytical SPS, ngspice Levels 1 and 2 with the convergence check, control baseline, waveform-informed magnetics, device screening and losses, cooling comparison and heat-sink screening, Gmsh/Elmer window and heat-sink FEM, FreeCAD transformer and heat-sink geometry). The KiCad ERC/DRC task depends on AIPE-PCB-Agent, which has no tagged release; in CI it is reported as not executed. Its only evidence is the run recorded on one Windows machine on 2026-10-21 (examples/dab-10kw/results). It checks boards generated beforehand and is not driven by this run's design data.
- Limitation: Elmer FEM in CI is a rolling nightly package that cannot be pinned; its version is recorded with every run and the FEM results are checked within the mesh-convergence spread, not bit for bit.
- Limitation: CFD, manufacturer SPICE models (Level 3), measurement and hardware stages are not part of the task graph.
- Limitation: Specialist results are analytical correlations, manufacturer data or executed numerical models with stated validity ranges; none is a measured value.
- Limitation: A completed workflow run establishes software and simulation gates only; engineering review, experimental measurement and hardware qualification are separate statuses that this engine never asserts.
- Limitation: Capability discovery reads manifests as data; it does not execute connectors or install software.
- [Documentation: README.md](https://github.com/AIPE-Labs/AIPE-Workflows/blob/436d5dc8c1d6589d8380f4667e389a834fbf6e53/README.md)
- [Documentation: AGENTS.md](https://github.com/AIPE-Labs/AIPE-Workflows/blob/436d5dc8c1d6589d8380f4667e389a834fbf6e53/AGENTS.md)
- [Documentation: docs/usage.md](https://github.com/AIPE-Labs/AIPE-Workflows/blob/436d5dc8c1d6589d8380f4667e389a834fbf6e53/docs/usage.md)
- [Documentation: docs/reproducibility.md](https://github.com/AIPE-Labs/AIPE-Workflows/blob/436d5dc8c1d6589d8380f4667e389a834fbf6e53/docs/reproducibility.md)
- [Documentation: docs/architecture.md](https://github.com/AIPE-Labs/AIPE-Workflows/blob/436d5dc8c1d6589d8380f4667e389a834fbf6e53/docs/architecture.md)
- [Documentation: docs/execution-envelope.md](https://github.com/AIPE-Labs/AIPE-Workflows/blob/436d5dc8c1d6589d8380f4667e389a834fbf6e53/docs/execution-envelope.md)
- [Documentation: src/aipe_workflows/definitions/converter_dab/README.md](https://github.com/AIPE-Labs/AIPE-Workflows/blob/436d5dc8c1d6589d8380f4667e389a834fbf6e53/src/aipe_workflows/definitions/converter_dab/README.md)
- [Documentation: examples/dab-10kw/README.md](https://github.com/AIPE-Labs/AIPE-Workflows/blob/436d5dc8c1d6589d8380f4667e389a834fbf6e53/examples/dab-10kw/README.md)
