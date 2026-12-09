# AIPE Semiconductor Database

Canonical V3 power semiconductor records with SI curves, source rights, evidence lineage, a conservative Core candidate adapter, DAB switch loss evaluation on actual waveform stress, evidence-tiered device screening, datasheet candidate import and prioritised measurement requests.

Stage: **graduated**, release `v3.4.1`. Group: design flow.

Repository: https://github.com/AIPE-Labs/AIPE-Semiconductor-Database. Licence: `MIT`. Validation: `tested`.

Capabilities: semiconductor-data, semiconductor-query, semiconductor-core-candidate-export, semiconductor-loss-evaluation, semiconductor-switch-loss-evaluation, semiconductor-position-screening, semiconductor-dab-screening, semiconductor-measurement-requests, candidate-device-import, semiconductor-mcp-server, semiconductor-agent-plugin, semiconductor-data-contribution.

How to start:

- Install: `python -m pip install "aipe-devices[mcp] @ git+https://github.com/AIPE-Labs/AIPE-Semiconductor-Database@v3.4.1"`
- Needs, not installed by the command above: python>=3.10
- Needs, not installed by the command above: git
- Self-test: `aipe-devices self-test` (verified 2026-12-09)
- First command: `aipe-devices devices --query C3M0040120K`
- MCP server: `aipe-devices-mcp` (stdio)
- Plugin for claude-code: `claude plugin marketplace add AIPE-Labs/AIPE-Semiconductor-Database` then `claude plugin install aipe-semiconductor-database@aipe-semiconductor-database`
- Explorer: https://aipe-labs.github.io/AIPE-Semiconductor-Database/
- Documentation: https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.4.1/docs/agents.md

Tasks:

- Look up SiC device records (manufacturer model tables, datasheet values) with unit, conditions, source and rights status (`semiconductor-query`).
- Evaluate conduction and switching loss of a device in a switch position from a Component Stress; reverse recovery is not evaluated (`semiconductor-switch-loss-evaluation`). Usual next step: `aipe.thermal-design`.
- Choose device and parallel count for the switch positions of a Component Stress Set; only parts with datasheet ratings are ranked (`semiconductor-position-screening`). Usual next step: `aipe.thermal-design`.
- Hand the loss of the chosen device over junction temperature and over the period to thermal design (`semiconductor-switch-loss-evaluation`). Usual next step: `aipe.thermal-design`.

Used by (derived from declared dependencies): `aipe.workflows`.

- [Claude Code](https://claude.com/claude-code): commercial; optional; interfaces: mcp.
- [Codex](https://developers.openai.com/codex): commercial; optional; interfaces: mcp.
- [MATLAB](https://www.mathworks.com/products/matlab.html): commercial; optional; interfaces: file.
- [Model Context Protocol Python SDK](https://github.com/modelcontextprotocol/python-sdk): open_source; optional; interfaces: mcp.
- [PLECS](https://www.plexim.com/plecs): commercial; optional; interfaces: file.
- [Python](https://www.python.org/): open_source; required; interfaces: cli, python, mcp.
- Limitation: Identity/source mapping only; detailed ratings and curves stay in V3 records.
- Limitation: Manufacturer model data is not converted into measured evidence.
- Limitation: Code is MIT; redistribution and commercial-use rights in the manufacturer data are not established (LICENSING.md).
- Limitation: DAB losses derive from manufacturer PLECS tensors and datasheet points; ZVS turn-on loss is zero by assumption without Coss/Eoss evidence.
- Limitation: Candidate device records are unreviewed datasheet transcriptions and are not canonical evidence.
- [Documentation: README.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/1812ed13b1f50b11b4b3377e80daed84989d22c5/README.md)
- [Documentation: docs/layers.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/1812ed13b1f50b11b4b3377e80daed84989d22c5/docs/layers.md)
- [Documentation: docs/loss-evaluation.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/1812ed13b1f50b11b4b3377e80daed84989d22c5/docs/loss-evaluation.md)
- [Documentation: docs/dab-loss-screening.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/1812ed13b1f50b11b4b3377e80daed84989d22c5/docs/dab-loss-screening.md)
- [Documentation: docs/core-integration.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/1812ed13b1f50b11b4b3377e80daed84989d22c5/docs/core-integration.md)
- [Documentation: docs/architecture.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/1812ed13b1f50b11b4b3377e80daed84989d22c5/docs/architecture.md)
- [Documentation: docs/agents.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/1812ed13b1f50b11b4b3377e80daed84989d22c5/docs/agents.md)
- [Documentation: site/README.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/1812ed13b1f50b11b4b3377e80daed84989d22c5/site/README.md)
- [Documentation: CONTRIBUTING.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/1812ed13b1f50b11b4b3377e80daed84989d22c5/CONTRIBUTING.md)
- [Documentation: LICENSING.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/1812ed13b1f50b11b4b3377e80daed84989d22c5/LICENSING.md)
- [Documentation: data/candidates/README.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/1812ed13b1f50b11b4b3377e80daed84989d22c5/data/candidates/README.md)
