# Proposal 0001: a task-first index that says how to start

Status: agreed by the owner on 2026-12-05 and implemented in Registry `0.3.0`. The text below is the
proposal as agreed, written 2026-12-04 against Registry `v0.2.1`; where the implementation differs it says
so in `CHANGELOG.md` (the task table lists the design flow only, and a capability without `tasks` shows the
first sentence of its description, marked as such).

## Problem

`generated/aipe.md` is the page an agent reads to find an AIPE capability. Measured on `main`:

- 56 kB, eighteen capabilities in full, in one file.
- It opens with governance: graduated and incubating, design flow and periphery.
- It contains no command at all. `pip install`, `plugin install`, `uvx` and `npx` occur zero times.
- It names no next step from one capability to another.

So an agent can find that a capability exists and must then open that repository's README to do anything.
The manifest has nowhere to put the missing facts, which is why the index cannot print them.

## Decisions proposed

**1. The manifest gains an optional `quickstart` block.** The Registry prints it and never writes it.

```yaml
quickstart:
  install: 'python -m pip install "aipe-magnetics-database[mcp] @ git+https://github.com/AIPE-Labs/AIPE-Magnetics-Database@v0.4.0"'
  requires: [python>=3.10]                 # things the install command cannot bring: ngspice, FreeCAD, KiCad
  self_test: aipe-magnetics-db-mcp --self-test   # must exit 0 after `install`, with no network and no checkout
  first_command: aipe-magnetics-db materials list
  mcp: {command: aipe-magnetics-db-mcp, transport: stdio}
  plugins:
    - {host: claude-code, commands: ['claude plugin marketplace add AIPE-Labs/AIPE-Magnetics-Database',
                                     'claude plugin install aipe-magnetics-database@aipe-magnetics-database']}
  entry_points:                            # for people, and for agents that cannot install
    - {kind: explorer, url: 'https://aipe-labs.github.io/AIPE-Magnetics-Database/'}
    - {kind: dataset,  url: 'https://huggingface.co/datasets/AIPE-Labs/AIPE-Magnetics-Dataset'}
tasks:
  - task: Look up a magnetic material or core and its measured loss data
    capability: magnetics-material-lookup    # one of this manifest's own capability ids
    next: [aipe.magnetics-design]            # Registry ids of the usual next step
```

- `install` is one command that works from a clean environment. A capability that needs several commands
  writes them joined with `&&`; if it cannot be written, the field is left out.
- `install` is an opaque command. The Registry and the weekly job do not care where the package comes from:
  `pip install aipe-core` from PyPI and a `git+https://…@v0.2.1` URL are treated alike. The owner has
  decided to publish to PyPI, starting with `aipe-core` and `aipe-magnetics-database`; a repository changes
  its `install` line when its package is there, and nothing in the Registry changes.
- A package that depends on another AIPE package installs in one line only when that dependency can be
  resolved by the installer, in practice when both are on PyPI. Until then its honest `install` is the
  several commands joined with `&&`, in dependency order (the AIPE-Magnetics-Design row of the worked
  example is this case).
- `tasks` are declared by the capability, in its own words, because a task phrase is a claim about what the
  capability is for and only its repository can make it. `next` is declared too.
- The Registry also derives a second, weaker list of next steps: capabilities that declare a dependency on
  this one. It prints both and labels which is which. It does not derive task phrases.

**What the Registry validates.** Shape, and three things beyond shape:
every `tasks[].capability` is in the manifest's own `capabilities`; every `next` id exists in the index;
every `url` is https. It does not execute anything during the build, which stays offline and deterministic.

**2. "Runnable" is checked by a separate job, not by the build.** A new workflow, `quickstart.yml`, runs on
a schedule (weekly) and on demand, never on pull requests. For each graduated capability with a
`quickstart`, in a fresh virtual environment: run `install`, then `self_test`, with a time limit. It writes
`generated/quickstart-status.json` (`{id: {install, self_test, seconds, checked_at, release}}`) through a
pull request, so the result is reviewed like any other change. The index prints the status next to the
command: "verified 2026-12-04" or "not verified".

- A failure does not block the index. It changes one word on the page.
- Rule for recommendation: the task table shows a command under "how to start" only when `install` and
  `self_test` are declared. A capability without them stays in the table, and its cell says what is
  missing; it is never hidden.
- For a data capability, `self_test` must prove that data are present, for example by looking up one known
  record and failing when it is absent. A self-test that passes on an empty database is not accepted (the
  AIPE-Semiconductor-Database row of the worked example is this case).
- Cost, measured here on 2026-12-04 (table below): ten installs from tags took 4 to 14 s each, about 90 s in
  all, plus self-tests of a few seconds. One runner, a few minutes a week.
- Limit: this proves that the package installs and answers, on Linux, with the Python of the runner. It does
  not prove that the capability computes correctly or that `requires` tools are present.

**3. Generated files.**

| File | Content | Size today, estimated | Compatibility |
| --- | --- | --- | --- |
| `generated/llms.txt` | what AIPE Labs is (3 lines), the task table, links to the cards | 4 to 6 kB | new |
| `generated/capabilities/<id>.md` | one card per capability: stage, release, group, quickstart, tasks, tools, limitations, documentation | 2 to 5 kB each | new |
| `generated/aipe.md` | the same opening and task table, then all cards, then the governance tables | about 62 kB | **content changes**, name stays |
| `generated/aipe.json` | unchanged envelope; manifests carry the new optional fields once repositories add them | grows slowly | additive |
| `generated/graduation.json` | unchanged | 4.6 kB | none |
| `generated/quickstart-status.json` | result of the weekly job | about 3 kB | new |

Who is affected:

- **The website** (`tools/sync_ecosystem.py` pins and hash-locks `aipe.md` and `aipe.json`). It pins a
  Registry commit, so nothing changes until it moves the pin; when it does, both hashes change once and
  `aipe.md` has a new order. If it parses headings of `aipe.md`, it should read `aipe.json` and
  `graduation.json` instead; that session should confirm what it parses.
- **AIPE-Workflows** reads the index pinned at a Registry tag. `aipe.json` keeps its two top-level keys;
  new optional keys inside a manifest are ignored by a reader that does not know them. To be confirmed by
  that session.
- **Repositories that validate their manifest** against a pinned Registry: unaffected until they add
  `quickstart`, at which point they need the Registry version that knows the field.

**4. Versioning.** Optional fields only, so every manifest valid today stays valid. This is Registry
`0.3.0`: schema `$id` moves to `v0.3.0`, `schema_version` in manifests stays `0.1.0`. Order:
Registry 0.3.0 (schema, validator, generator, the job); then one small pull request per repository adding
`quickstart` and `tasks` and moving its Registry pin; the index fills as they are recorded.

**5. Relation to AIPE-Core proposal 0002** (`docs/proposals/0002-database-access.md`, not yet agreed).
That proposal sets what a *data server* offers: cards of at most 4 kB, a static read-only API, an
`llms.txt` at the site root, a root `AGENTS.md`. This proposal is the level above it: which server to go
to. Proposed division:

- The Registry's `llms.txt` lists capabilities and how to start them. It links to a data server's own
  `llms.txt` through an `entry_points` item of kind `llms_txt` and says nothing about that server's
  entities, tools or API paths. 0002 owns those.
- 0002's word "card" means an entity card (a material, a device). Here the per-capability file is a
  **capability card**; the two are always written with their qualifier.
- 0002 asks whether its conformance check should live in the Registry. Proposed answer: no. The Registry
  runs `self_test`; a data server's `self_test` is the right place to call its own 0002 conformance check.

**6. Opening lines**, the same in `llms.txt` and `aipe.md`:

> AIPE Labs publishes open engineering data, tools and agent workflows for power electronics.
> This index lists what exists today, how to start each one, and what usually comes next.
> Twelve capabilities are released and pinned at a version; the others are work in progress and are marked so.

The count is generated. No sentence claims a field wider than what the index holds, and the company behind
AIPE Labs is not named in these lines.

## Worked example: the task table today

Filled from the manifests and READMEs at the releases the Registry pins, on 2026-12-04. "How to start" is
what was run here in a fresh virtual environment (Python 3.13, Linux); nothing was taken from documentation
without running it. Task phrases are my reading of each manifest and would be replaced by the repository's
own. An empty cell is a finding, not an omission.

| Task | Capability | How to start (run here) | Result | Usual next |
| --- | --- | --- | --- | --- |
| Look up a magnetic material or core and its loss data | `aipe.magnetics-database` v0.4.0 | `pip install "aipe-magnetics-database[mcp] @ git+…/AIPE-Magnetics-Database@v0.4.0"` then `aipe-magnetics-db-mcp --self-test` | installs in 13 s; self-test exit 0; data ship in the package (1164 materials); explorer and dataset exist; plugin commands in README, **not run** | magnetics-design |
| Find a power semiconductor and evaluate its loss in a position | `aipe.semiconductor-database` v3.3.0 | `pip install "aipe-devices[mcp] @ git+…/AIPE-Semiconductor-Database@v3.3.0"` then `aipe-devices-mcp --self-test` | installs in 9 s; self-test exit 0; **the package ships no data**: `aipe-devices explore --search C3M0040120K` returns `[]` without a checkout. README documents only `pip install -e` from a checkout. Explorer exists | thermal-design |
| Design an inductor or transformer from waveforms | `aipe.magnetics-design` v0.5.0 | | **the one-line install fails**: it requires `aipe-magnetics-database>=0.4.0`, which is not on PyPI. The README's three commands (database, core, then design) work, 14 s; MCP self-test exit 0 | thermal-design, field-simulation |
| Analyse or simulate a DAB or three-phase inverter and produce component stress | `aipe.electrical-design` v0.5.0 | `pip install "aipe-electrical[sim] @ git+…/AIPE-Electrical-Design@v0.5.0"` then `aipe-electrical --help` | installs in 6 s. No self-test command; simulation needs ngspice. README documents only `pip install -e` | semiconductor-database, magnetics-design |
| Evaluate junction temperature and size a heat sink | `aipe.thermal-design` v0.3.0 | `pip install "aipe-thermal[core] @ git+…/AIPE-Thermal-Design@v0.3.0"` then `aipe-thermal --help` | installs in 9 s. No self-test command; `aipe-thermal dab-case` did not finish in 90 s here | field-simulation |
| Validate an Engineering State or Component Stress document | `aipe.core` v0.2.1 | `pip install "aipe-core[validation] @ git+…/AIPE-Core@v0.2.1"` then `aipe-core --help` | installs in 7 s. No self-test command | every other capability |
| Run a finite-element thermal or magnetic case | `aipe.field-simulation` v0.2.0 | | package installs in 6 s, but `aipe-fieldsim doctor` exits 1: Gmsh and Elmer are not brought by the install | |
| Generate a transformer or heat-sink CAD model | `aipe.cad-agent` v0.2.0 | | package installs in 6 s, but `aipe-cad find-freecad` exits 2: FreeCAD is not brought by the install | pcb-agent |
| Generate a KiCad power-stage board candidate | `aipe.pcb-agent` v0.2.1 | | package installs in 7 s and provides **no command**; needs KiCad and a checkout | |
| Run the 10 kW DAB design flow end to end | `aipe.workflows` v0.3.0 | | package installs in 7 s; `aipe-workflows doctor` runs and reports ngspice found, KiCad, FreeCAD, Gmsh and Elmer missing. The specialist packages are separate installs | |
| Follow a written procedure for LTspice, PLECS, Simulink, KiCad, FreeCAD and others | `aipe.simulation-skills` v0.3.0 | | no installable package; the skills are folders to copy from a checkout | electrical-design |
| Discover and validate capabilities | `aipe.registry` v0.2.1 | | no installable package; scripts run from a checkout | |

Reading it against the rule in decision 2: two capabilities could be recommended to an agent today with a
command and a self-test that pass (the two databases), and one of those answers with an empty database.
Four more install in one command and lack only a self-test. Six cannot be started by one command, each for
a reason that is now written down. That is the list of small pull requests decision 4 would schedule.

## Decisions taken

The three questions this draft left open were put to the owner by the planning session, which relayed the
answer on 2026-12-04; it was not given in this repository's own session.

1. Capabilities whose "how to start" is empty are shown in the task table, and the cell says what is missing.
2. The runnable check runs weekly; a "verified" date up to seven days old is acceptable.
3. A data capability's `self_test` must prove that data are present.

The owner agreed to implementation in this repository's session on 2026-12-05.
