# AIPE Workflows

System-level engineering workflow engine executing typed, checkpointed task graphs over AIPE specialist capabilities (electrical design with circuit simulation, thermal and magnetics design, semiconductor and magnetics databases, field simulation, CAD and PCB agents), with local tool qualification, Engineering State provenance, cross-module feedback iterations, verification gates and report assembly; first benchmark is the simulation-driven 10 kW dual-active-bridge converter.

Stage: **graduated**, release `v0.5.1`. Group: design flow.

Repository: https://github.com/AIPE-Labs/AIPE-Workflows. Licence: `MIT`. Validation: `tested`.

Capabilities: engineering-workflow-execution, workflow-task-graph, capability-discovery-client, environment-tool-qualification, engineering-state-provenance, verification-gate-ledger, engineering-report-assembly, workflow-run-comparison.

How to start:

- Install: `python -m pip install "aipe-workflows[simulation,plot] @ git+https://github.com/AIPE-Labs/AIPE-Workflows@v0.5.1"`
- Needs, not installed by the command above: python>=3.10
- Needs, not installed by the command above: git (the package is installed from its release tag, not from PyPI)
- Needs, not installed by the command above: only for `run`, not for install, self-test, describe or plan: the specialist packages, each installed from its release tag (docs/usage.md lists them; pip does not bring them with this package)
- Needs, not installed by the command above: only for the circuit tasks of `run`: ngspice; for the field tasks: Gmsh (Python wheel) and Elmer FEM; for the CAD tasks: FreeCAD providing freecadcmd; for the PCB tasks: KiCad 10 and AIPE-PCB-Agent 0.4.1 or newer in an environment of its own (its `aipe-pcb` script on PATH or in AIPE_PCB_CLI). A task whose tool is absent is reported as not executed
- Needs, not installed by the command above: only for validating Engineering States during `run` and `verify`: a checkout of AIPE-Core (--core)
- Self-test: `aipe-workflows self-test` (verified 2026-12-23)
- First command: `aipe-workflows describe`
- Documentation: https://github.com/AIPE-Labs/AIPE-Workflows/blob/v0.5.1/AGENTS.md
- Documentation: https://github.com/AIPE-Labs/AIPE-Workflows/blob/v0.5.1/docs/usage.md

Tasks:

- See which tasks of the 10 kW dual-active-bridge design workflow could run with what is installed, and why not (`workflow-task-graph`).
- Find which circuit, field, CAD and PCB tools are installed and pass a small qualification test (`environment-tool-qualification`).
- Run a converter design workflow from a specification to a checkpointed run record with hashed results (`engineering-workflow-execution`).
- Compare two workflow runs value by value within a stated relative tolerance (`workflow-run-comparison`).
- Assemble a review report of a run with results, gate statuses and the tasks that were not executed (`engineering-report-assembly`).

- [Elmer FEM](https://github.com/ElmerCSC/elmerfem): open_source; optional; interfaces: cli, sif.
- [FreeCAD](https://www.freecad.org/): open_source; optional; interfaces: cli, python.
- [Gmsh](https://gmsh.info/): open_source; optional; interfaces: python, cli.
- [KiCad](https://www.kicad.org/): open_source; optional; interfaces: cli.
- [ngspice](https://ngspice.sourceforge.io/): open_source; optional; interfaces: cli.
- [Python](https://www.python.org/): open_source; required; interfaces: cli, python.
- Limitation: Continuous integration executes 15 of the 18 DAB tasks on a clean Linux runner against tagged releases on every push (requirements, analytical SPS, ngspice Levels 1 and 2 with the convergence check, control baseline, waveform-informed magnetics, device screening and losses, cooling comparison and heat-sink screening, Gmsh/Elmer window and heat-sink FEM, FreeCAD transformer and heat-sink geometry, and two partial PCB builds with AIPE-PCB-Agent v0.4.1 and KiCad 10). A partial PCB build places the devices this run selected and runs ERC; it is not a board: nothing is routed and no DRC is run.
- Limitation: The three routed-board tasks are long-running (40 to 100 minutes per board), are not started by a normal run and are built in a weekly CI workflow. No board is clean yet: each has open connections, so its task fails with the counts and the cad_pcb gate is not passed. Only the bridge MOSFETs of the boards follow the run; track and pour widths, gate drive, spacing classes, heat sink and magnetics on the boards are AIPE-PCB-Agent's requirement-file values. Routed-board results are not in the Linux reference and are not compared with stored values (the control board's routing counts depend on machine speed).
- Limitation: `aipe-workflows self-test` exercises the engine alone on a built-in three-task graph (planning, execution, checkpoints, artifact hashes, gates, not-executed reporting, input change, run comparison). It calls no specialist capability and no circuit, field, CAD or PCB tool, validates no Engineering State against AIPE-Core unless a checkout is present, and shows nothing about any result of the DAB workflow.
- Limitation: Elmer FEM in CI is a rolling nightly package that cannot be pinned; its version is recorded with every run and the FEM results are checked within the mesh-convergence spread, not bit for bit.
- Limitation: CFD, manufacturer SPICE models (Level 3), measurement and hardware stages are not part of the task graph.
- Limitation: Specialist results are analytical correlations, manufacturer data or executed numerical models with stated validity ranges; none is a measured value.
- Limitation: A completed workflow run establishes software and simulation gates only; engineering review, experimental measurement and hardware qualification are separate statuses that this engine never asserts.
- Limitation: Capability discovery reads manifests as data; it does not execute connectors or install software.
- [Documentation: README.md](https://github.com/AIPE-Labs/AIPE-Workflows/blob/e0d11fb5dc48f56d6843c7e042d74b1f6ca423d8/README.md)
- [Documentation: AGENTS.md](https://github.com/AIPE-Labs/AIPE-Workflows/blob/e0d11fb5dc48f56d6843c7e042d74b1f6ca423d8/AGENTS.md)
- [Documentation: docs/usage.md](https://github.com/AIPE-Labs/AIPE-Workflows/blob/e0d11fb5dc48f56d6843c7e042d74b1f6ca423d8/docs/usage.md)
- [Documentation: docs/reproducibility.md](https://github.com/AIPE-Labs/AIPE-Workflows/blob/e0d11fb5dc48f56d6843c7e042d74b1f6ca423d8/docs/reproducibility.md)
- [Documentation: docs/architecture.md](https://github.com/AIPE-Labs/AIPE-Workflows/blob/e0d11fb5dc48f56d6843c7e042d74b1f6ca423d8/docs/architecture.md)
- [Documentation: docs/execution-envelope.md](https://github.com/AIPE-Labs/AIPE-Workflows/blob/e0d11fb5dc48f56d6843c7e042d74b1f6ca423d8/docs/execution-envelope.md)
- [Documentation: src/aipe_workflows/definitions/converter_dab/README.md](https://github.com/AIPE-Labs/AIPE-Workflows/blob/e0d11fb5dc48f56d6843c7e042d74b1f6ca423d8/src/aipe_workflows/definitions/converter_dab/README.md)
- [Documentation: examples/dab-10kw/README.md](https://github.com/AIPE-Labs/AIPE-Workflows/blob/e0d11fb5dc48f56d6843c7e042d74b1f6ca423d8/examples/dab-10kw/README.md)
