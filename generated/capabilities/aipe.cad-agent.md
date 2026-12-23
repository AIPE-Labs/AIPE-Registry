# AIPE CAD Agent

Parametric FreeCAD geometry for power-converter transformers, plate-fin heat sinks, liquid cold plates and full converter assemblies, with STEP/FCStd export, mesh metadata and interference/clearance checks driven by JSON parameters in SI units.

Stage: **graduated**, release `v0.3.0`. Group: design flow.

Repository: https://github.com/AIPE-Labs/AIPE-CAD-Agent. Licence: `MIT`. Validation: `tested`.

Capabilities: parametric-transformer-cad, heat-sink-cad, cold-plate-cad, converter-assembly-cad, cad-interference-clearance-check.

How to start:

- Install: `python -m pip install "aipe-cad @ git+https://github.com/AIPE-Labs/AIPE-CAD-Agent@v0.3.0"`
- Needs, not installed by the command above: python>=3.10
- Needs, not installed by the command above: git (the package is installed from its release tag, not from PyPI)
- Needs, not installed by the command above: FreeCAD 1.x providing freecadcmd, only for build, check and example (CI uses 1.1.3 from conda-forge; pip cannot install it)
- Self-test: `aipe-cad self-test` (verified 2026-12-23)
- First command: `aipe-cad describe`
- Documentation: https://github.com/AIPE-Labs/AIPE-CAD-Agent/blob/v0.3.0/docs/agent-interface.md

Tasks:

- Build a transformer model (E-core, bobbin, windings) as STEP and FreeCAD files from SI-unit parameters (`parametric-transformer-cad`). Usual next step: `aipe.pcb-agent`, `aipe.workflows`.
- Build a plate-fin heat sink with mounted TO-247 devices as STEP and FreeCAD files from SI-unit parameters (`heat-sink-cad`). Usual next step: `aipe.pcb-agent`, `aipe.workflows`.
- Build a liquid cold plate with its coolant volume as STEP and FreeCAD files from SI-unit parameters (`cold-plate-cad`). Usual next step: `aipe.pcb-agent`, `aipe.workflows`.
- Place cooling, transformer, boards and connectors on a chassis and get the mass and envelope of the converter (`converter-assembly-cad`). Usual next step: `aipe.pcb-agent`, `aipe.workflows`.
- Check a generated model for interference between parts and for air clearance between electrical nets (`cad-interference-clearance-check`).

Used by (derived from declared dependencies): `aipe.workflows`.

- [CadQuery](https://cadquery.readthedocs.io/): open_source; optional; interfaces: python.
- [FreeCAD](https://www.freecad.org/): open_source; required; interfaces: cli, python.
- [Python](https://www.python.org/): open_source; required; interfaces: cli, python.
- Limitation: Illustrative parametric models for layout, mass and clearance studies; not manufacturable designs and no DFM claims.
- Limitation: Windings are homogenised annular bodies with layer thickness derived from wire data; individual turns, lead-outs and bends are not modelled.
- Limitation: Clearance is measured as straight-line or one-bend air paths with Part.Shape.distToShape; creepage along insulating surfaces is not traced and conductors fully enclosed in insulation are reported for review.
- Limitation: Required clearance and creepage values are caller inputs; no compliance with any standard is asserted.
- Limitation: TDK E65/32/27 and Wolfspeed TO-247-4L dimensions are nominal values transcribed from the cited data sheets and must be verified against the current revisions.
- Limitation: Supported constructions only: E-core pairs with bobbin windings, extruded plate-fin heat sinks, serpentine cold plates, TO-247-style devices; no planar magnetics, power modules, busbars, capacitors or enclosure (docs/scope-and-scaling.md).
- Limitation: No Engineering State adapter in this repository: the documented mapping (docs/engineering-state-mapping.md) is executed by AIPE-Workflows, which writes the parameter files and records the results in the state.
- [Documentation: README.md](https://github.com/AIPE-Labs/AIPE-CAD-Agent/blob/fc5f8980e93d13b066be1aadcf3014843e2278fe/README.md)
- [Documentation: docs/agent-interface.md](https://github.com/AIPE-Labs/AIPE-CAD-Agent/blob/fc5f8980e93d13b066be1aadcf3014843e2278fe/docs/agent-interface.md)
- [Documentation: docs/engineering-state-mapping.md](https://github.com/AIPE-Labs/AIPE-CAD-Agent/blob/fc5f8980e93d13b066be1aadcf3014843e2278fe/docs/engineering-state-mapping.md)
- [Documentation: docs/parameters.md](https://github.com/AIPE-Labs/AIPE-CAD-Agent/blob/fc5f8980e93d13b066be1aadcf3014843e2278fe/docs/parameters.md)
- [Documentation: docs/outputs-and-checks.md](https://github.com/AIPE-Labs/AIPE-CAD-Agent/blob/fc5f8980e93d13b066be1aadcf3014843e2278fe/docs/outputs-and-checks.md)
- [Documentation: docs/scope-and-scaling.md](https://github.com/AIPE-Labs/AIPE-CAD-Agent/blob/fc5f8980e93d13b066be1aadcf3014843e2278fe/docs/scope-and-scaling.md)
- [Documentation: docs/validation.md](https://github.com/AIPE-Labs/AIPE-CAD-Agent/blob/fc5f8980e93d13b066be1aadcf3014843e2278fe/docs/validation.md)
- [Documentation: examples/dab-10kw/README.md](https://github.com/AIPE-Labs/AIPE-CAD-Agent/blob/fc5f8980e93d13b066be1aadcf3014843e2278fe/examples/dab-10kw/README.md)
