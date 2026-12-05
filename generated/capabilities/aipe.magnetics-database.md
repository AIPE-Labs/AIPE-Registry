# AIPE Magnetics Database

Standardised, provenance-tracked magnetic data: material properties, core geometries and parts, measured core-loss tables, complex permeability / permittivity and B-H curves from Princeton MagNet, Paderborn LEA, OpenMagnetics MAS, HEFMAG and further sources in Magnetic Data Schema v0.2, with deduplication, licences, query API, CLI and a read-only MCP server.

Stage: **graduated**, release `v0.4.1`. Group: design flow.

Repository: https://github.com/AIPE-Labs/AIPE-Magnetics-Database. Licence: `MIT`. Validation: `tested`.

Capabilities: magnetics-record-schema, magnetics-data-import, magnetics-data-validation, magnetics-data-migration, magnetics-waveform-storage, magnetics-source-adapters, magnetics-material-lookup, magnetics-measurement-query, magnetics-data-provenance, magnetics-data-mcp-server, magnetics-data-agent-plugin.

How to start:

- Not ready to start with one command. Missing in the manifest: `quickstart.install`, `quickstart.self_test`.

Used by (derived from declared dependencies): `aipe.magnetics-design`, `aipe.workflows`.

- [Claude Code](https://code.claude.com/): free_proprietary; optional; interfaces: cli.
- [OpenAI Codex CLI](https://github.com/openai/codex): open_source; optional; interfaces: cli.
- [Model Context Protocol Python SDK](https://github.com/modelcontextprotocol/python-sdk): open_source; optional; interfaces: mcp.
- [Python](https://www.python.org/): open_source; required; interfaces: cli, python, mcp.
- Limitation: Third-party values are unreviewed; many MAS values originate from manufacturer datasheets whose terms are not covered by the MAS licence.
- Limitation: Paderborn LEA records are GPL-3.0-only and kept as a separate copyleft subtree.
- Limitation: Code is MIT; every data record keeps the licence of its source (LICENSING.md), and the curated datasheet catalogue stays NOASSERTION.
- [Documentation: README.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/84c86b7a688de5299e02dfa1ac5cac1ddb486241/README.md)
- [Documentation: CHANGELOG.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/84c86b7a688de5299e02dfa1ac5cac1ddb486241/CHANGELOG.md)
- [Documentation: docs/data-format.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/84c86b7a688de5299e02dfa1ac5cac1ddb486241/docs/data-format.md)
- [Documentation: docs/data-standard-v0.2.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/84c86b7a688de5299e02dfa1ac5cac1ddb486241/docs/data-standard-v0.2.md)
- [Documentation: docs/source-catalogue.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/84c86b7a688de5299e02dfa1ac5cac1ddb486241/docs/source-catalogue.md)
- [Documentation: docs/ingestion.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/84c86b7a688de5299e02dfa1ac5cac1ddb486241/docs/ingestion.md)
- [Documentation: docs/provenance-and-limitations.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/84c86b7a688de5299e02dfa1ac5cac1ddb486241/docs/provenance-and-limitations.md)
- [Documentation: docs/api.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/84c86b7a688de5299e02dfa1ac5cac1ddb486241/docs/api.md)
- [Documentation: docs/design-view.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/84c86b7a688de5299e02dfa1ac5cac1ddb486241/docs/design-view.md)
- [Documentation: docs/contributing-data.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/84c86b7a688de5299e02dfa1ac5cac1ddb486241/docs/contributing-data.md)
- [Documentation: docs/migration-v0.3.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/84c86b7a688de5299e02dfa1ac5cac1ddb486241/docs/migration-v0.3.md)
- [Documentation: LICENSING.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/84c86b7a688de5299e02dfa1ac5cac1ddb486241/LICENSING.md)
