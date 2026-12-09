# Authoring and validating a capability manifest

Each AIPE repository owns an `aipe.yaml`. The normative contract is
[`schema/capability-manifest.schema.json`](../schema/capability-manifest.schema.json),
JSON Schema 2020-12, version `0.1.0`. Unknown fields are errors; domain additions
use a namespaced `extensions` key. YAML must use JSON-compatible scalar values,
unique string keys and quoted dates. Custom tags, recursive aliases and nonfinite
numbers are rejected.

## Identity and licence

`repository` always names the canonical upstream, even in a fork. `license` is an
SPDX identifier/expression or `NOASSERTION` where rights are unresolved. The
validator does not claim to audit SPDX expressions or legal ownership. Registry
code is MIT; other repositories' rights are not changed by being indexed.

## Compatibility and dependencies

`compatibility.core` and `compatibility.engineering_state` name the contract line
the capability is written against: `0.1.x` or `0.2.x`. A contract line is a
generation of the AIPE-Core contracts, not the version of the repository.
`integration` is `native`, `mapped`, or `none`: documentation mapping alone is
`mapped`; `none` does not claim state IO. A matching line is not proof of an
executed adapter or physically validated result.

Dependencies reference Registry IDs with a contract line as `version`; external
tools and connectors belong in their dedicated arrays. Required dependencies must
be acyclic; optional dependencies still need known IDs. A dependency id must be one
of the manifests given to the validator or a capability the Registry indexes; in the
second case the validator warns `dependency_not_given`, because it cannot compare
contract lines without that manifest. Pass the dependency's manifest to have the
lines checked. The validator checks lines
as follows:

- The indexed AIPE-Core release decides which lines are served. Core 0.1 serves
  `0.1.x`; Core 0.2 ships the 0.1.0 schemas frozen and serves `0.1.x` and `0.2.x`.
  The table is `CORE_SERVES` in `scripts/registry.py`; a Core release line that is
  not in it serves nothing, so the table has to be extended on purpose. When
  manifests are passed to `validate.py` explicitly there is no pinned release, and
  the line Core declares in its own `compatibility.core` is looked up in the same
  table instead.
- `compatibility.core` must be a served line (error `unserved_contract_line`).
- A dependency on `aipe.core` must name a served line and the same line as
  `compatibility.core` (error `dependency_conflict`).
- A dependency on any other capability whose `compatibility.core` differs from the
  line named in the dependency is reported as the warning `contract_line_mismatch`.
  It does not stop the build, because repositories move from one line to the next
  one at a time; whether the two interoperate is for their own tests to show.

## How to start, and tasks

Both blocks are optional. They exist so that an agent reading the index can act without opening a README.
The Registry prints them and never writes them.

```yaml
quickstart:
  install: 'python -m pip install "aipe-magnetics-database[mcp]==0.4.1"'
  requires: [python>=3.10]
  self_test: aipe-magnetics-db-mcp --self-test
  first_command: aipe-magnetics-db materials list
  mcp: {command: aipe-magnetics-db-mcp, transport: stdio}
  plugins:
    - {host: claude-code, commands: ['claude plugin marketplace add AIPE-Labs/AIPE-Magnetics-Database',
                                     'claude plugin install aipe-magnetics-database@aipe-magnetics-database']}
  entry_points:
    - {kind: explorer, url: 'https://aipe-labs.github.io/AIPE-Magnetics-Database/'}
tasks:
  - task: Look up a magnetic material or core and its measured loss data
    capability: magnetics-material-lookup
    next: [aipe.magnetics-design]
```

- `install` is one line that works from an empty environment. Where the package comes from does not matter:
  PyPI or a `git+https://…@vX.Y.Z` address. A package that depends on another AIPE package installs in one
  line only when the installer can resolve that dependency; until then write the commands in dependency
  order joined with `&&`. If no such line exists, leave `install` out: the index then says so.
- `requires` lists what `install` cannot bring (ngspice, FreeCAD, KiCad, a Python version).
- `self_test` must exit 0 after `install`, from an empty directory, with no checkout. For a data capability
  it must prove that data are present, for example by looking up one known record: a self-test that passes
  on an empty database is a defect.
- `entry_points` kinds: `explorer`, `dataset`, `documentation`, `api`, `llms_txt`. A data server links its
  own `llms.txt` here; the Registry's `llms.txt` says nothing about that server's entities or API.
- A `task` is a short phrase in the repository's own words, without `|`. `capability` is one of the
  manifest's capability ids. `next` is optional and lists Registry ids of what usually follows; the index
  also shows who depends on the capability, labelled as derived.
- `next` points downstream, at capabilities that are not dependencies. A repository therefore validates
  its manifest alone or with its dependencies, as before, and does **not** add downstream manifests to its
  CI: a `next` id is accepted when it is one of the manifests given or any capability id in the source
  list of the Registry checkout that runs the validator. A misspelt id, an id the Registry does not index,
  and the capability naming itself are errors (`unknown_next_step`).

The index shows a command under "how to start" only when `install` and `self_test` are both declared, and
"verified" only after the weekly check passed both for the pinned release (`scripts/check_quickstart.py`).

## Tools and connectors

Tool `licence_class` distinguishes `open_source`, `free_proprietary`, `commercial`.
Proprietary integrations are optional at repository level. Skill-specific required
licences must be stated in the skill's own metadata. Capability overlap does not
establish physical fidelity or a one-to-one tool replacement. Connector `evaluated`
does not mean installed, trusted, or supported; record licence, versions, platforms
and security notes. Registry never executes connectors or engineering tools.

## Validating manifests

The checked-in snapshots:

```sh
python scripts/validate.py
```

For a multi-repository change with all sibling checkouts under `../` (the layout
used by the AIPE workspace), or with explicit files:

```sh
python scripts/validate.py --checkouts ../ --today 2026-10-07
python scripts/discover.py --checkouts ../ --output discovered.json
python scripts/build_registry.py --checkouts ../ --output-dir staging
python scripts/validate.py ../AIPE-Core/aipe.yaml aipe.yaml
```

Include the complete dependency set. Local checkout validation checks that
documentation and evidence files remain within the repository and actually exist.
Snapshot-only validation checks path safety but cannot establish file existence.
Each CLI supports `--help`.
