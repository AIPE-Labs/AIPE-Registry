# AIPE Thermal Design

Analytical thermal design evaluation for power semiconductors and their cooling (SI units), independent of the converter topology: switch positions with paralleled devices on shared heat sinks or cold plates, junction / case / sink temperatures with the electrothermal loop closed, junction-temperature ripple over the repetition period from a loss profile and a Foster or Cauer impedance, sets of operating points (sized on the worst, weighted means); plate-fin heat-sink correlation model (natural and forced convection, pressure drop and fan operating point, fin efficiency, spreading resistance, heat-load solve, seeded Pareto optimiser), steady-state shared-sink thermal networks with Foster/Cauer transient impedances, loss(Tj) &lt;-> Tj electrothermal iteration, natural / forced-air / liquid cold-plate comparison with explicit review items, Stage A heat-sink geometry screening with junction-limit checks, the AIPE 10 kW DAB case and a 100 kW inverter case with placeholder devices. No CFD, FEM or measured values.

Stage: **graduated**, release `v0.3.2`. Group: design flow.

Repository: https://github.com/AIPE-Labs/AIPE-Thermal-Design. Licence: `MIT`. Validation: `tested`.

Capabilities: thermal-system-evaluation, junction-temperature-ripple, operating-set-thermal-evaluation, thermal-network-steady-state, thermal-network-transient-foster-cauer, electrothermal-iteration, cooling-concept-comparison, heatsink-correlation-model, heatsink-pareto-optimisation, heatsink-stage-a-screening, thermal-design-constraints.

How to start:

- Install: `python -m pip install "aipe-thermal[core] @ git+https://github.com/AIPE-Labs/AIPE-Thermal-Design@v0.3.2"`
- Needs, not installed by the command above: python>=3.10
- Needs, not installed by the command above: git (the package is installed from its GitHub tag; numpy, scipy and aipe-core come from PyPI)
- Self-test: `aipe-thermal self-test` (verified 2026-12-09)
- First command: `aipe-thermal inverter-case`
- Documentation: https://github.com/AIPE-Labs/AIPE-Thermal-Design/blob/main/AGENTS.md

Tasks:

- Find the junction, case and sink temperatures of a converter's switch positions for given losses and cooling (`thermal-system-evaluation`). Usual next step: `aipe.field-simulation`.
- Check the junction-temperature ripple at the fundamental frequency from a loss profile (inverter switches) (`junction-temperature-ripple`).
- Close the electrothermal loop when device losses depend on junction temperature (`electrothermal-iteration`).
- Compare natural convection, forced air and a liquid cold plate for the same devices (`cooling-concept-comparison`). Usual next step: `aipe.cad-agent`, `aipe.field-simulation`.
- Size a plate-fin heat sink (natural or forced air) for a loss budget and a junction-temperature limit (`heatsink-stage-a-screening`). Usual next step: `aipe.cad-agent`, `aipe.field-simulation`.

Used by (derived from declared dependencies): `aipe.workflows`.

- [Python with NumPy and SciPy](https://www.python.org/): open_source; required; interfaces: python, cli.
- Limitation: AIPE-Core is optional: aipe_thermal.stress and the inverter case read Component Stress documents with aipe-core 0.2.1 or later (the schema identifiers are those of Core 0.2.0, unchanged in 0.2.1); the rest of the package runs without it. The Engineering State mapping is done by the caller (AIPE-Workflows).
- Limitation: The 100 kW inverter case uses placeholder device and cold-plate data to show the ripple calculation; it is not a design result. docs/high-power.md lists what a liquid-cooled module design needs that the models do not have (chip cross-coupling, pin-fin coolers, coolant heating along the flow path, pump curves, lifetime).
- Limitation: Ripple model: junction-to-case impedance only, case and sink at their mean temperature, loss profile evaluated at the mean junction temperature, equal sharing between parallel devices. Cost is not modelled.
- Limitation: Tested means: analytic limit checks of every correlation, migrated unit tests of the networks, electrothermal loop, cooling comparison, screening and CLI, and regression comparisons against the numbers recorded by the AIPE DAB workflow run of 2026-10-21 (cooling 63.0 / 64.3 / 79.2 degC, Stage A knee 0.4405 K/W and 0.2783 kg, heat-sink model 1.426012 K/W and 1.609200 kg).
- Limitation: No CFD, FEM or measured validation of any heat sink, cold plate or device temperature; Stage B (FEM/CFD) is only flagged, not performed.
- Limitation: The DAB case uses stated placeholders (reference-design turn-off loss, same-family R_DS(on) temperature factor); device losses should come from the semiconductor database evaluator.
- [Documentation: README.md](https://github.com/AIPE-Labs/AIPE-Thermal-Design/blob/8d3d846d7bf93bd64e2a47a4c142864fa757efe1/README.md)
- [Documentation: AGENTS.md](https://github.com/AIPE-Labs/AIPE-Thermal-Design/blob/8d3d846d7bf93bd64e2a47a4c142864fa757efe1/AGENTS.md)
- [Documentation: docs/models.md](https://github.com/AIPE-Labs/AIPE-Thermal-Design/blob/8d3d846d7bf93bd64e2a47a4c142864fa757efe1/docs/models.md)
- [Documentation: docs/validation.md](https://github.com/AIPE-Labs/AIPE-Thermal-Design/blob/8d3d846d7bf93bd64e2a47a4c142864fa757efe1/docs/validation.md)
- [Documentation: docs/high-power.md](https://github.com/AIPE-Labs/AIPE-Thermal-Design/blob/8d3d846d7bf93bd64e2a47a4c142864fa757efe1/docs/high-power.md)
- [Documentation: CHANGELOG.md](https://github.com/AIPE-Labs/AIPE-Thermal-Design/blob/8d3d846d7bf93bd64e2a47a4c142864fa757efe1/CHANGELOG.md)
