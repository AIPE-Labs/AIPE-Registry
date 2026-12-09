# AIPE Magnetics Design

Evidence-first magnetic component design: consumes AIPE-Magnetics-Database (data standard v0.2), loss and hysteresis models with per-capability verification evidence, inductor/transformer design calculations, local MCP server and standalone Codex / Claude Code plugins.

Stage: **graduated**, release `v0.7.0`. Group: design flow.

Repository: https://github.com/AIPE-Labs/AIPE-Magnetics-Design. Licence: `MIT`. Validation: `tested`.

Capabilities: magnetics-material-comparison, magnetics-core-loss-estimation, magnetics-hysteresis-evaluation, magnetics-inductor-design, magnetics-transformer-design, magnetics-waveform-informed-transformer-design, magnetics-slot-design, magnetics-measurement-requests, magnetics-design-validation, magnetics-engineering-report, magnetics-verification-suite, magnetics-design-mcp-server, magnetics-design-agent-plugin, magnetics-core-state-export.

How to start:

- Install: `python -m pip install "aipe-magnetics-design[mcp] @ git+https://github.com/AIPE-Labs/AIPE-Magnetics-Design@v0.7.0"`
- Needs, not installed by the command above: python>=3.10
- Self-test: `aipe-magnetics-design verify --check-bundled` (verified 2026-12-09)
- First command: `aipe-magnetics-design demo dab-10kw`
- MCP server: `aipe-magnetics-design-mcp` (stdio)
- Plugin for claude-code: `claude plugin marketplace add AIPE-Labs/AIPE-Magnetics-Design` then `claude plugin install aipe-magnetics-design@aipe-magnetics-design`
- Documentation: https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/main/docs/api.md
- Documentation: https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/main/docs/magnetic-slot.md

Tasks:

- Design the transformer of a dual-active-bridge converter from its winding waveforms at one operating point (`magnetics-waveform-informed-transformer-design`). Usual next step: `aipe.thermal-design`, `aipe.field-simulation`, `aipe.cad-agent`.
- Size the transformer or inductor for one magnetic slot of a Component Stress record or set (inductor figures have no independent reference) (`magnetics-slot-design`). Usual next step: `aipe.thermal-design`, `aipe.field-simulation`, `aipe.cad-agent`.
- Estimate the core loss of a magnetic material for a given flux excitation and temperature (`magnetics-core-loss-estimation`). Usual next step: `aipe.thermal-design`.
- List the measurements a magnetic material still needs before a design on it can be trusted (`magnetics-measurement-requests`).

Used by (derived from declared dependencies): `aipe.workflows`.

- [Claude Code](https://code.claude.com/): free_proprietary; optional; interfaces: cli.
- [OpenAI Codex CLI](https://github.com/openai/codex): open_source; optional; interfaces: cli.
- [Model Context Protocol Python SDK](https://github.com/modelcontextprotocol/python-sdk): open_source; optional; interfaces: mcp.
- [Python](https://www.python.org/): open_source; required; interfaces: cli, python, mcp.
- [PyTorch](https://pytorch.org/): open_source; optional; interfaces: python.
- Limitation: Verification evidence is recorded per capability and operating range (levels L1-L3); there is no repository-wide validated flag.
- Limitation: Model implementations are verified against analytical, independent-numerical and published references (L2); no experimental (L3) validation is bundled.
- Limitation: Material and core parameters are datasheet-derived with locators and remain review_status unreviewed until an owner review.
- Limitation: No magnetic datasets are stored in this repository; all data come from AIPE-Magnetics-Database under its per-source licences.
- [Documentation: README.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/77019980818ff2225c6676027f802b9d972d4437/README.md)
- [Documentation: CHANGELOG.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/77019980818ff2225c6676027f802b9d972d4437/CHANGELOG.md)
- [Documentation: docs/architecture.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/77019980818ff2225c6676027f802b9d972d4437/docs/architecture.md)
- [Documentation: docs/audit-v0.1.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/77019980818ff2225c6676027f802b9d972d4437/docs/audit-v0.1.md)
- [Documentation: docs/migration-v0.3.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/77019980818ff2225c6676027f802b9d972d4437/docs/migration-v0.3.md)
- [Documentation: docs/review-v0.3.0.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/77019980818ff2225c6676027f802b9d972d4437/docs/review-v0.3.0.md)
- [Documentation: docs/design-view.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/77019980818ff2225c6676027f802b9d972d4437/docs/design-view.md)
- [Documentation: docs/models.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/77019980818ff2225c6676027f802b9d972d4437/docs/models.md)
- [Documentation: docs/verification.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/77019980818ff2225c6676027f802b9d972d4437/docs/verification.md)
- [Documentation: docs/api.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/77019980818ff2225c6676027f802b9d972d4437/docs/api.md)
- [Documentation: docs/mcp.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/77019980818ff2225c6676027f802b9d972d4437/docs/mcp.md)
- [Documentation: docs/plugins.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/77019980818ff2225c6676027f802b9d972d4437/docs/plugins.md)
- [Documentation: docs/core-integration.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/77019980818ff2225c6676027f802b9d972d4437/docs/core-integration.md)
- [Documentation: docs/sources.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/77019980818ff2225c6676027f802b9d972d4437/docs/sources.md)
- [Documentation: docs/demo-dab-10kw.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/77019980818ff2225c6676027f802b9d972d4437/docs/demo-dab-10kw.md)
- [Documentation: docs/waveform-informed-design.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/77019980818ff2225c6676027f802b9d972d4437/docs/waveform-informed-design.md)
- [Documentation: LICENSING.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/77019980818ff2225c6676027f802b9d972d4437/LICENSING.md)
