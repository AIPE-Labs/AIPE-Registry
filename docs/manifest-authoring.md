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

## Data rights

`license` is the licence of the code. A capability that publishes data it did not create also says what
rights that data carries, in an optional `data_rights` list with one entry per body of data that has one
rights status. The Registry prints it under the licence line of the capability's card and never writes it.

```yaml
data_rights:
  - scope: Model tables from one manufacturer (163 records)
    status: owner_determination
    licence: NOASSERTION
    basis: 'https://github.com/AIPE-Labs/AIPE-Example-Database/blob/v1.2.0/LICENSING.md'
  - scope: Values transcribed from manufacturers' datasheets (501 records)
    status: source_terms_restrict_reuse
    licence: NOASSERTION
    basis: 'https://github.com/AIPE-Labs/AIPE-Example-Database/blob/v1.2.0/LICENSING.md'
    reviewed: machine
```

- `scope`: plain words, 8 to 120 characters; what a reader would call that part of the data.
- `status`: one value from the table below. It describes what the repository did, which can be checked,
  and not what a court would hold, which cannot. Nothing here is legal advice.
- `licence`: an SPDX expression when the data has a licence, `NOASSERTION` when none is named. Required,
  so that "no licence" is said and not left out.
- `basis`: an `https` link to where the repository states and argues the status. A link to GitHub must
  name a release tag or a full commit id, not a branch.
- `reviewed` (optional): who has compared the values with their source. Give the lowest level that holds
  for every record in the scope: `none` (entered and not compared since), `machine` (read or re-read by
  machine; no person has compared any record), `sample` (as `machine` for every record, and a person has
  compared a sample; say how many in the scope or at the basis), `person` (a person has compared every
  record). To state a split, say it in the `scope` words or use two entries.

| `status` | Meaning |
| --- | --- |
| `own_work` | Created by the project; `licence` is the project's own grant. |
| `open_licence` | Published by its owner under the open licence named in `licence`; the record cites it. |
| `permission` | The owner gave permission for this use; `basis` shows where it is recorded. |
| `owner_determination` | No licence and no permission is recorded; the repository owner decided to publish, and `basis` gives the reasoning. |
| `source_terms_restrict_reuse` | The source's published terms were read, they restrict reuse, and no consent was obtained; published labelled so. |
| `not_established` | Nobody has read the source's terms. |
| `mixed` | Records carry their own status; `basis` links, at the tag, a count of records by rights status. |

`mixed` is for a database with thousands of records from many sources; the project's own layer can stand
beside it as an `own_work` entry. A capability that publishes only its own code and its own example results
declares nothing. Third-party values quoted in an example or a fixture are outside this field; the source
is named where they are quoted.

What the validator does with it: a GitHub `basis` link that names a branch is the error
`data_rights_basis_not_pinned`; an entry with `source_terms_restrict_reuse` or `not_established` gives the
warning `data_rights_unclear`; a data repository (`type: database`, or marked as data in the Registry's
`sources/diagram.yaml`) without `data_rights` gives the warning `data_rights_not_declared`. The warnings are
for maintainers. The card states the fact in words with the basis link and carries no mark; `llms.txt` adds
"data rights: see card" to the capability's start row when an entry is neither `own_work` nor `open_licence`.

## What `status` and `maturity` mean

The two fields answer different questions. `status` says what the maintainers promise about change.
`maturity` says how much has been shown to work. Neither says anything about hardware: no value means that
a result was confirmed by measurement, unless the manifest's `validation.status` is `measured` and its
evidence names the measurement.

Declare the highest value whose test your repository passes today, or a lower one. A lower value than you
could claim is always allowed; a higher one is not. Re-read both fields against these tests at every
release and say in the changelog when a value changes and which test it now passes; a value left low for
no reason misleads as much as one set too high, because the site prints it next to the capability's name.
The Registry does not check these fields; reviewers and users can, because every test below can be applied
from outside the repository.

`status`

- `planned`: the capability is announced. There is no release a user could run.
- `experimental`: there is something to run, and the maintainers do not promise that commands, file formats
  or capability ids survive the next release. Test: the README or changelog says so, or recent releases
  changed them without a migration note.
- `active`: maintained, and documented commands, file formats and capability ids change only in a release
  whose changelog names the change and says what to use instead. Test: the default branch has passing CI,
  there is a tagged release, and the last breaking change in the changelog has such a note.
- `deprecated`: no further development. Test: the manifest description or README names what replaces it,
  or says that nothing does.

`maturity`

- `scaffold`: structure, documents and interfaces exist; no command yet produces the result the capability
  is named for, or the result is a placeholder.
- `prototype`: at least one documented case runs from start to finish and is exercised by a test in CI.
  Nothing is claimed outside the documented cases, and the manifest lists the limits.
- `usable`: all of the following. A tagged release exists. Each declared capability id has a documented
  command or procedure and a test. Install and self-test pass in a clean environment (when `quickstart` is
  declared, the Registry's weekly check shows this). The limits are documented, including what the
  self-test does not show. Where the capability computes engineering numbers, at least one result per kind
  is compared with something independent of its own code (an analytical solution, a published value,
  another tool) and the difference is stated; for a database, each value carries its source and, where the
  source states them, its conditions, and the manifest says whether the maintainers have checked the values
  against the source or only transcribed them. This is a comparison, not a measurement.
- `stable`: `usable`, and in addition a written compatibility rule exists and has held over at least two
  consecutive releases (the changelogs show no breaking change outside the rule), and at least one other
  released capability exercises this one in its own CI.

A capability that follows a procedure rather than computing (a skill collection, a registry, a catalogue)
is judged on the same lines without the numerical clause.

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
- `self_test` must exit 0 after `install`, from an empty directory, with nothing there except what
  `install` put there. For a data capability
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

A capability without a package (a skill collection, this Registry) starts from a clone of its release tag:

```yaml
quickstart:
  install: git clone --depth 1 --branch v0.3.1 https://github.com/AIPE-Labs/AIPE-Simulation-Skills
  requires: [python>=3.10, git]
  self_test: python AIPE-Simulation-Skills/scripts/validate_skills.py
  first_command: python AIPE-Simulation-Skills/scripts/list_skills.py
```

`install` and `self_test` run in the same empty directory, so the clone that `install` creates is there for
`self_test`; write paths relative to that directory. Name the tag, not the default branch, and list `git`
under `requires`. Add `&& python -m pip install -r <clone>/requirements.txt` when the scripts need packages.

Three things the first repositories that declared a start got wrong, so that the next ones do not:

- **Lower bounds must name published versions.** A dependency such as `aipe-core>=0.2.3` installs only if
  that version is on the package index, or reachable at the address the install line gives, on the day of
  the release. Publish the dependency first, then release; do not write a bound for a version that exists
  only on a branch.
- **Entry points and install lines point at the release tag.** A documentation link to the default branch
  describes whatever is there next month. Use `…/blob/vX.Y.Z/…` and `==X.Y.Z` or `@vX.Y.Z`, and change them
  in the same commit that changes the version.
- **Say what a pass does not show.** A self-test proves that the installation is complete and one known
  case reproduces. It does not prove the capability's results are right outside that case, that an external
  tool is installed, or that anything was measured. State this in `validation.limitations`, in the words a
  user would look for.

The index shows a command under "how to start" only when `install` and `self_test` are both declared, and
"verified" with a date only when `scripts/check_quickstart.py` passed both for the pinned release. The date is
that of the last check recorded with a records update, not of the last weekly run: the weekly run repeats the
check on a clean runner and reports a failure, but does not change the index.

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
