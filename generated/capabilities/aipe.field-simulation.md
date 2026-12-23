# AIPE Field Simulation

Reproducible open-source field-simulation workflows (Gmsh meshing, ElmerGrid conversion, ElmerSolver FEM) for power-electronics thermal conduction, 2-D magnetostatics and 2-D eddy currents, with analytically verified benchmarks, mesh-convergence studies, parametric transformer-window and heat-sink models with analytical-limit checks, and AIPE evidence records (SI units, tool versions, SHA-256 artifacts).

Stage: **graduated**, release `v0.3.0`. Group: design flow.

Repository: https://github.com/AIPE-Labs/AIPE-Field-Simulation. Licence: `MIT`. Validation: `tested`.

Capabilities: fem-thermal-conduction, fem-magnetostatics-2d, fem-eddy-current-2d, analytic-benchmark-verification, simulation-case-provenance.

How to start:

- Install: `python -m pip install "aipe-fieldsim[mesh,plots] @ git+https://github.com/AIPE-Labs/AIPE-Field-Simulation@v0.3.0"`
- Needs, not installed by the command above: python>=3.10
- Needs, not installed by the command above: git (the package is installed from its release tag, not from PyPI)
- Needs, not installed by the command above: Elmer FEM (ElmerSolver and ElmerGrid on PATH), for every finite-element solve - benchmark, transformer, heatsink, doctor --qualify; not for self-test and describe
- Needs, not installed by the command above: on Linux the OpenGL/X11 client libraries of the Gmsh wheel (libglu1-mesa libxcursor1 libxft2 libxinerama1 libxrender1), for meshing; not for self-test and describe
- Self-test: `aipe-fieldsim self-test` (verified 2026-12-23)
- First command: `aipe-fieldsim describe`
- Documentation: https://github.com/AIPE-Labs/AIPE-Field-Simulation/blob/v0.3.0/docs/agent-interface.md

Tasks:

- Compute the leakage and magnetising inductance of a transformer winding window by 2-D finite elements (`fem-magnetostatics-2d`). Usual next step: `aipe.cad-agent`, `aipe.workflows`.
- Compute the hot-spot temperature and thermal resistance of a plate-fin heat sink by 3-D conduction finite elements (`fem-thermal-conduction`). Usual next step: `aipe.cad-agent`, `aipe.workflows`.
- Check a Gmsh and Elmer installation against analytic benchmarks with mesh-convergence studies (`analytic-benchmark-verification`).

Used by (derived from declared dependencies): `aipe.workflows`.

- [Elmer FEM (ElmerSolver, ElmerGrid)](https://www.elmerfem.org/): open_source; required; interfaces: cli, sif.
- [Gmsh](https://gmsh.info/): open_source; required; interfaces: python, cli.
- [OpenFOAM](https://www.openfoam.com/): open_source; optional; interfaces: cli.
- [Python](https://www.python.org/): open_source; required; interfaces: python, cli.
- Limitation: Tested means: unit tests of parsers/templating/analytic formulas plus end-to-end solver tests executed on Windows 11 with Gmsh 4.15.2 and Elmer 9.0 (recorded results) and on every push in GitHub Actions on Ubuntu 24.04 with Gmsh 4.15.2 and Elmer 26.2 from the ElmerCSC PPA, where a skipped solver test fails the job; locally the solver tests skip when the tools are absent.
- Limitation: Benchmarks are verified against closed-form solutions only; the transformer leakage inductance and the heat-sink temperature rise are each checked against one analytical limit and by mesh refinement; the magnetising inductance and the winding-loss factors have no reference. No measured validation of any transformer or heat-sink result.
- Limitation: The models assume an E-type shell core with concentric wound windings and an extruded plate-fin sink with a supplied uniform film coefficient; planar, core-type, gapped, foil and busbar magnetics and position-dependent or liquid cooling are outside them (docs/scaling.md).
- Limitation: The transformer AC winding-loss factor uses a homogenised solid-block conductivity and is an approximation indicator, not a Litz/foil loss prediction; 3-D transformer models are not provided.
- Limitation: CFD (OpenFOAM) is blocked on this platform; heat-sink film coefficients are supplied values.
- [Documentation: README.md](https://github.com/AIPE-Labs/AIPE-Field-Simulation/blob/692243102100314014896636c638906107f0d75a/README.md)
- [Documentation: docs/architecture.md](https://github.com/AIPE-Labs/AIPE-Field-Simulation/blob/692243102100314014896636c638906107f0d75a/docs/architecture.md)
- [Documentation: docs/agent-interface.md](https://github.com/AIPE-Labs/AIPE-Field-Simulation/blob/692243102100314014896636c638906107f0d75a/docs/agent-interface.md)
- [Documentation: docs/validation.md](https://github.com/AIPE-Labs/AIPE-Field-Simulation/blob/692243102100314014896636c638906107f0d75a/docs/validation.md)
- [Documentation: docs/scaling.md](https://github.com/AIPE-Labs/AIPE-Field-Simulation/blob/692243102100314014896636c638906107f0d75a/docs/scaling.md)
- [Documentation: CHANGELOG.md](https://github.com/AIPE-Labs/AIPE-Field-Simulation/blob/692243102100314014896636c638906107f0d75a/CHANGELOG.md)
- [Documentation: examples/heatsink_to247/README.md](https://github.com/AIPE-Labs/AIPE-Field-Simulation/blob/692243102100314014896636c638906107f0d75a/examples/heatsink_to247/README.md)
- [Documentation: examples/dab_10kw_heatsink/README.md](https://github.com/AIPE-Labs/AIPE-Field-Simulation/blob/692243102100314014896636c638906107f0d75a/examples/dab_10kw_heatsink/README.md)
- [Documentation: results/benchmarks.md](https://github.com/AIPE-Labs/AIPE-Field-Simulation/blob/692243102100314014896636c638906107f0d75a/results/benchmarks.md)
- [Documentation: docs/jobs/openfoam-heatsink-cfd-job.md](https://github.com/AIPE-Labs/AIPE-Field-Simulation/blob/692243102100314014896636c638906107f0d75a/docs/jobs/openfoam-heatsink-cfd-job.md)
- [Documentation: LICENSE](https://github.com/AIPE-Labs/AIPE-Field-Simulation/blob/692243102100314014896636c638906107f0d75a/LICENSE)
