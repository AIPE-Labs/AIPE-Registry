# AIPE Magnetics Database

Standardised, provenance-tracked magnetic data: material properties, core geometries and parts, measured core-loss tables, complex permeability / permittivity and B-H curves from Princeton MagNet, Paderborn LEA, OpenMagnetics MAS, HEFMAG and further sources in Magnetic Data Schema v0.2, with deduplication, licences, query API, CLI and a read-only MCP server.

Stage: **graduated**, release `v0.5.0`. Group: design flow.

Repository: https://github.com/AIPE-Labs/AIPE-Magnetics-Database. Licence: `MIT`. Validation: `tested`.

Capabilities: magnetics-record-schema, magnetics-data-import, magnetics-data-validation, magnetics-data-migration, magnetics-waveform-storage, magnetics-source-adapters, magnetics-material-lookup, magnetics-measurement-query, magnetics-data-provenance, magnetics-data-mcp-server, magnetics-data-agent-plugin.

How to start:

- Install: `python -m pip install "aipe-magnetics-database[mcp]==0.5.0"`
- Needs, not installed by the command above: python>=3.10
- Self-test: `aipe-magnetics-db-mcp --self-test` (verified 2026-12-10)
- First command: `aipe-magnetics-db measurements find --material "TDK N87" --quantity core_loss -f "100 kHz" -t "90 degC"`
- MCP server: `aipe-magnetics-db-mcp` (stdio)
- Plugin for claude-code: `claude plugin marketplace add AIPE-Labs/AIPE-Magnetics-Database` then `claude plugin install aipe-magnetics-database@aipe-magnetics-database`
- Explorer: https://aipe-labs.github.io/AIPE-Magnetics-Database/
- Dataset: https://huggingface.co/datasets/AIPE-Labs/AIPE-Magnetics-Dataset
- Documentation: https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/v0.5.0/docs/api.md

Tasks:

- Look up a magnetic material or core and read its stored properties with units, source and licence (`magnetics-material-lookup`). Usual next step: `aipe.magnetics-design`.
- Choose materials and cores for a design by which design quantities are stored, with ranges and provenance (`magnetics-material-lookup`). Usual next step: `aipe.magnetics-design`.
- Find measured or datasheet loss, permeability and B-H tables that cover a frequency, flux density and temperature (`magnetics-measurement-query`). Usual next step: `aipe.magnetics-design`.
- Check where a value comes from and compare what several sources state for one material (`magnetics-data-provenance`).
- Give an AI agent read-only access to magnetic data through a local MCP server (`magnetics-data-mcp-server`). Usual next step: `aipe.magnetics-design`.

Used by (derived from declared dependencies): `aipe.magnetics-design`, `aipe.workflows`.

- [Claude Code](https://code.claude.com/): free_proprietary; optional; interfaces: cli.
- [OpenAI Codex CLI](https://github.com/openai/codex): open_source; optional; interfaces: cli.
- [Model Context Protocol Python SDK](https://github.com/modelcontextprotocol/python-sdk): open_source; optional; interfaces: mcp.
- [Python](https://www.python.org/): open_source; required; interfaces: cli, python, mcp.
- Limitation: Third-party values are unreviewed; many MAS values originate from manufacturer datasheets whose terms are not covered by the MAS licence.
- Limitation: Paderborn LEA records are GPL-3.0-only and kept as a separate copyleft subtree.
- Limitation: Code is MIT; every data record keeps the licence of its source (LICENSING.md), and the curated datasheet catalogue stays NOASSERTION.
- [Documentation: README.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/59bd6138d39edfb177f406f95c3886b46704bd47/README.md)
- [Documentation: CHANGELOG.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/59bd6138d39edfb177f406f95c3886b46704bd47/CHANGELOG.md)
- [Documentation: docs/data-format.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/59bd6138d39edfb177f406f95c3886b46704bd47/docs/data-format.md)
- [Documentation: docs/data-standard-v0.2.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/59bd6138d39edfb177f406f95c3886b46704bd47/docs/data-standard-v0.2.md)
- [Documentation: docs/source-catalogue.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/59bd6138d39edfb177f406f95c3886b46704bd47/docs/source-catalogue.md)
- [Documentation: docs/ingestion.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/59bd6138d39edfb177f406f95c3886b46704bd47/docs/ingestion.md)
- [Documentation: docs/provenance-and-limitations.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/59bd6138d39edfb177f406f95c3886b46704bd47/docs/provenance-and-limitations.md)
- [Documentation: docs/api.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/59bd6138d39edfb177f406f95c3886b46704bd47/docs/api.md)
- [Documentation: docs/design-view.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/59bd6138d39edfb177f406f95c3886b46704bd47/docs/design-view.md)
- [Documentation: docs/contributing-data.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/59bd6138d39edfb177f406f95c3886b46704bd47/docs/contributing-data.md)
- [Documentation: docs/migration-v0.3.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/59bd6138d39edfb177f406f95c3886b46704bd47/docs/migration-v0.3.md)
- [Documentation: LICENSING.md](https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/59bd6138d39edfb177f406f95c3886b46704bd47/LICENSING.md)
