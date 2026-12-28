# Building, refreshing and auditing the registry

## Reproduce the registry offline

Python 3.10 or newer is required. After installing the development dependencies,
the normal build performs no network requests:

```sh
python -m pip install -r requirements-dev.txt
python scripts/validate.py
python scripts/build_registry.py
python scripts/build_registry.py --check
python -m pytest -q
```

`generated/aipe.json` contains exactly `schema_version` and `capabilities` (complete
manifest objects, sorted by ID). `generated/llms.txt` is the short entry for agents: what
AIPE Labs is, a find-by-task table and links. `generated/capabilities/<id>.md` is one card
per capability. `generated/aipe.md` is the same content in one file, followed by the stage
and group tables. `generated/flow.svg` is the design flow as a picture (see below). `generated/quickstart-status.json` is written by `scripts/check_quickstart.py` when a maintainer
runs it for a records update, and only read by the build. The weekly "Quickstart check" workflow runs the same
script on a clean GitHub runner but writes nothing to the repository: it ends green when every declared start
passes and red, with the failing command and its output in the run summary, when one does not. `generated/graduation.json` records which capabilities are graduated and
which are incubating; see [graduation.md](graduation.md). Neither embeds build times, machine paths, or mutable network responses.
Website builds consume these artifacts; visitors need no GitHub connection.

The website parses the last cell ("Status") of the start table in `llms.txt`, so its shape is a contract:
`verified YYYY-MM-DD`, `not verified` or `missing: <field>[, <field>]`, optionally followed by `; <note>`.
A note is free text without `|`; today the only one is `data rights: see card`. A new note may be added
within this shape; any other change to the cell is agreed with the website first.

Markdown documentation links use the observed source commit. Local staging refs
without published PRs are labelled publication pending instead of linking missing
default-branch documents.

All configured sources are required. Missing files, invalid manifests, duplicate
IDs, unknown dependencies, required dependency cycles, incompatible versions,
source identity drift and tampered snapshots fail before writing generated files.
There is no successful partial index mode. A failed build leaves existing output
untouched; consumers must check the exit code before publishing it.

## Refresh sources and provenance

[`sources/repositories.yaml`](../sources/repositories.yaml) declares every canonical
repository, expected ID, manifest path and ref. `pinned` refs must be full commit
SHAs; `pending_pr` refs explicitly label staging work. Optional `stage` and `release`
fields mark graduated capabilities and are verified on refresh. To publish after review,
update records to upstream merged commit SHAs and `state: pinned`, then refresh.

```sh
# Capture exact working-tree bytes for a coordinated, unmerged change:
python scripts/refresh.py --checkouts ../
# Or explicitly opt in to remote refresh:
python scripts/refresh.py --remote
python scripts/build_registry.py
python scripts/build_registry.py --check
```

Remote refresh first resolves each declared ref to a GitHub commit and downloads
the manifest from that immutable commit. It only reads public GitHub repositories;
it does not use credentials, open PRs or write upstream. Pending branches on forks
must first become accessible through a canonical PR ref (`refs/pull/N/head`) or
an upstream commit; an unavailable ref fails the complete refresh.

Where the GitHub API is not reachable, check each repository out at its declared
ref (and fetch the release tag, if one is declared) under one directory and use
`--checkouts`; the lock then records `origin: local_checkout` for those bytes.

Local refresh records the observed Git HEAD and whether the manifest is dirty.
Dirty snapshots are labelled, never falsely attributed to that commit. Every
snapshot's exact bytes are SHA-256 pinned in `sources/snapshots.lock.json`, so the
offline build remains reproducible even during cross-repository PR staging. Review
the lock's `origin`, `commit`, `manifest_dirty`, `committed_at` and hash alongside
the snapshot diff. Refresh validates every input before changing snapshots.
The lock is written last; an interrupted refresh fails hash verification.

## Read-only maintenance

`validate.py` emits structured diagnostics: missing/invalid manifests, stale
repositories, unresolved licences, duplicate capabilities, dependency conflicts,
connector references/versions, documentation drift, deprecated replacements and
missing declared open alternatives. Overlap/staleness are review hints; old or
specialised tools are never deleted automatically.

```sh
python scripts/validate.py --checkouts ../ --stale-days 365 --today 2026-10-07
python scripts/validate.py --check-links
```

Network link checks are opt-in, bounded per request, and report HTTP/transport
failures as warnings; authentication, anti-bot rules and rate limits can cause
false positives. Offline CI does not depend on third-party uptime.
`--warnings-as-errors` enables stricter audit policy. Each CLI supports `--help`.
Future agents may propose changes through reviewed PRs; no discovery or audit
command rewrites source repositories.

## Relationship to the wider ecosystem

Registry discovers the capabilities of the canonical AIPE repositories: inputs,
outputs, dependencies, tool accessibility and integration maturity. Engineering
schemas and contracts belong to [AIPE-Core](https://github.com/AIPE-Labs/AIPE-Core).
The [awesome catalogue](https://github.com/FulongLi/awesome-open-source-power-electronics)
curates the wider engineering-tool ecosystem; Registry indexes AIPE's declared
capabilities and supported/evaluated integrations and does not copy that catalogue.

## The design-flow picture

`generated/flow.svg` is drawn by the build (`scripts/flow_diagram.py`) and shown at the top of
`generated/aipe.md`. It is one self-contained SVG: no script, no link, no embedded image, no date, no path;
light and dark colours through one style block. A new pin changes it; nothing else does. Whether a website
shows it is that website's decision.

What the picture shows comes from the manifests of the design-flow capabilities (not `group: periphery`):

- **Shared by every step**: `type` is `standard`, `registry` or `skill_collection`. Drawn in a panel of their
  own, without arrows.
- **The frame**: a capability that declares a dependency on more than half of the remaining ones runs them, so
  it frames the steps. The schema has no `type` or field that says "orchestrates the others"; the dependency
  count stands in for it. Without such a capability the frame is titled "Design flow".
- **Open data**: `type` is `database`. A data repository is not a step; it is drawn under the steps that draw
  on it. A step draws on a data repository when it declares a dependency on it (Magnetics Design on the
  Magnetics Database), or when the data repository names the step as a next step (the Semiconductor Database
  names Thermal Design; Thermal Design itself depends on Core alone).
- **Steps**: everything else, numbered in a topological order of the declared next steps (`tasks[].next`
  among steps, duplicates removed); where the order is free the smaller id comes first. A link that two or
  more other links already imply is dropped before ordering (transitive reduction). An arrow is drawn between
  two neighbouring steps only when that link is declared; links between steps that are not neighbours are not
  drawn, and the task tables list every declared next step. Declared links that form a cycle stop the build.

What the manifests do not hold is in `sources/diagram.yaml`, reviewed like the source list:

- a short `label` per capability the picture shows (1-22 characters; a shared capability 1-32; the frame 1-80);
- the external open-source `engine` a step drives (`name` and `label`); the manifests name engines only as
  free text under `quickstart.requires`;
- `role: data` for a data repository whose manifest type is not `database` (today the Magnetics Database,
  whose manifest says `tool`).

The build fails when a capability the picture shows has no entry, when an entry names a capability the
picture does not show, when a text does not fit its box, when a step would have more than two boxes under it
(data repositories by id, then the engine), or when there are more than seven steps. Box names are the
manifest names without the leading "AIPE"; a long name wraps onto a second line and the row grows. Widths
are estimated from character counts, because the build has no font metrics; the limits were set against the
picture as GitHub renders it.

If these labels prove stable they belong in the manifests as optional fields (`summary` for the label,
a structured `engine`), so that each repository reviews its own; until then a newly graduated step fails the
build here until it is labelled, instead of silently missing from the picture.
