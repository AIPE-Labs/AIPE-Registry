# Changelog

## 0.4.2 — 2026-12-28

One record, and one written contract.

- AIPE Sketcher (periphery) is pinned at `v0.4.0` (`21b393e`, was `7e0539d` from the time of its 0.2.0), and its
  record now names that release. Its manifest describes four kinds of drawing: circuit schematics, single-line
  diagrams, control block diagrams and phasor diagrams.
- `docs/development.md` states the shape of the status cell in the start table of `llms.txt`, which the website
  parses, and a test holds the generator and the checked-in file to it. The output is unchanged.

## 0.4.1 — 2026-12-23

Records, and one wording change in the generated cards.

- AIPE-Semiconductor-Database `v3.6.0` replaces `v3.5.1`. It is the first capability that declares
  `data_rights`, in four entries, so its card now states the rights in its data under the licence line and
  its row in `llms.txt` ends with "data rights: see card". The datasheet tier has grown to 998 records.
- Diagnostics of the full index, 14 and no errors: `data_rights_not_declared` drops from 2 to 1
  (AIPE-Magnetics-Database, until its next release); `data_rights_unclear` appears 3 times for
  AIPE-Semiconductor-Database, once for each entry whose source's terms restrict reuse or were not read. These
  warnings state what the repository itself declares; they are not a defect of the release. Unchanged: 8
  `missing_open_alternative`, 2 `unresolved_license`.
- Card wording: the status `owner_determination` now reads "published on the repository owner's own
  determination; no permission from the data's owner is recorded". The earlier words said "without a licence"
  just before the line's own "no licence named", and used "owner" for two different parties. The new words say
  what the repository records, not what exists outside it.
- The Registry's own record moves from `v0.3.12` to `v0.4.0`.
- `generated/quickstart-status.json`: `scripts/check_quickstart.py` run on 2026-12-23 over the twelve
  capabilities that declare a start.
- `generated/flow.svg` is unchanged.

## 0.4.0 — 2026-12-22

The manifest can say what rights the data carries (`docs/proposals/0002-data-rights.md`).

- Manifest schema: one optional list, `data_rights`. Each entry names a body of data in plain words
  (`scope`), its rights `status` from a vocabulary of seven (`own_work`, `open_licence`, `permission`,
  `owner_determination`, `source_terms_restrict_reuse`, `not_established`, `mixed`), its `licence` (an SPDX
  expression, or `NOASSERTION` when none is named), a `basis` link to where the repository argues the status,
  and optionally who `reviewed` the values (`none`, `machine`, `sample`, `person`: the lowest level that holds
  for every record). `license` is unchanged and stays the licence of the code. Every manifest that was valid
  before is still valid. The schema `$id` moves to the `v0.4.0` address.
- Generated files: a capability that declares `data_rights` shows `Licence: … (code)` and, under it, one
  line per entry in words with the basis link; no mark, no code. In `llms.txt` its start row ends with
  "data rights: see card" when an entry is neither `own_work` nor `open_licence`. No capability declares the
  field yet, so no generated card changes in this release for that reason.
- Validation: error `data_rights_basis_not_pinned` (a GitHub basis link that names a branch instead of a
  release tag or a full commit id); warning `data_rights_unclear` (an entry with
  `source_terms_restrict_reuse` or `not_established`); warning `data_rights_not_declared` (a data repository
  without the field).
- **Two new warnings are expected and are not a regression.** `data_rights_not_declared` now shows for
  AIPE-Magnetics-Database and AIPE-Semiconductor-Database. Both are true: neither manifest declares the field
  yet. They declare it at their next ordinary release; no special release is asked of them. Diagnostics of
  the full index: 8 `missing_open_alternative`, 2 `unresolved_license` (as before) and these 2.
- `docs/manifest-authoring.md` has a section "Data rights" with the vocabulary and an example;
  `docs/graduation.md` gains two lines: a data repository declares `data_rights` with basis links that
  resolve at the tag, and examples quote third-party values only with the source named.
- The field records what a repository did (read a source's terms or not, obtained consent or not). It does
  not decide whether data may be published, and it is not legal advice.
- The Registry's own record moves from `v0.3.11` to `v0.3.12`.
- `generated/quickstart-status.json`: `scripts/check_quickstart.py` run on 2026-12-22 over the twelve
  capabilities that declare a start. The weekly check ran on schedule for the first time in its read-only
  form on 2026-12-21 and passed all twelve.

## 0.3.12 — 2026-12-20

Records only; no change to the schema, the validator or the generator.

- AIPE-Semiconductor-Database `v3.5.1` replaces `v3.5.0`. No data changed; its manifest now states what
  0.3.11 noted as missing, so the index says it too: the datasheet tier (501 records, transcribed by machine,
  80 re-read by a second machine reading, none reviewed by a person), the rights status of those values (the
  makers' published terms restrict reuse and no consent was obtained; published labelled so), where the full
  records are, and a first task that no longer reads as SiC only.
- The Registry's own record moves from `v0.3.10` to `v0.3.11`.
- `generated/quickstart-status.json`: `scripts/check_quickstart.py` run on 2026-12-19 over the twelve
  capabilities that declare a start.
- `generated/flow.svg` and the validator's diagnostics are unchanged.

## 0.3.11 — 2026-12-19

Records only; no change to the schema, the validator or the generator.

- AIPE-Semiconductor-Database `v3.5.0` replaces `v3.4.1`. The release adds a datasheet tier: values
  transcribed by machine from manufacturers' datasheets (501 records, 484 of them SiC MOSFET discretes), each
  with the datasheet's link, digest and retrieval date; no datasheet file is stored. Its manifest changes only
  in the release tag, so the index says about this capability what it said before: it does not yet name the
  datasheet tier, its record count, that no person has reviewed the transcriptions, or the rights label the
  repository gives them (`source_terms_restrict_reuse_no_consent`); the manifest's limitation still reads
  "rights in the manufacturer data are not established". That is for the repository's next release to state.
- The Registry's own record moves from `v0.3.9` to `v0.3.10`.
- `generated/quickstart-status.json`: `scripts/check_quickstart.py` run on 2026-12-19 over the twelve
  capabilities that declare a start.
- `generated/flow.svg` and the validator's diagnostics are unchanged.

## 0.3.10 — 2026-12-16

Records only; no change to the schema, the validator or the generator.

- AIPE-PCB-Agent `v0.4.1` replaces `v0.4.0`: Shapely is now a declared dependency of the package.
- AIPE-Workflows `v0.5.1` replaces `v0.5.0`: it calls AIPE-PCB-Agent 0.4.1.
- The Registry's own record moves from `v0.3.8` to `v0.3.9`, so the index now names the design-flow picture
  among the Registry's outputs.
- `generated/quickstart-status.json`: `scripts/check_quickstart.py` run on 2026-12-16 over the twelve
  capabilities that declare a start.
- `generated/flow.svg` is unchanged.

## 0.3.9 — 2026-12-15

A new generated file and a new reviewed source file. No change to the schema or the validator.

- `generated/flow.svg` is new: the converter design flow as a block diagram, drawn by the build and shown at
  the top of `generated/aipe.md`. Steps, their order, the data each draws on, what is shared and what frames
  the flow come from the manifests; short labels and external engines come from the new reviewed file
  `sources/diagram.yaml`, which must cover exactly what the picture shows. The rules are in
  `docs/development.md`. The picture replaces nothing on any website by itself.
- AIPE-Workflows `v0.5.0` replaces `v0.4.0`.
- The Registry's own record moves from `v0.3.7` to `v0.3.8`.
- `generated/quickstart-status.json`: `scripts/check_quickstart.py` run on 2026-12-15 over the twelve
  capabilities that declare a start.

## 0.3.8 — 2026-12-15

Records only; no change to the schema, the validator or the generator.

- AIPE-PCB-Agent `v0.4.0` replaces `v0.3.0`.
- The Registry's own record moves from `v0.3.5` to `v0.3.7`.
- The AIPE Labs Presentation (periphery, incubating) is pinned at `ac14b44` (was `5662ca2`): its manifest now
  names `aipe.registry` as a `0.2.x` dependency, which removes the last `contract_line_mismatch` warning.
- `generated/quickstart-status.json`: `scripts/check_quickstart.py` run on 2026-12-15 over the twelve
  capabilities that declare a start.

## 0.3.7 — 2026-12-15

No change to the schema, the validator or the generator.

- The weekly "Quickstart check" changes behaviour. It no longer writes to the repository or tries to open a
  pull request (which needed a repository setting and an answer every week). When every declared start
  passes, the run is green and nothing changes. When an install or self-test fails, the run is red and its
  summary names the capability, the command and the last lines of output, so that GitHub notifies the
  maintainers. Its permissions are now read-only. "verified <date>" in the index is the date of the last
  check recorded with a records update.
- AIPE-Workflows `v0.4.0` replaces `v0.3.0`. It declares a start and five tasks, so every graduated
  capability now states how to start and none shows `missing`. Its self-test passes without any specialist
  capability installed and says so. Its CI runs the 10 kW dual-active-bridge flow against the current release
  of every capability it calls. Its manifest consumes its dependencies on the `0.2.x` line, which removes five
  `contract_line_mismatch` warnings; one remains (the AIPE Labs Presentation names `aipe.registry` as `0.1.x`).
- `generated/quickstart-status.json`: `scripts/check_quickstart.py` run on 2026-12-14 over the twelve
  capabilities that declare a start.
- `scripts/check_quickstart.py`: `--strict` (exit 1 when a step did not pass) and `--summary FILE`.
- Workflows use `actions/checkout@v7` and `actions/setup-python@v7` (were v4 and v5, built for a Node
  version GitHub is retiring).

## 0.3.6 — 2026-12-14

Records only; no change to the schema, the validator or the generator.

- AIPE-PCB-Agent `v0.3.0` replaces `v0.2.1`. It now declares a start and five tasks. Its self-test passes
  without KiCad and says so: a pass does not show that a board was generated, checked or routed.
- The Registry's own record moves from `v0.3.2` to `v0.3.5`, so the index now shows its start and tasks.
- `generated/quickstart-status.json`: `scripts/check_quickstart.py` run on 2026-12-13 over the eleven
  capabilities that declare a start.
- The Registry's own manifest names `v0.3.6` in its clone line and entry points, as every release's manifest
  names itself (a test holds this).
- Two new `contract_line_mismatch` warnings follow from the Registry declaring Core `0.2.x` since 0.3.5:
  AIPE-Workflows and the AIPE Labs Presentation name `aipe.registry` as a `0.1.x` dependency. They are
  warnings, not errors, and go away when those manifests say `0.2.x`.

## 0.3.5 — 2026-12-13

No change to the schema, the validator or the generator.

- `docs/manifest-authoring.md` defines the values of `status` and `maturity` in words, each as a test that
  can be applied from outside a repository. No value means confirmation by measurement. Maintainers re-read
  both fields at every release and name a change in their changelog.
- `docs/manifest-authoring.md`: how a capability without a package declares its start (a clone of the
  release tag), and three lessons from the first repositories that declared one: lower bounds must name
  published versions; entry points and install lines point at the release tag; say what a pass does not show.
- The Registry's own manifest is brought up to date. `status` `experimental` becomes `active` and `maturity`
  `prototype` becomes `usable`, by the tests above: tagged releases, passing CI, every change named in this
  changelog, and from this release a declared start. It depends on `aipe.core` `0.2.x` (was `0.1.x`), which
  is what it has read since 0.2.0. It names all the files it publishes, declares `quickstart` (clone of the
  tag, `build_registry.py --check`, `validate.py`) and four `tasks`, and says what its self-test does not show.
- AIPE-Simulation-Skills `v0.3.1` replaces `v0.3.0`. It is the first capability without a package that
  declares a start: a clone of its tag, its own skill check, and a command that lists the skills.
- AIPE-CAD-Agent `v0.3.0` and AIPE-Field-Simulation `v0.3.0` replace `v0.2.0` of each. Both now declare a
  start and tasks. Their self-tests pass without FreeCAD, Gmsh or Elmer and say so: a pass does not show
  that geometry was built or that a field solve ran.
- `generated/quickstart-status.json`: `scripts/check_quickstart.py` run on 2026-12-13 over the nine
  capabilities that declare a start.

## 0.3.4 — 2026-12-12

Records only; no change to the schema, the validator or the generator.

- AIPE-Field-Simulation `v0.2.0`, AIPE-PCB-Agent `v0.2.1` and AIPE-Workflows `v0.3.0` are pinned at new commits
  (`6ef9a17`, `45fc025`, `1c237d7`; were `8c095c4`, `2d2f539`, `436d5dc`). Each source repository rewrote its
  history to remove a personal file-system path and recreated its tag. The releases are the same: the three
  manifests captured from the new tags are byte-identical to the snapshots already held.
- AIPE Sketcher (periphery, incubating) is pinned at `7e0539d` (was `57a343e`). Its licence changed from a
  draft personal non-commercial licence to MIT; the manifest now declares `MIT AND CC0-1.0` (CC0 for the
  third-party symbol sheet). Version `0.2.0` and everything else in the manifest are unchanged.

## 0.3.3 — 2026-12-12

Records only; no change to the schema, the validator or the generator.

- AIPE-Magnetics-Database `v0.5.0` and AIPE-Magnetics-Design `v0.8.0` replace `v0.4.2` and `v0.7.0`.
- The Registry's own record moves from `v0.2.1` to `v0.3.2`.
- AIPE-CAD-Agent `v0.2.0` is pinned at a new commit (`4f5bfc3`, was `a50d311`). The source repository rewrote
  its history to remove a personal file-system path and recreated the tag; the release is the same: the tagged
  tree and the manifest are identical to before.
- `generated/quickstart-status.json`: `scripts/check_quickstart.py` run again on 2026-12-10 over the six
  capabilities that declare a start.

## 0.3.2 — 2026-12-09

- `generated/llms.txt` is about half the size for the same content (13.9 kB to 6.7 kB with two capabilities
  declaring a start; 10.2 kB now that six do). "Find by task" is now a short table (task, capability, usual next
  step), and "How to start" states each capability's install, self-test and first command once, with the
  result of the last check. A capability that has not declared a start stays visible as `missing: …`.
  `generated/aipe.md` keeps the full table.
- Validation: a dependency on a capability that the Registry indexes, but whose manifest was not given, is
  now the warning `dependency_not_given` instead of the error `unknown_dependency`. A repository can validate
  its own manifest alone; the contract line of that dependency is then not checked. An id the Registry does
  not index is still an error, and the check of the full index is unchanged.
- AIPE-Core `v0.2.3`, AIPE-Semiconductor-Database `v3.4.1`, AIPE-Magnetics-Design `v0.7.0`,
  AIPE-Thermal-Design `v0.3.2` and AIPE-Electrical-Design `v0.6.0` replace `v0.2.2`, `v3.4.0`, `v0.6.1`,
  `v0.3.1` and `v0.5.0`. AIPE-Magnetics-Database `v0.4.2` replaced `v0.4.1` earlier. Six capabilities now
  declare `quickstart` and `tasks`.
- `generated/quickstart-status.json`: `scripts/check_quickstart.py` run on 2026-12-09 over all six; every
  install and self-test passed in a fresh environment and an empty directory (Linux, Python 3.13).

## 0.3.1 — 2026-12-08

- Fix: a repository validating its own manifest (`validate.py aipe.yaml`, alone or with its dependencies)
  got `unknown_next_step` for every task whose `next` named a capability outside the given set. `next`
  points downstream, so that capability is never in the set. A `next` id is now accepted when it is one of
  the manifests given or any capability id in the Registry's source list; a misspelt or unindexed id and a
  capability naming itself are still errors. The check of the full index is unchanged.
- AIPE-Thermal-Design `v0.3.1` and AIPE-Magnetics-Design `v0.6.1` replace `v0.3.0` and `v0.6.0`. These two
  records are already in the tree tagged `v0.3.0`, which was cut one commit after its changelog section.

## 0.3.0 — 2026-12-05

A task-first index that says how to start (`docs/proposals/0001-task-first-index.md`).

- Manifest schema: two optional blocks. `quickstart` holds one install command, what that command cannot
  bring, a self-test, a first command, the MCP server command, plugin commands and entry points for people.
  `tasks` holds task phrases, each naming one of the manifest's own capability ids and the usual next
  step. Every manifest that was valid before is still valid. The schema `$id` moves to the `v0.3.0` address.
- Validation: a task must name a capability its manifest declares, and a next step must be another
  capability in the index. Nothing declared in `quickstart` is executed by the build or by pull-request CI.
- Generated files. `generated/llms.txt` is new: what AIPE Labs is, the find-by-task table and links.
  `generated/capabilities/<id>.md` is new: one card per capability. `generated/aipe.md` keeps its name and
  changes its content: opening, task table, cards, and the stage and group tables at the end, as
  "Stages and groups". `aipe.json` and `graduation.json` keep their shape.
- The task table lists the design flow and never hides a capability: without `quickstart.install` and
  `quickstart.self_test` the cell says which is missing; without `tasks` the first sentence of the
  description stands in and is marked as such.
- `scripts/check_quickstart.py` and the weekly workflow `quickstart.yml` install each graduated capability
  as its manifest says, in a fresh environment, run its self-test and write
  `generated/quickstart-status.json` through a pull request. The index prints "verified" with the date only
  when both steps passed for the pinned release. A failure never blocks the index.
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
