# AIPE Thermal Design

Analytical thermal design evaluation for power semiconductors and their cooling (SI units), independent of the converter topology: switch positions with paralleled devices on shared heat sinks or cold plates, junction / case / sink temperatures with the electrothermal loop closed, junction-temperature ripple over the repetition period from a loss profile and a Foster or Cauer impedance, sets of operating points (sized on the worst, weighted means); plate-fin heat-sink correlation model (natural and forced convection, pressure drop and fan operating point, fin efficiency, spreading resistance, heat-load solve, seeded Pareto optimiser), steady-state shared-sink thermal networks with Foster/Cauer transient impedances, loss(Tj) &lt;-> Tj electrothermal iteration, natural / forced-air / liquid cold-plate comparison with explicit review items, Stage A heat-sink geometry screening with junction-limit checks, the AIPE 10 kW DAB case and a 100 kW inverter case with placeholder devices. No CFD, FEM or measured values.

Stage: **graduated**, release `v0.3.0`. Group: design flow.

Repository: https://github.com/AIPE-Labs/AIPE-Thermal-Design. Licence: `MIT`. Validation: `tested`.

Capabilities: thermal-system-evaluation, junction-temperature-ripple, operating-set-thermal-evaluation, thermal-network-steady-state, thermal-network-transient-foster-cauer, electrothermal-iteration, cooling-concept-comparison, heatsink-correlation-model, heatsink-pareto-optimisation, heatsink-stage-a-screening, thermal-design-constraints.

How to start:

- Not ready to start with one command. Missing in the manifest: `quickstart.install`, `quickstart.self_test`.

Used by (derived from declared dependencies): `aipe.workflows`.

- [Python with NumPy and SciPy](https://www.python.org/): open_source; required; interfaces: python, cli.
- Limitation: The optional adapter aipe_thermal.stress reads AIPE-Core 0.2.0 Component Stress documents; the compatibility fields of this manifest still say 0.1.x because the Registry schema does not accept 0.2.x yet. The Engineering State mapping is done by the caller (AIPE-Workflows).
- Limitation: The 100 kW inverter case uses placeholder device and cold-plate data to show the ripple calculation; it is not a design result. docs/high-power.md lists what a liquid-cooled module design needs that the models do not have (chip cross-coupling, pin-fin coolers, coolant heating along the flow path, pump curves, lifetime).
- Limitation: Ripple model: junction-to-case impedance only, case and sink at their mean temperature, loss profile evaluated at the mean junction temperature, equal sharing between parallel devices. Cost is not modelled.
- Limitation: Tested means: analytic limit checks of every correlation, migrated unit tests of the networks, electrothermal loop, cooling comparison, screening and CLI, and regression comparisons against the numbers recorded by the AIPE DAB workflow run of 2026-10-21 (cooling 63.0 / 64.3 / 79.2 degC, Stage A knee 0.4405 K/W and 0.2783 kg, heat-sink model 1.426012 K/W and 1.609200 kg).
- Limitation: No CFD, FEM or measured validation of any heat sink, cold plate or device temperature; Stage B (FEM/CFD) is only flagged, not performed.
- Limitation: The DAB case uses stated placeholders (reference-design turn-off loss, same-family R_DS(on) temperature factor); device losses should come from the semiconductor database evaluator.
- [Documentation: README.md](https://github.com/AIPE-Labs/AIPE-Thermal-Design/blob/84ad530aef29f2f9d0dcdc256881b40585f4be9d/README.md)
- [Documentation: AGENTS.md](https://github.com/AIPE-Labs/AIPE-Thermal-Design/blob/84ad530aef29f2f9d0dcdc256881b40585f4be9d/AGENTS.md)
- [Documentation: docs/models.md](https://github.com/AIPE-Labs/AIPE-Thermal-Design/blob/84ad530aef29f2f9d0dcdc256881b40585f4be9d/docs/models.md)
- [Documentation: docs/validation.md](https://github.com/AIPE-Labs/AIPE-Thermal-Design/blob/84ad530aef29f2f9d0dcdc256881b40585f4be9d/docs/validation.md)
- [Documentation: docs/high-power.md](https://github.com/AIPE-Labs/AIPE-Thermal-Design/blob/84ad530aef29f2f9d0dcdc256881b40585f4be9d/docs/high-power.md)
- [Documentation: CHANGELOG.md](https://github.com/AIPE-Labs/AIPE-Thermal-Design/blob/84ad530aef29f2f9d0dcdc256881b40585f4be9d/CHANGELOG.md)
