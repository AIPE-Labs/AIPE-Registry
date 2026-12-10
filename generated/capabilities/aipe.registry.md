# AIPE Registry

Discover and validate canonical AIPE capabilities and publish reproducible machine-readable and Markdown indexes.

Stage: **graduated**, release `v0.3.2`. Group: design flow.

Repository: https://github.com/AIPE-Labs/AIPE-Registry. Licence: `MIT`. Validation: `tested`.

Capabilities: capability-discovery, capability-manifest-validation, deterministic-registry-publication.

How to start:

- Not ready to start with one command. Missing in the manifest: `quickstart.install`, `quickstart.self_test`.

Used by (derived from declared dependencies): `aipe.presentation`, `aipe.workflows`.

- [Python](https://www.python.org/): open_source; required; interfaces: cli, python.
- Limitation: Core and Engineering State version identifiers are recognized; Registry does not transform engineering states.
- Limitation: Staging snapshots may precede upstream merge; inspect sources/snapshots.lock.json before deployment.
- Limitation: Snapshot-only checks cannot verify repository-relative documentation existence; use --checkouts for that audit.
- [Documentation: README.md](https://github.com/AIPE-Labs/AIPE-Registry/blob/f0311185fcc5ecf8cdeda90a3a4bcb0474905626/README.md)
- [Documentation: CONTRIBUTING.md](https://github.com/AIPE-Labs/AIPE-Registry/blob/f0311185fcc5ecf8cdeda90a3a4bcb0474905626/CONTRIBUTING.md)
