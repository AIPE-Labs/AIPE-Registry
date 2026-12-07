# AIPE Magnetics Design

Evidence-first magnetic component design: consumes AIPE-Magnetics-Database (data standard v0.2), loss and hysteresis models with per-capability verification evidence, inductor/transformer design calculations, local MCP server and standalone Codex / Claude Code plugins.

Stage: **graduated**, release `v0.6.1`. Group: design flow.

Repository: https://github.com/AIPE-Labs/AIPE-Magnetics-Design. Licence: `MIT`. Validation: `tested`.

Capabilities: magnetics-material-comparison, magnetics-core-loss-estimation, magnetics-hysteresis-evaluation, magnetics-inductor-design, magnetics-transformer-design, magnetics-waveform-informed-transformer-design, magnetics-measurement-requests, magnetics-design-validation, magnetics-engineering-report, magnetics-verification-suite, magnetics-design-mcp-server, magnetics-design-agent-plugin, magnetics-core-state-export.

How to start:

- Not ready to start with one command. Missing in the manifest: `quickstart.install`, `quickstart.self_test`.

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
- [Documentation: README.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/5b043968c399c6d2cc57aadab9c689007e8617c0/README.md)
- [Documentation: CHANGELOG.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/5b043968c399c6d2cc57aadab9c689007e8617c0/CHANGELOG.md)
- [Documentation: docs/architecture.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/5b043968c399c6d2cc57aadab9c689007e8617c0/docs/architecture.md)
- [Documentation: docs/audit-v0.1.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/5b043968c399c6d2cc57aadab9c689007e8617c0/docs/audit-v0.1.md)
- [Documentation: docs/migration-v0.3.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/5b043968c399c6d2cc57aadab9c689007e8617c0/docs/migration-v0.3.md)
- [Documentation: docs/review-v0.3.0.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/5b043968c399c6d2cc57aadab9c689007e8617c0/docs/review-v0.3.0.md)
- [Documentation: docs/design-view.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/5b043968c399c6d2cc57aadab9c689007e8617c0/docs/design-view.md)
- [Documentation: docs/models.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/5b043968c399c6d2cc57aadab9c689007e8617c0/docs/models.md)
- [Documentation: docs/verification.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/5b043968c399c6d2cc57aadab9c689007e8617c0/docs/verification.md)
- [Documentation: docs/api.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/5b043968c399c6d2cc57aadab9c689007e8617c0/docs/api.md)
- [Documentation: docs/mcp.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/5b043968c399c6d2cc57aadab9c689007e8617c0/docs/mcp.md)
- [Documentation: docs/plugins.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/5b043968c399c6d2cc57aadab9c689007e8617c0/docs/plugins.md)
- [Documentation: docs/core-integration.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/5b043968c399c6d2cc57aadab9c689007e8617c0/docs/core-integration.md)
- [Documentation: docs/sources.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/5b043968c399c6d2cc57aadab9c689007e8617c0/docs/sources.md)
- [Documentation: docs/demo-dab-10kw.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/5b043968c399c6d2cc57aadab9c689007e8617c0/docs/demo-dab-10kw.md)
- [Documentation: docs/waveform-informed-design.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/5b043968c399c6d2cc57aadab9c689007e8617c0/docs/waveform-informed-design.md)
- [Documentation: LICENSING.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/blob/5b043968c399c6d2cc57aadab9c689007e8617c0/LICENSING.md)
