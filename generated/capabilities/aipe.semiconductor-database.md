# AIPE Semiconductor Database

Canonical V3 power semiconductor records with SI curves, source rights, evidence lineage, a conservative Core candidate adapter, DAB switch loss evaluation on actual waveform stress, evidence-tiered device screening, datasheet candidate import and prioritised measurement requests.

Stage: **graduated**, release `v3.3.0`. Group: design flow.

Repository: https://github.com/AIPE-Labs/AIPE-Semiconductor-Database. Licence: `MIT`. Validation: `tested`.

Capabilities: semiconductor-data, semiconductor-query, semiconductor-core-candidate-export, semiconductor-loss-evaluation, semiconductor-switch-loss-evaluation, semiconductor-position-screening, semiconductor-dab-screening, semiconductor-measurement-requests, candidate-device-import, semiconductor-mcp-server, semiconductor-agent-plugin, semiconductor-data-contribution.

How to start:

- Not ready to start with one command. Missing in the manifest: `quickstart.install`, `quickstart.self_test`.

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
- [Documentation: README.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/7c304eca818df8ce99c8e0fbaba6b94dc1b9c24b/README.md)
- [Documentation: docs/layers.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/7c304eca818df8ce99c8e0fbaba6b94dc1b9c24b/docs/layers.md)
- [Documentation: docs/loss-evaluation.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/7c304eca818df8ce99c8e0fbaba6b94dc1b9c24b/docs/loss-evaluation.md)
- [Documentation: docs/dab-loss-screening.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/7c304eca818df8ce99c8e0fbaba6b94dc1b9c24b/docs/dab-loss-screening.md)
- [Documentation: docs/core-integration.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/7c304eca818df8ce99c8e0fbaba6b94dc1b9c24b/docs/core-integration.md)
- [Documentation: docs/architecture.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/7c304eca818df8ce99c8e0fbaba6b94dc1b9c24b/docs/architecture.md)
- [Documentation: docs/agents.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/7c304eca818df8ce99c8e0fbaba6b94dc1b9c24b/docs/agents.md)
- [Documentation: site/README.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/7c304eca818df8ce99c8e0fbaba6b94dc1b9c24b/site/README.md)
- [Documentation: CONTRIBUTING.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/7c304eca818df8ce99c8e0fbaba6b94dc1b9c24b/CONTRIBUTING.md)
- [Documentation: LICENSING.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/7c304eca818df8ce99c8e0fbaba6b94dc1b9c24b/LICENSING.md)
- [Documentation: data/candidates/README.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/7c304eca818df8ce99c8e0fbaba6b94dc1b9c24b/data/candidates/README.md)
