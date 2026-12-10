# AIPE Core

Versioned SI Engineering State and Component Stress schemas, evidence conventions, validation package and semantic interoperability contracts.

Stage: **graduated**, release `v0.2.3`. Group: design flow.

Repository: https://github.com/AIPE-Labs/AIPE-Core. Licence: `MIT`. Validation: `tested`.

Capabilities: engineering-state-schema, component-stress-schema, engineering-evidence-contracts, offline-state-validation.

How to start:

- Install: `python -m pip install "aipe-core[validation]==0.2.3"`
- Needs, not installed by the command above: python>=3.10
- Self-test: `aipe-core self-test --strict` (verified 2026-12-10)
- First command: `aipe-core describe inverter-100kw/component-stress`
- Documentation: https://github.com/AIPE-Labs/AIPE-Core/blob/v0.2.3/docs/component-stress.md
- Documentation: https://github.com/AIPE-Labs/AIPE-Core/blob/v0.2.3/docs/adoption-guide.md

Tasks:

- Validate an Engineering State or Component Stress document offline (`offline-state-validation`).
- Read the stress on a switch, magnetic or capacitor slot from a Component Stress document or set (worst case, weighted mean) to size the part (`component-stress-schema`). Usual next step: `aipe.semiconductor-database`, `aipe.magnetics-design`.
- Get example Component Stress documents (10 kW DAB, 100 kW three-phase inverter) to test a tool against (`component-stress-schema`). Usual next step: `aipe.electrical-design`.

Used by (derived from declared dependencies): `aipe.academy`, `aipe.field-simulation`, `aipe.ieee-paper-agent`, `aipe.magnetics-design`, `aipe.pcb-agent`, `aipe.registry`, `aipe.semiconductor-database`, `aipe.simulation-skills`, `aipe.sketch`, `aipe.thermal-design`, `aipe.workflows`.

- [Python](https://www.python.org/): open_source; required; interfaces: cli, python.
- Limitation: Schema and semantic checks do not prove engineering correctness or authenticate artifacts.
- Limitation: The checker resolves schemas from the files shipped with the package and never downloads them.
- Limitation: The Component Stress examples are ideal-switch analytical fixtures, not designs.
- [Documentation: README.md](https://github.com/AIPE-Labs/AIPE-Core/blob/d1d2de7c032775d761cf32dec61a716f77f168ff/README.md)
- [Documentation: docs/component-stress.md](https://github.com/AIPE-Labs/AIPE-Core/blob/d1d2de7c032775d761cf32dec61a716f77f168ff/docs/component-stress.md)
- [Documentation: docs/adoption-guide.md](https://github.com/AIPE-Labs/AIPE-Core/blob/d1d2de7c032775d761cf32dec61a716f77f168ff/docs/adoption-guide.md)
- [Documentation: docs/migration-0.2.md](https://github.com/AIPE-Labs/AIPE-Core/blob/d1d2de7c032775d761cf32dec61a716f77f168ff/docs/migration-0.2.md)
- [Documentation: docs/metadata.md](https://github.com/AIPE-Labs/AIPE-Core/blob/d1d2de7c032775d761cf32dec61a716f77f168ff/docs/metadata.md)
- [Documentation: docs/validation.md](https://github.com/AIPE-Labs/AIPE-Core/blob/d1d2de7c032775d761cf32dec61a716f77f168ff/docs/validation.md)
- [Documentation: contracts/README.md](https://github.com/AIPE-Labs/AIPE-Core/blob/d1d2de7c032775d761cf32dec61a716f77f168ff/contracts/README.md)
