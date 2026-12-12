# AIPE CAD Agent

Parametric FreeCAD geometry for power-converter transformers, plate-fin heat sinks, liquid cold plates and full converter assemblies, with STEP/FCStd export, mesh metadata and interference/clearance checks driven by JSON parameters in SI units.

Stage: **graduated**, release `v0.2.0`. Group: design flow.

Repository: https://github.com/AIPE-Labs/AIPE-CAD-Agent. Licence: `MIT`. Validation: `tested`.

Capabilities: parametric-transformer-cad, heat-sink-cad, cold-plate-cad, converter-assembly-cad, cad-interference-clearance-check.

How to start:

- Not ready to start with one command. Missing in the manifest: `quickstart.install`, `quickstart.self_test`.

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
- Limitation: No Engineering State adapter in this repository; AIPE-Workflows maps the Engineering State to parameter files in its own adapter.
- [Documentation: README.md](https://github.com/AIPE-Labs/AIPE-CAD-Agent/blob/4f5bfc32c765a20460aa499aed4c2d523d1d7a3b/README.md)
- [Documentation: docs/agent-interface.md](https://github.com/AIPE-Labs/AIPE-CAD-Agent/blob/4f5bfc32c765a20460aa499aed4c2d523d1d7a3b/docs/agent-interface.md)
- [Documentation: docs/parameters.md](https://github.com/AIPE-Labs/AIPE-CAD-Agent/blob/4f5bfc32c765a20460aa499aed4c2d523d1d7a3b/docs/parameters.md)
- [Documentation: docs/outputs-and-checks.md](https://github.com/AIPE-Labs/AIPE-CAD-Agent/blob/4f5bfc32c765a20460aa499aed4c2d523d1d7a3b/docs/outputs-and-checks.md)
- [Documentation: docs/scope-and-scaling.md](https://github.com/AIPE-Labs/AIPE-CAD-Agent/blob/4f5bfc32c765a20460aa499aed4c2d523d1d7a3b/docs/scope-and-scaling.md)
- [Documentation: docs/validation.md](https://github.com/AIPE-Labs/AIPE-CAD-Agent/blob/4f5bfc32c765a20460aa499aed4c2d523d1d7a3b/docs/validation.md)
- [Documentation: examples/dab-10kw/README.md](https://github.com/AIPE-Labs/AIPE-CAD-Agent/blob/4f5bfc32c765a20460aa499aed4c2d523d1d7a3b/examples/dab-10kw/README.md)
