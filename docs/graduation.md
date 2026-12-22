# Graduated and incubating capabilities

Every capability in the index has a **stage**:

- **graduated** — reviewed, finished enough to depend on, living in the
  [AIPE-Labs](https://github.com/AIPE-Labs) organisation and pinned here at a
  tagged release;
- **incubating** — everything else: work in progress that may change, move or
  be renamed.

The Registry is the gate. A repository cannot declare itself graduated: the
stage is not a manifest field (the manifest schema rejects unknown fields), it
is set in [`sources/repositories.yaml`](../sources/repositories.yaml) through a
reviewed pull request to this repository.

## The rule the build checks

A source record may carry two optional fields:

```yaml
- {id: aipe.magnetics-database, repository: 'https://github.com/AIPE-Labs/AIPE-Magnetics-Database',
   ref: ea0e6a24838df71be045d2d85dfea22b506ea29a, state: pinned, path: aipe.yaml,
   stage: graduated, release: v0.3.0}
```

- `release` names a version tag (`vMAJOR.MINOR.PATCH`). It requires
  `state: pinned`, and `ref` must be the commit of that tag. `refresh.py`
  verifies this against GitHub (`--remote`) or the checkout's tags
  (`--checkouts`) and refuses to write the lock if the tag is missing or points
  elsewhere.
- `stage: graduated` requires `release` and a repository under
  `https://github.com/AIPE-Labs/`. A record without `stage` is incubating.

Both fields are copied into `sources/snapshots.lock.json`. The offline build
fails on any difference between the source list and the lock, so a stage cannot
be changed without a refresh that re-verifies the tag.

The mechanical rule is necessary, not sufficient. Before a pull request sets
`stage: graduated`, the reviewer confirms the checklist below.

## Graduation checklist

Process rule first: **transfer the repository to AIPE-Labs, then start the work
session on it.** An agent session cannot follow a repository across a transfer,
so work begun before the move is stranded on the old address.

- [ ] MIT licence, declared both in `LICENSE` and in `aipe.yaml` (`license: MIT`).
- [ ] A tagged release (`vMAJOR.MINOR.PATCH`) on the default branch, with a
      changelog entry.
- [ ] CI is green on the default branch.
- [ ] `aipe.yaml` validates against the Registry schema
      (`python scripts/validate.py` in this repository) and its `repository`
      field is the AIPE-Labs address.
- [ ] An entry point for agents: a CLI, an MCP server, a plugin or a documented
      machine-readable interface.
- [ ] An entry point for people: a README plus documentation or a page.
- [ ] No large binaries and no secrets in the repository or its history.
- [ ] Data repositories only: the original input files are archived at import
      time. AIPE-Magnetics-Database lost 81 tables because an upstream file
      disappeared and no copy had been kept. Where an original cannot be
      redistributed (a datasheet PDF, a vendor model file), the record carries
      instead its SHA-256, the retrieval date and a durable identifier or link
      (DOI, document number with revision, or an archived URL), so that the
      exact file can be recognised again even though it is not stored.
- [ ] Data repositories only: the manifest declares `data_rights`, one entry per
      body of data with one rights status, and every entry's `basis` link resolves
      at the release tag (see `docs/manifest-authoring.md`, "Data rights").
- [ ] Examples and fixtures quote third-party values (a device's datasheet figures
      in a worked example) only with the source named. This is a reviewer's check;
      such values are outside `data_rights`.

## Recorded exceptions

A capability may graduate with a checklist item not fully met only when the
exception is written down here with its reason and who accepted it.

- **AIPE-PCB-Agent `v0.2.1`, "no large binaries".** Met for the working tree
  (69 MB; the largest files are KiCad boards and STEP and Gerber exports of a few
  MB each). Not met for the history: about 220 MB packed, including STEP exports
  of 40 to 60 MB from earlier examples. Accepted by the planning session because
  its review found no third-party material in the history and the owner chose
  not to rewrite it.
- **AIPE-PCB-Agent `v0.2.1`, scope of the capability.** The three DAB boards
  pass ERC but are not fully routed (26, 23 and 61 open connections). The
  capability generates routing candidates, not finished boards, and its status
  stays experimental.

## Groups

A source record may also carry `group: periphery`. It marks a capability that is
not part of the converter design flow (teaching, publishing, presentation,
catalogues); a record without `group` belongs to the design flow. The group only
arranges the generated index and is copied to `graduation.json`. It never changes
the stage, and like the stage it cannot be declared in a manifest.

## Where the stage is published

- `generated/aipe.md` lists graduated capabilities first, labels the rest as
  incubating, and states the stage and release in each capability section.
- `generated/graduation.json` is the machine-readable form:
  `{"schema_version", "rule", "capabilities": {<id>: {"stage", "group",
  "repository", "commit", "release"?}}}`.
- `generated/aipe.json` is unchanged: exactly `schema_version` and
  `capabilities`, each a complete manifest. Existing consumers that check this
  envelope keep working; read `graduation.json` alongside it for the stage.

## Graduating a capability

1. Transfer the repository to AIPE-Labs and update `repository` in its
   `aipe.yaml`.
2. Publish a tagged release from the default branch.
3. In `sources/repositories.yaml`, set the organisation address, `ref` to the
   tag's commit, `release` to the tag and `stage: graduated`.
4. Run `refresh.py`, `build_registry.py` and the tests; open a pull request.
