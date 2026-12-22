# Proposal 0002: say what rights the data carries

Status: accepted for implementation on 2026-12-22 and implemented in Registry `0.4.0`. The four open
questions at the end were answered by the planning session under the owner's delegation; the answers are
recorded there. The text above them is the proposal as written on 2026-12-20 against Registry `v0.3.12`,
with the makers' names in its examples replaced by neutral words; where the implementation differs it says
so in `CHANGELOG.md`.

## Problem

A manifest has one rights field, `license`. For every graduated capability it says `MIT`, and that is the
licence of the code. Two capabilities also publish data they did not create, and for that data the index
has no field at all:

- AIPE-Magnetics-Database: "every data record keeps the licence of its source", some of it `NOASSERTION`.
- AIPE-Semiconductor-Database: manufacturer model data published on the owner's determination with no
  licence named; 501 datasheet transcriptions whose makers' published terms restrict reuse, with no consent.

Today a reader learns this only from free-text `validation.limitations`, if the repository wrote it. In
Registry 0.3.11 it had not: the card said `Licence: MIT` over data whose rights the repository itself labels
`source_terms_restrict_reuse_no_consent`, and the validator's diagnostics did not change, because the
validator reads `license` and the tools' `licence_class` and nothing else. The gap was found by reading the
repository by hand. A reader of `llms.txt` still sees nothing: it carries task rows, not limitations.

So the index can print `Licence: MIT` next to a capability and be true about the code and silent about what
most users of a database come for.

## Decisions proposed

**1. The manifest gains an optional `data_rights` list.** One entry per body of data that has one rights
status. The Registry prints it and never writes it.

```yaml
data_rights:
  - scope: Model tables from one manufacturer (163 records)
    status: owner_determination          # see the vocabulary below
    licence: NOASSERTION                 # SPDX expression, or NOASSERTION when none is named
    basis: 'https://github.com/AIPE-Labs/AIPE-Example-Database/blob/v1.2.0/LICENSING.md'
  - scope: Datasheet tier, values transcribed from makers' datasheets (501 records)
    status: source_terms_restrict_reuse
    licence: NOASSERTION
    basis: 'https://github.com/AIPE-Labs/AIPE-Example-Database/blob/v1.2.0/LICENSING.md'
    reviewed: machine                    # none | machine | sample | person
```

- `scope`: plain words, 8 to 120 characters; what a reader would call that part of the data.
- `status`: one word from the vocabulary.
- `licence`: an SPDX expression when the data has a licence, `NOASSERTION` when it has none. Required, so
  that "no licence" is said and not left out.
- `basis`: an `https` link, at the release tag, to where the repository states and justifies the status.
- `reviewed` (optional): who has checked the values against their source. It is not a rights matter, but
  it is the other thing a card should not leave to prose, and it belongs to the same body of data.

**2. A small vocabulary for `status`**, ordered from clearest to least clear. Each is a statement a
maintainer can check against their own records, as with `status` and `maturity`.

| Value | Meaning |
| --- | --- |
| `own_work` | Created by the project; the `licence` given is the project's own grant. |
| `open_licence` | Published by its owner under the open licence named in `licence`; the record cites it. |
| `permission` | The owner gave permission for this use; `basis` shows where it is recorded. |
| `owner_determination` | No licence or permission; the repository owner decided to publish and `basis` gives the reasoning. |
| `source_terms_restrict_reuse` | The source's published terms were read, they restrict reuse, and no consent was obtained; published labelled so. |
| `not_established` | Nobody has read the source's terms. |
| `mixed` | Records carry their own status; `basis` links the per-record field and a count by status. |

`mixed` exists for a database that holds thousands of records from many sources (the magnetics case); it
must not become the default, so it requires the link to the counts.

**3. The index prints it where the licence is printed.** On the card, under `Licence:`, one line per entry:

```
Licence: `MIT` (code).
Data: Model tables from one manufacturer (163 records): owner determination, no licence named. [basis]
Data: Datasheet tier (501 records): source terms restrict reuse, no consent; machine-read, not reviewed by a person. [basis]
```

and in `llms.txt` one short marker on the capability's "How to start" row when any entry is not `own_work`
or `open_licence`: `data rights: see card`. That is the row an agent reads before it installs.

**4. The validator learns three checks.**

- error `data_rights_basis_not_pinned`: a `basis` link that points at a branch, not at a tag or commit.
- warning `data_rights_unclear`: any entry with `source_terms_restrict_reuse` or `not_established`. A
  warning, not an error: the owner may decide to publish, and has; the index's job is that nobody is
  surprised.
- warning `data_rights_not_declared`: a capability of `type: database` (or marked as data in
  `sources/diagram.yaml`) with no `data_rights` at all.

The graduation checklist gains one line for data repositories: `data_rights` is declared and every entry's
`basis` resolves at the release tag.

## What this does not do

- It does not decide whether data may be published. That stays with the owner; the field records the
  decision and where it is argued.
- It is not legal advice and makes no statement about any law. The vocabulary describes what the
  repository has done (read the terms or not, obtained consent or not), which is checkable, and not what a
  court would hold, which is not.
- It does not replace per-record rights fields in the databases. `mixed` points at them.
- It does not change `license`, which stays the code's licence, required as now.

## Cost

- Schema: one optional property, one `$defs` entry, one enum. Every manifest valid today stays valid.
  By the Registry's own rule this is a minor version (`0.4.0`), as `quickstart` and `tasks` were.
- Validator: three checks, about thirty lines. Generator: one function for the card lines, one marker in
  the start table. Tests for each.
- Two repositories would declare the field at their next release (the two databases). The others need
  nothing: a capability that publishes only its own code and its own example results has no entry, and the
  absence of `data_rights` on a non-database means "no third-party data", which the checklist already
  asks reviewers to confirm.

## Open questions, and how they were settled

Answered on 2026-12-22 by the planning session under the owner's delegation.

1. *Is `reviewed` wanted in this block, or should review status stay in `validation.limitations`?*
   It stays in the entry: it describes the same body of data, and a reader of a database needs both facts in
   one place. It is optional and means the lowest level that holds for every record in the scope. A split is
   stated in the `scope` words or by two entries.
2. *Should unclear rights show on the public card as a visible note, or only as the plain status line?*
   No mark on the card. The card prints the status in words, not the code, with the basis link; `llms.txt`
   carries "data rights: see card". The validator warning is for maintainers; the card states the fact
   without tone.
3. *For the magnetics database, is `mixed` acceptable, or one entry per source?*
   `mixed` is acceptable on the stated condition: its basis links, at the tag, a count of records by rights
   status. The project's own data layer may be an `own_work` entry beside it.
4. *Are third-party values copied into examples and fixtures of other repositories in scope?*
   Out of scope of the field. The graduation checklist gains a reviewer's line: examples quote third-party
   values only with the source named. To be revisited only if a repository ships more than a handful.

Two limits were set on the implementation: the two databases are not asked for a special release and
declare `data_rights` at their next ordinary one, so `data_rights_not_declared` shows for both until then;
and examples in the schema and the guide use a neutral placeholder, not a maker's name.
