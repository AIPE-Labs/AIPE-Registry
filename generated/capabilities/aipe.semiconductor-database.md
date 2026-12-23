# AIPE Semiconductor Database

Canonical V3 power semiconductor records with SI curves, source rights, evidence lineage, a conservative Core candidate adapter, DAB switch loss evaluation on actual waveform stress, evidence-tiered device screening, a datasheet tier of machine-transcribed manufacturer datasheet values (not reviewed by a person), a register of manufacturers, datasheet candidate import and prioritised measurement requests.

Stage: **graduated**, release `v3.6.0`. Group: design flow.

Repository: https://github.com/AIPE-Labs/AIPE-Semiconductor-Database. Licence: `MIT` (code). Validation: `tested`.

Data: Wolfspeed model tables (163 canonical records): published on the repository owner's own determination; no permission from the data's owner is recorded; no licence named. [basis](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.6.0/LICENSING.md)

Data: Values transcribed from manufacturers' datasheets (datasheet tier, 998 records): the source's published terms restrict reuse and no consent was obtained; no licence named; read by machine, not reviewed by a person. [basis](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.6.0/LICENSING.md)

Data: Datasheet candidates of makers whose terms were read (15 records): the source's published terms restrict reuse and no consent was obtained; no licence named; not compared with the source since entry. [basis](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.6.0/LICENSING.md)

Data: Datasheet candidates of makers whose terms were not read (4 records): rights not established; the source's terms have not been read; no licence named; not compared with the source since entry. [basis](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.6.0/LICENSING.md)

Capabilities: semiconductor-data, semiconductor-query, semiconductor-core-candidate-export, semiconductor-loss-evaluation, semiconductor-switch-loss-evaluation, semiconductor-position-screening, semiconductor-dab-screening, semiconductor-measurement-requests, candidate-device-import, semiconductor-mcp-server, semiconductor-agent-plugin, semiconductor-data-contribution.

How to start:

- Install: `python -m pip install "aipe-devices[mcp] @ git+https://github.com/AIPE-Labs/AIPE-Semiconductor-Database@v3.6.0"`
- Needs, not installed by the command above: python>=3.10
- Needs, not installed by the command above: git
- Self-test: `aipe-devices self-test` (verified 2026-12-23)
- First command: `aipe-devices devices --query C3M0040120K`
- MCP server: `aipe-devices-mcp` (stdio)
- Plugin for claude-code: `claude plugin marketplace add AIPE-Labs/AIPE-Semiconductor-Database` then `claude plugin install aipe-semiconductor-database@aipe-semiconductor-database`
- Explorer: https://aipe-labs.github.io/AIPE-Semiconductor-Database/
- Documentation: https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.6.0/docs/agents.md

Tasks:

- Look up device records (Wolfspeed SiC model tables; datasheet values of SiC MOSFET and IGBT discretes and modules) with unit, source and rights (`semiconductor-query`).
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
- Limitation: Code is MIT. Manufacturer data keep their owners' rights. Wolfspeed model data: redistribution rests on the repository owner's determination of 2026-12-08; no licence is named. Datasheet values: rights not established; for the makers whose published terms were read, the terms restrict reuse and no consent was obtained, and the repository owner decided to publish the values labelled so (LICENSING.md).
- Limitation: Datasheet tier (998 records on 2026-12-23: SiC MOSFET and IGBT, discretes and modules): transcribed by machine from manufacturers' datasheets; 20 % of each batch's datasheets were re-read by a second machine reading (139 records sample_checked); no person has reviewed any record; values printed only as curves are not included.
- Limitation: The wheel alone lists the datasheet tier from its index; the full datasheet records are in the release data asset read through AIPE_DEVICES_DATA.
- Limitation: DAB losses derive from manufacturer PLECS tensors and datasheet points; ZVS turn-on loss is zero by assumption without Coss/Eoss evidence.
- Limitation: Candidate device records are unreviewed datasheet transcriptions and are not canonical evidence.
- [Documentation: README.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/1976a274344c327bd32c5ab85df8054ec7dc388b/README.md)
- [Documentation: docs/layers.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/1976a274344c327bd32c5ab85df8054ec7dc388b/docs/layers.md)
- [Documentation: docs/loss-evaluation.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/1976a274344c327bd32c5ab85df8054ec7dc388b/docs/loss-evaluation.md)
- [Documentation: docs/dab-loss-screening.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/1976a274344c327bd32c5ab85df8054ec7dc388b/docs/dab-loss-screening.md)
- [Documentation: docs/core-integration.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/1976a274344c327bd32c5ab85df8054ec7dc388b/docs/core-integration.md)
- [Documentation: docs/architecture.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/1976a274344c327bd32c5ab85df8054ec7dc388b/docs/architecture.md)
- [Documentation: docs/agents.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/1976a274344c327bd32c5ab85df8054ec7dc388b/docs/agents.md)
- [Documentation: site/README.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/1976a274344c327bd32c5ab85df8054ec7dc388b/site/README.md)
- [Documentation: CONTRIBUTING.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/1976a274344c327bd32c5ab85df8054ec7dc388b/CONTRIBUTING.md)
- [Documentation: LICENSING.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/1976a274344c327bd32c5ab85df8054ec7dc388b/LICENSING.md)
- [Documentation: data/candidates/README.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/1976a274344c327bd32c5ab85df8054ec7dc388b/data/candidates/README.md)
- [Documentation: data/datasheets/README.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/1976a274344c327bd32c5ab85df8054ec7dc388b/data/datasheets/README.md)
- [Documentation: docs/datasheet-tier.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/1976a274344c327bd32c5ab85df8054ec7dc388b/docs/datasheet-tier.md)
- [Documentation: docs/datasheet-coverage.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/1976a274344c327bd32c5ab85df8054ec7dc388b/docs/datasheet-coverage.md)
- [Documentation: docs/manufacturers.md](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/1976a274344c327bd32c5ab85df8054ec7dc388b/docs/manufacturers.md)
