# AIPE Simulation Skills

Simulation-tool usage skills for power electronics: procedural workflows for circuit simulation, control analysis, digital-control debugging, CAD packaging, PCB review and field-analysis problem setup, with an open-source default and preserved optional proprietary variants. Two small runnable examples (python-control buck loop, ngspice buck netlist) belong to skills. The executable package formerly shipped here (executed dual-active-bridge ngspice simulation, waveform analysis, control design) moved to AIPE-Electrical-Design (aipe.electrical-design) in v0.3.0.

Stage: **graduated**, release `v0.3.1`. Group: design flow.

Repository: https://github.com/AIPE-Labs/AIPE-Simulation-Skills. Licence: `MIT`. Validation: `tested`.

Capabilities: circuit-simulation-tool-usage, control-analysis-tool-usage, mechanical-packaging, pcb-power-stage-review, field-analysis-problem-setup, digital-control-debugging.

How to start:

- Install: `git clone --depth 1 --branch v0.3.1 https://github.com/AIPE-Labs/AIPE-Simulation-Skills`
- Needs, not installed by the command above: python>=3.10
- Needs, not installed by the command above: git
- Needs, not installed by the command above: the simulation tool a skill names, only when that skill is followed (ngspice, python-control, KiCad, FreeCAD, an open field solver, or a commercial tool); none is needed for the commands here
- Self-test: `python AIPE-Simulation-Skills/scripts/validate_skills.py` (verified 2026-12-13)
- First command: `python AIPE-Simulation-Skills/scripts/list_skills.py`
- Documentation: https://github.com/AIPE-Labs/AIPE-Simulation-Skills/blob/v0.3.1/README.md

Tasks:

- Follow a written procedure for a switching-converter circuit simulation in ngspice, LTspice, PLECS, SIMetrix/SIMPLIS or Simulink (`circuit-simulation-tool-usage`). Usual next step: `aipe.electrical-design`.
- Analyse an averaged converter control loop with python-control, or debug loop stability in PLECS or LTspice (`control-analysis-tool-usage`). Usual next step: `aipe.electrical-design`.
- Port and debug a converter control loop on a DSP, MCU or FPGA: ADC and PWM timing, fixed-point scaling, latency (`digital-control-debugging`).
- Choose and set up a finite-element field analysis for a converter part: physics, boundary conditions, convergence plan (`field-analysis-problem-setup`). Usual next step: `aipe.field-simulation`.
- Review a converter power-stage PCB in KiCad: current paths, gate loop, creepage, ERC and DRC evidence (`pcb-power-stage-review`). Usual next step: `aipe.pcb-agent`.
- Plan converter mechanical packaging in FreeCAD: envelope, mounting, keep-outs, interference checks (`mechanical-packaging`). Usual next step: `aipe.cad-agent`.

Used by (derived from declared dependencies): `aipe.workflows`.

- [ANSYS](https://www.ansys.com/): commercial; optional; interfaces: scripting.
- [CalculiX](https://www.calculix.de/): open_source; optional; interfaces: cli, inp.
- [COMSOL](https://www.comsol.com/): commercial; optional; interfaces: java-api, batch.
- [Elmer FEM](https://github.com/ElmerCSC/elmerfem): open_source; optional; interfaces: cli, sif.
- [FreeCAD](https://www.freecad.org/): open_source; optional; interfaces: python, cli.
- [GetDP](https://getdp.info/): open_source; optional; interfaces: cli, pro.
- [Gmsh](https://gmsh.info/): open_source; optional; interfaces: cli, python.
- [KiCad](https://www.kicad.org/): open_source; optional; interfaces: cli, ipc, python.
- [LTspice](https://www.analog.com/en/resources/design-tools-and-calculators/ltspice-simulator.html): free_proprietary; optional; interfaces: batch, netlist.
- [MATLAB / Simulink](https://www.mathworks.com/products/simulink.html): commercial; optional; interfaces: matlab, batch.
- [ngspice](https://ngspice.sourceforge.io/): open_source; optional; interfaces: cli, netlist.
- [openEMS](https://www.openems.de/): open_source; optional; interfaces: python, octave.
- [PLECS](https://www.plexim.com/plecs): commercial; optional; interfaces: scripting, xml-rpc.
- [Python](https://www.python.org/): open_source; required; interfaces: cli, python.
- [python-control](https://python-control.org/): open_source; optional; interfaces: python.
- [SIMetrix / SIMPLIS](https://www.simetrix.co.uk/): commercial; optional; interfaces: scripting, netlist.
- Limitation: Executed by this repository: the python-control buck example and one ideal ngspice buck netlist (Ubuntu CI installs ngspice 42 and fails if the test is skipped), plus skill-catalogue validation. Everything else is written procedure.
- Limitation: The quickstart self-test (scripts/validate_skills.py) checks that the thirteen skill folders, skills.json, README and version agree. A pass does not show that any simulation tool is installed or that a skill's procedure gives a correct engineering result.
- Limitation: Skills for LTspice, PLECS, MATLAB/Simulink, SIMetrix/SIMPLIS, ANSYS and COMSOL are written procedures only: this repository bundles no vendor software, models or libraries and has not executed those tools.
- Limitation: FreeCAD, KiCad, FEA solvers and MCP connectors are not executed by this repository; their skills remain procedural guidance.
- Limitation: The executed dual-active-bridge simulation, waveform analysis and control baseline that versions up to 0.2.1 contained are provided by AIPE-Electrical-Design from its v0.3.0.
- Limitation: No measurements or full Engineering State round-trip adapter claimed.
- [Documentation: README.md](https://github.com/AIPE-Labs/AIPE-Simulation-Skills/blob/6d904397292213f7650c1c6891b30ea9ef995044/README.md)
- [Documentation: docs/tool-policy.md](https://github.com/AIPE-Labs/AIPE-Simulation-Skills/blob/6d904397292213f7650c1c6891b30ea9ef995044/docs/tool-policy.md)
- [Documentation: docs/core-mapping.md](https://github.com/AIPE-Labs/AIPE-Simulation-Skills/blob/6d904397292213f7650c1c6891b30ea9ef995044/docs/core-mapping.md)
- [Documentation: docs/architecture.md](https://github.com/AIPE-Labs/AIPE-Simulation-Skills/blob/6d904397292213f7650c1c6891b30ea9ef995044/docs/architecture.md)
- [Documentation: docs/development.md](https://github.com/AIPE-Labs/AIPE-Simulation-Skills/blob/6d904397292213f7650c1c6891b30ea9ef995044/docs/development.md)
- [Documentation: skills.json](https://github.com/AIPE-Labs/AIPE-Simulation-Skills/blob/6d904397292213f7650c1c6891b30ea9ef995044/skills.json)
- [Documentation: docs/validation.md](https://github.com/AIPE-Labs/AIPE-Simulation-Skills/blob/6d904397292213f7650c1c6891b30ea9ef995044/docs/validation.md)
- [Documentation: CHANGELOG.md](https://github.com/AIPE-Labs/AIPE-Simulation-Skills/blob/6d904397292213f7650c1c6891b30ea9ef995044/CHANGELOG.md)
