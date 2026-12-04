# Changelog

## Unreleased

- AIPE-Doc is indexed at its AIPE-Labs address, now MIT-licensed; it stays incubating.
- AIPE-Electrical-Design `v0.5.0` replaces `v0.3.0`; it adds a three-phase inverter and moves to
  contract line `0.2.x`.
- AIPE-Magnetics-Design `v0.5.0` replaces `v0.4.0`.
- AIPE-Core `v0.2.1` replaces `v0.2.0`; its manifest now declares contract line `0.2.x`.
- AIPE-Registry's own record is pinned at `v0.2.1`.
- AIPE-Core `v0.2.2` and AIPE-Magnetics-Database `v0.4.1`, the first two AIPE packages on PyPI,
  replace `v0.2.1` and `v0.4.0`. AIPE-Magnetics-Design `v0.6.0` replaces `v0.5.0`.

## 0.2.1 — 2026-12-02

- Validation of explicitly passed manifests (`validate.py a.yaml core.yaml`): with no
  pinned release to go by, the line AIPE-Core declares in its own manifest is now
  looked up in the same table as a release line, so a Core that declares `0.2.x`
  serves `0.1.x` and `0.2.x`. It used to be taken literally as the only served
  line. The index build and `refresh.py` were not affected.
- AIPE-Registry's own record is pinned at `v0.2.0`.
- AIPE-Thermal-Design `v0.3.0`, AIPE-Semiconductor-Database `v3.3.0` and
  AIPE-Magnetics-Design `v0.4.0` replace `v0.2.0`, `v3.2.0` and `v0.3.0`.
  Semiconductor-Database is the first capability on contract line `0.2.x`.
- AIPE-PCB-Agent `v0.2.1` is graduated, with two recorded exceptions
  (`docs/graduation.md`).
- AIPE-Electrical-Design `v0.3.0`, AIPE-Simulation-Skills `v0.3.0` and
  AIPE-Magnetics-Database `v0.4.0` replace `v0.2.0`, `v0.2.1` and `v0.3.0`. Five
  capability ids moved from Simulation-Skills to Electrical-Design; two ids of
  Magnetics-Database were renamed.

## 0.2.0 — 2026-12-01

- Manifest schema: `compatibility.core`, `compatibility.engineering_state` and the
  dependency `version` accept `0.2.x` as well as `0.1.x`. Every manifest that was
  valid before is still valid. The schema `$id` moves to the `v0.2.0` address.
- Dependency check rewritten. It used to compare a dependency's `version` with the
  target manifest's `schema_version`, which is the version of the manifest format
  and was always `0.1.0`, so the check could never fail. It now checks contract
  lines against what the indexed AIPE-Core release serves; see
  `docs/manifest-authoring.md`.
- AIPE-Core is pinned at `v0.2.0` (was `v0.1.0`).
- Capabilities outside the converter design flow are marked `group: periphery` in
  the source list and listed separately in `generated/aipe.md`; `graduation.json`
  gains a `group` field per capability. No stage changes.
- Release workflow: after CI succeeds on `main`, a version that has a changelog
  section and no tag yet is tagged and published as a GitHub Release.
- AIPE-Core `v0.1.0` and AIPE-Registry `v0.1.0` are graduated.
- AIPE-Simulation-Skills `v0.2.1` is graduated (MIT, now at AIPE-Labs; its ngspice
  dual-active-bridge simulation is executed in CI).
- AIPE-Semiconductor-Database `v3.2.0`, AIPE-Magnetics-Design `v0.3.0` and
  AIPE-Thermal-Design `v0.2.0` are graduated.
- AIPE-Electrical-Design `v0.2.0` is graduated, after third-party material was
  removed from its history and the release re-published.
- AIPE-Workflows `v0.2.1`, AIPE-CAD-Agent `v0.2.0` and AIPE-Field-Simulation
  `v0.2.0` are graduated.
- AIPE-Workflows is pinned at `v0.3.0` (was `v0.2.1`).
- AIPE-PCB-Agent is indexed at its AIPE-Labs address and current `main`; it stays
  incubating until a release is tagged.
- Graduation checklist: an original that cannot be redistributed is recorded by
  SHA-256, retrieval date and a durable identifier instead of the file.

## 0.1.0 — 2026-11-27

First tagged release, published from the AIPE-Labs organisation.

- Capability-manifest schema 0.1.0 (JSON Schema 2020-12) with fail-closed
  validation of identity, dependencies, tools, connectors and references.
- Offline, deterministic build of `generated/aipe.json` and `generated/aipe.md`
  from SHA-256-pinned manifest snapshots.
- Graduation gate: `stage` and `release` in the source list, verified on
  refresh and checked by the build; `generated/graduation.json`; graduated
  capabilities listed first in `generated/aipe.md`. See `docs/graduation.md`.
- Index of 18 capabilities at their current commits; AIPE-Magnetics-Database
  `v0.3.0` is the first graduate.
