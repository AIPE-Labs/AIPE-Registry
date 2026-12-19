# AIPE Registry

The index of AIPE capabilities and the gate for graduation. Pins each capability at a released commit, validates its manifest, and publishes a task-first index for agents (llms.txt), one card per capability and machine-readable files.

Stage: **graduated**, release `v0.3.11`. Group: design flow.

Repository: https://github.com/AIPE-Labs/AIPE-Registry. Licence: `MIT`. Validation: `tested`.

Capabilities: capability-discovery, capability-manifest-validation, deterministic-registry-publication.

How to start:

- Install: `git clone --depth 1 --branch v0.3.11 https://github.com/AIPE-Labs/AIPE-Registry && python -m pip install -r AIPE-Registry/requirements-dev.txt`
- Needs, not installed by the command above: python>=3.10
- Needs, not installed by the command above: git
- Self-test: `python AIPE-Registry/scripts/build_registry.py --check` (verified 2026-12-19)
- First command: `python AIPE-Registry/scripts/validate.py`
- Llms txt: https://raw.githubusercontent.com/AIPE-Labs/AIPE-Registry/v0.3.11/generated/llms.txt
- Documentation: https://github.com/AIPE-Labs/AIPE-Registry/blob/v0.3.11/docs/manifest-authoring.md

Tasks:

- Find which AIPE capability does a given engineering task and how to start it (`capability-discovery`).
- Read the pinned release and commit of every AIPE capability (`deterministic-registry-publication`).
- Validate a capability manifest before a release (`capability-manifest-validation`).
- Check a repository against the graduation checklist before asking for graduation (`capability-manifest-validation`).

Used by (derived from declared dependencies): `aipe.presentation`, `aipe.workflows`.

- [Python](https://www.python.org/): open_source; required; interfaces: cli, python.
- Limitation: Core and Engineering State version identifiers are recognized; Registry does not transform engineering states.
- Limitation: Staging snapshots may precede upstream merge; inspect sources/snapshots.lock.json before deployment.
- Limitation: Snapshot-only checks cannot verify repository-relative documentation existence; use --checkouts for that audit.
- Limitation: Commands declared under quickstart are executed only by scripts/check_quickstart.py (by a maintainer for a records update, and weekly on a clean runner), never by the build or by pull-request CI; 'verified' in the index means install and self-test exited 0 in a clean environment, not that results are correct.
- Limitation: The quickstart self-test (build_registry.py --check) shows that the committed index matches its sources. It says nothing about the engineering content of any capability.
- Limitation: status and maturity of a capability are declared by its maintainers and are not checked by the Registry.
- [Documentation: README.md](https://github.com/AIPE-Labs/AIPE-Registry/blob/d35cb608dc1a0f3ac2d8d17c7d79989d6cdc7a15/README.md)
- [Documentation: CONTRIBUTING.md](https://github.com/AIPE-Labs/AIPE-Registry/blob/d35cb608dc1a0f3ac2d8d17c7d79989d6cdc7a15/CONTRIBUTING.md)
- [Documentation: docs/manifest-authoring.md](https://github.com/AIPE-Labs/AIPE-Registry/blob/d35cb608dc1a0f3ac2d8d17c7d79989d6cdc7a15/docs/manifest-authoring.md)
- [Documentation: docs/graduation.md](https://github.com/AIPE-Labs/AIPE-Registry/blob/d35cb608dc1a0f3ac2d8d17c7d79989d6cdc7a15/docs/graduation.md)
- [Documentation: CHANGELOG.md](https://github.com/AIPE-Labs/AIPE-Registry/blob/d35cb608dc1a0f3ac2d8d17c7d79989d6cdc7a15/CHANGELOG.md)
