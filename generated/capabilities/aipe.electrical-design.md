# AIPE Electrical Design

Circuit-level design of power converters, one unit per topology, packaged as aipe_electrical. For the dual active bridge with single-phase-shift modulation: the lossless analytical model, the executed ngspice switching simulation (ideal Level 1 and behavioural Level 2), the digital control baseline (modulator, cycle-averaged plant, PI and 2P2Z loops) and a cross-check of the analytical against the simulated results. For the three-phase two-level inverter with sine-triangle PWM (since v0.5.0): a switched ideal model with closed forms, the executed ngspice circuit with ideal elements, a cross-check and a dq current-loop design. Also CCM DC-DC sizing and first-order buck losses. The simulation and control code was moved here from AIPE-Simulation-Skills 0.2.1 in v0.3.0. Formerly the AIPE Design Agent (id aipe.design-agent); the legacy PEA application was retired in v0.2.0 (last revision: commit e19baaf).

Stage: **graduated**, release `v0.6.0`. Group: design flow.

Repository: https://github.com/AIPE-Labs/AIPE-Electrical-Design. Licence: `MIT`. Validation: `tested`.

Capabilities: dab-sps-analysis, dab-sps-design-sweep, dcdc-ccm-sizing, buck-loss-first-order, switching-circuit-simulation, averaged-control-analysis, dab-switching-circuit-generation, waveform-analysis-engine, solver-tool-qualification, component-stress-production, three-phase-inverter-spwm-analysis, three-phase-inverter-circuit-generation.

How to start:

- Install: `python -m pip install "aipe-electrical[sim,core] @ git+https://github.com/AIPE-Labs/AIPE-Electrical-Design@v0.6.0"`
- Needs, not installed by the command above: python>=3.10
- Needs, not installed by the command above: git (the package is installed from its release tag, not from PyPI)
- Needs, not installed by the command above: ngspice, only for dab-sim run and crosscheck, dab-control verify and inverter-sim run and crosscheck
- Self-test: `aipe-electrical self-test` (verified 2026-12-10)
- First command: `aipe-electrical dab-sps analyse --v1 800 --v2 400 --turns-ratio-np-ns 2 --f-sw 100e3 --l-series-total 35e-6 --power 10000`
- Documentation: https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/v0.6.0/AGENTS.md

Tasks:

- Compute the operating point, current stresses and waveforms of a dual-active-bridge converter with single-phase-shift modulation (`dab-sps-analysis`). Usual next step: `aipe.semiconductor-database`, `aipe.magnetics-design`.
- Compute the operating point, switch and DC-link currents of a three-phase two-level inverter with sine-triangle PWM (`three-phase-inverter-spwm-analysis`). Usual next step: `aipe.semiconductor-database`, `aipe.magnetics-design`.
- Produce the Component Stress documents and sets that device, magnetics, capacitor and thermal design consume (`component-stress-production`). Usual next step: `aipe.semiconductor-database`, `aipe.magnetics-design`, `aipe.thermal-design`.
- Cross-check an analytical converter model against an executed ngspice circuit simulation, with the differences reported (`switching-circuit-simulation`).
- Design a converter's digital control loop on the averaged plant and check its stability margins (`averaged-control-analysis`).

Used by (derived from declared dependencies): `aipe.workflows`.

- [ngspice](https://ngspice.sourceforge.io/): open_source; optional; interfaces: cli, netlist.
- [Python](https://www.python.org/): open_source; required; interfaces: cli, python.
- Limitation: The SPS model assumes ideal switches, zero dead time, stiff DC ports, an ideal transformer with negligible magnetising current and no losses; \|phi\| &lt;= pi/2.
- Limitation: ZVS results are necessary current-direction conditions of the lossless model, not charge-based ZVS verification.
- Limitation: One modulation scheme per topology: single phase shift for the dual active bridge, sine-triangle PWM for the three-phase two-level inverter (no space-vector PWM, no dead time, no LCL filter; the inverter circuit runs in open loop and is nearly lossless on purpose, its current-loop baseline is a design on the averaged plant without a closed-loop switching simulation). The analytical DAB model neglects the magnetising current unless a magnetising inductance is passed - without it, at the 10 kW point with L_m = 1 mH, the simulated secondary switching current is 14 % above the analytical value (docs/validation.md).
- Limitation: Component Stress from the analytical model marks every switching event as decided from the current direction (a necessary condition); only the reduction of a Level 2 run reads soft or hard from the drain-source voltage. Steady state only.
- Limitation: Solver tests execute on every push against the ngspice package of the GitHub Ubuntu runner (ngspice 45.2 on 2026-12-01; 42 on Ubuntu 24.04) and CI fails if one is skipped; locally they are skipped when ngspice is absent. The simulated models are Level 1 ideal and Level 2 behavioural with datasheet-sourced or assumed parameters; no manufacturer SPICE model has been executed and there is no comparison with another simulator or with a measurement.
- Limitation: The control baseline is a host-side model on a lossless cycle-averaged plant - no firmware was built, no loop gain was measured, and the loop margins are model margins.
- Limitation: CCM sizing uses the small-ripple approximation with ESR/ESL neglected; the buck loss estimate omits gate drive, Coss, reverse recovery, dead time and core loss.
- Limitation: The design-space sweep screens the electrical operating point only; losses, magnetics, thermal behaviour and cost are not modelled.
- Limitation: Mapping of results into Core engineering state is performed by the AIPE-Workflows adapter; this package emits unit-tagged quantities, not engineering-state documents.
- Limitation: Thermal models formerly under pea.thermal are provided by AIPE-Thermal-Design (aipe_thermal), not by this package.
- [Documentation: README.md](https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/31d76ee037376651ac481f7f40103d3864a9b8f2/README.md)
- [Documentation: AGENTS.md](https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/31d76ee037376651ac481f7f40103d3864a9b8f2/AGENTS.md)
- [Documentation: docs/models.md](https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/31d76ee037376651ac481f7f40103d3864a9b8f2/docs/models.md)
- [Documentation: docs/component-stress.md](https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/31d76ee037376651ac481f7f40103d3864a9b8f2/docs/component-stress.md)
- [Documentation: docs/three-phase-inverter.md](https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/31d76ee037376651ac481f7f40103d3864a9b8f2/docs/three-phase-inverter.md)
- [Documentation: docs/dab-simulation-models.md](https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/31d76ee037376651ac481f7f40103d3864a9b8f2/docs/dab-simulation-models.md)
- [Documentation: docs/dab-control.md](https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/31d76ee037376651ac481f7f40103d3864a9b8f2/docs/dab-control.md)
- [Documentation: docs/waveform-dataset.md](https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/31d76ee037376651ac481f7f40103d3864a9b8f2/docs/waveform-dataset.md)
- [Documentation: docs/validation.md](https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/31d76ee037376651ac481f7f40103d3864a9b8f2/docs/validation.md)
- [Documentation: docs/migration.md](https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/31d76ee037376651ac481f7f40103d3864a9b8f2/docs/migration.md)
- [Documentation: CHANGELOG.md](https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/31d76ee037376651ac481f7f40103d3864a9b8f2/CHANGELOG.md)
