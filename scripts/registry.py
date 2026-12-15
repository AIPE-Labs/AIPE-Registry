"""Shared discovery/validation. No network calls happen without an explicit flag."""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import math
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote, urlsplit
from urllib.request import Request, urlopen

import yaml
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
VERSION = "0.1.0"


class RegistryError(ValueError):
    """Input cannot produce a complete, trustworthy registry."""


class UniqueLoader(yaml.SafeLoader):
    """Reject duplicate mapping keys instead of silently taking the last one."""


# YAML 1.2 treats words such as on/off/yes/no as strings, not booleans.
UniqueLoader.yaml_implicit_resolvers = {
    key: [(tag, pattern) for tag, pattern in values if tag != 'tag:yaml.org,2002:bool']
    for key, values in yaml.SafeLoader.yaml_implicit_resolvers.items()
}
UniqueLoader.add_implicit_resolver('tag:yaml.org,2002:bool', re.compile(r'^(?:true|True|TRUE|false|False|FALSE)$'), list('tTfF'))


def _mapping(loader, node, deep=False):
    result = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if not isinstance(key, str):
            raise RegistryError("YAML object keys must be strings")
        if key in result:
            raise RegistryError(f"duplicate YAML key: {key}")
        result[key] = loader.construct_object(value_node, deep=deep)
    return result


UniqueLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _mapping)


def _json_values(value, seen=None):
    seen = set() if seen is None else seen
    if isinstance(value, (list, dict)):
        if id(value) in seen:
            raise RegistryError("recursive YAML aliases are unsupported")
        seen.add(id(value))
        for item in (value.values() if isinstance(value, dict) else value):
            _json_values(item, seen)
        seen.remove(id(value))
    elif value is not None and type(value) not in (str, bool, int, float):
        raise RegistryError("only JSON-compatible YAML values are supported; quote dates")
    elif isinstance(value, float) and not math.isfinite(value):
        raise RegistryError("non-finite numbers are unsupported")


def parse_yaml(data, label="input"):
    try:
        value = yaml.load(data, Loader=UniqueLoader)
        _json_values(value)
        return value
    except (yaml.YAMLError, RegistryError) as exc:
        raise RegistryError(f"{label}: {exc}") from exc


def read_yaml(path):
    try:
        return parse_yaml(Path(path).read_text(encoding="utf-8-sig"), str(path))
    except OSError as exc:
        raise RegistryError(str(exc)) from exc


def json_text(value):
    return json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True, allow_nan=False) + "\n"


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def confined(root, relative):
    """Do not permit manifest paths, symlinks, or documentation to escape a root."""
    if not isinstance(relative, str) or re.match(r"^[A-Za-z]+:", relative) or "\\" in relative:
        raise RegistryError(f"not a repository-relative path: {relative}")
    root = Path(root).resolve()
    candidate = (root / unquote(relative)).resolve()
    if not candidate.is_relative_to(root):
        raise RegistryError(f"path escapes repository: {relative}")
    return candidate


GRADUATED_ORGANISATION = "https://github.com/AIPE-Labs/"
STAGES = ("graduated", "incubating")
# A capability is part of the converter design flow unless the source list says it is periphery
# (teaching, publishing, presentation, catalogues). The group never changes the stage.
GROUPS = ("design-flow", "periphery")
CORE_ID = "aipe.core"
# Contract lines (`0.1.x`, `0.2.x`) name a generation of the Core contracts. Which lines a Core release serves is a
# fact about that release, recorded here: Core 0.2 ships the 0.1.0 schemas frozen and validates 0.1.0 documents
# unchanged, so it serves both. A Core release line missing from this table serves nothing, which makes every
# dependency on Core an error until the table is extended on purpose.
CORE_SERVES = {"0.1": ("0.1.x",), "0.2": ("0.1.x", "0.2.x")}


def group_of(provenance):
    return (provenance or {}).get("group", GROUPS[0])


def core_lines(entry):
    """Contract lines served by the Core entry: from its pinned release, else from the line its manifest declares."""
    release = (entry.get("provenance") or {}).get("release")
    if release:
        return CORE_SERVES.get(".".join(release.removeprefix("v").split(".")[:2]), ())
    # Explicit manifests carry no release (a repository validating itself next to a Core checkout). The line Core
    # declares for itself then stands in for its release line and goes through the same table.
    return CORE_SERVES.get(entry["manifest"]["compatibility"]["core"].removesuffix(".x"), ())
RELEASE_TAG = r"v[0-9]+\.[0-9]+\.[0-9]+(-[0-9A-Za-z.]+)?"


def check_graduation(record):
    """The Registry, not the indexed repository, decides the stage; the rule is mechanical.

    `release` claims that the pinned commit is the commit of that release tag (refresh verifies the claim).
    `stage: graduated` additionally requires the repository to live in the AIPE-Labs organisation.
    """
    ident, stage, release = record["id"], record.get("stage", "incubating"), record.get("release")
    if stage not in STAGES:
        raise RegistryError(f"{ident}: stage must be graduated or incubating")
    if record.get("group", GROUPS[0]) not in GROUPS:
        raise RegistryError(f"{ident}: group must be one of {', '.join(GROUPS)}")
    if release is not None:
        if not re.fullmatch(RELEASE_TAG, release):
            raise RegistryError(f"{ident}: release must be a version tag such as v0.1.0")
        if record["state"] != "pinned":
            raise RegistryError(f"{ident}: a release tag requires a pinned commit")
    if stage == "graduated":
        if not record["repository"].startswith(GRADUATED_ORGANISATION):
            raise RegistryError(f"{ident}: a graduated capability must live under {GRADUATED_ORGANISATION}")
        if release is None:
            raise RegistryError(f"{ident}: a graduated capability must be pinned at a tagged release")


def stage_of(provenance):
    return (provenance or {}).get("stage", "incubating")


def source_records(path=ROOT / "sources/repositories.yaml"):
    document = read_yaml(path)
    if not isinstance(document, dict) or set(document) != {"schema_version", "repositories"} or document["schema_version"] != VERSION:
        raise RegistryError("invalid sources document or schema_version")
    records = document["repositories"]
    if not isinstance(records, list) or not records:
        raise RegistryError("sources must contain at least one repository")
    ids, repos = set(), set()
    for record in records:
        required = {"id", "repository", "ref", "state", "path"}
        if not isinstance(record, dict) or not required <= set(record) <= required | {"stage", "release", "group"} or not all(isinstance(v, str) for v in record.values()):
            raise RegistryError(f"invalid source record: {record}")
        if not re.fullmatch(r"[a-z][a-z0-9-]*(\.[a-z][a-z0-9-]*)+", record["id"]):
            raise RegistryError(f"invalid source ID: {record['id']}")
        if not re.fullmatch(r"https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", record["repository"]):
            raise RegistryError(f"invalid source repository: {record['repository']}")
        if record["state"] not in {"pinned", "pending_pr"} or not record["ref"]:
            raise RegistryError("source must declare pinned or pending_pr state and a ref")
        if record["state"] == "pinned" and not re.fullmatch(r"[a-f0-9]{40}", record["ref"]):
            raise RegistryError("pinned source ref must be an immutable 40-character commit")
        check_graduation(record)
        confined(Path(path).parent, record["path"])
        if record["id"] in ids or record["repository"] in repos:
            raise RegistryError(f"duplicate source ID or repository: {record['id']}")
        ids.add(record["id"])
        repos.add(record["repository"])
    return sorted(records, key=lambda item: item["id"])


def git_info(root, manifest_path):
    def git(*args):
        completed = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, check=False)
        if completed.returncode:
            raise RegistryError(f"cannot inspect Git provenance in {root}: {completed.stderr.strip()}")
        return completed.stdout.strip()
    return {"commit": git("rev-parse", "HEAD"),
            "committed_at": git("log", "-1", "--format=%cI"),
            "manifest_dirty": bool(git("status", "--porcelain", "--", manifest_path))}


def discover(sources=ROOT / "sources/repositories.yaml", checkouts=None):
    records = source_records(sources)
    result = []
    lock = None
    if checkouts is None:
        lock_path = Path(sources).parent / "snapshots.lock.json"
        lock = read_yaml(lock_path)
        if not isinstance(lock, dict) or lock.get("schema_version") != VERSION or not isinstance(lock.get("sources"), list):
            raise RegistryError("invalid snapshot lock")
        required_lock_fields = {'id', 'repository', 'ref', 'state', 'path', 'commit', 'committed_at', 'manifest_dirty', 'origin', 'snapshot', 'sha256'}
        for item in lock['sources']:
            if not isinstance(item, dict) or not required_lock_fields <= set(item) <= required_lock_fields | {'stage', 'release', 'group'}:
                raise RegistryError('invalid snapshot provenance fields')
            if not isinstance(item['commit'], str) or not re.fullmatch(r'[a-f0-9]{40}', item['commit']):
                raise RegistryError('snapshot provenance requires an immutable commit')
            if not isinstance(item['sha256'], str) or not re.fullmatch(r'[a-f0-9]{64}', item['sha256']):
                raise RegistryError('snapshot provenance requires a SHA-256 digest')
            if type(item['manifest_dirty']) is not bool or item['origin'] not in {'local_checkout', 'remote'}:
                raise RegistryError('invalid snapshot origin/dirty flag')
        locked = {item["id"]: item for item in lock["sources"]}
        if len(locked) != len(lock["sources"]) or set(locked) != {r["id"] for r in records}:
            raise RegistryError("snapshot lock does not exactly cover configured sources")
    for source in records:
        if checkouts is not None:
            root = Path(checkouts).resolve() / source["repository"].rsplit("/", 1)[1]
            path = confined(root, source["path"])
            manifest = read_yaml(path)
            provenance = {**source, **git_info(root, source["path"])}
        else:
            root = None
            provenance = locked[source["id"]]
            for field in ("repository", "ref", "path", "state", "stage", "release", "group"):
                if provenance.get(field) != source.get(field):
                    raise RegistryError(f"source/lock {field} drift: {source['id']}; refresh snapshots")
            path = confined(Path(sources).parent, provenance["snapshot"])
            try:
                data = path.read_bytes()
            except OSError as exc:
                raise RegistryError(str(exc)) from exc
            if sha256(data) != provenance.get("sha256"):
                raise RegistryError(f"snapshot hash mismatch: {source['id']}")
            manifest = parse_yaml(data.decode("utf-8-sig"), str(path))
        if not isinstance(manifest, dict) or manifest.get("id") != source["id"] or manifest.get("repository") != source["repository"]:
            raise RegistryError(f"manifest/source identity mismatch: {source['id']}")
        result.append({"manifest": manifest, "root": root, "provenance": provenance})
    return result


def indexed_ids():
    """Ids of every capability in this checkout's source list; empty if the list cannot be read."""
    try:
        return {record["id"] for record in source_records()}
    except (RegistryError, OSError, UnicodeError):
        return set()


def validate(entries, today=None, stale_days=365, check_links=False):
    schema = json.loads((ROOT / "schema/capability-manifest.schema.json").read_text(encoding="utf-8"))
    checker = FormatChecker()
    if 'uri' not in checker.checkers:
        raise RegistryError('URI format validation is unavailable; install requirements-dev.txt with jsonschema[format]')
    validator = Draft202012Validator(schema, format_checker=checker)
    diagnostics = []

    def report(severity, code, ident, message):
        diagnostics.append({"severity": severity, "code": code, "id": ident, "message": message})

    valid = []
    for entry in entries:
        manifest = entry["manifest"]
        ident = manifest.get("id", "<unknown>") if isinstance(manifest, dict) else "<unknown>"
        errors = list(validator.iter_errors(manifest))
        for error in errors:
            pointer = "/" + "/".join(str(part) for part in error.absolute_path)
            report("error", "schema", ident, f"{pointer}: {error.message}")
        if not errors:
            valid.append(entry)
    ids, repos, capabilities, graph = {}, {}, {}, {}
    core = next((e for e in valid if e["manifest"]["id"] == CORE_ID), None)
    served = core_lines(core) if core else None
    today = today or dt.date.today()
    urls = {}
    for entry in valid:
        manifest, root = entry["manifest"], entry.get("root")
        ident = manifest["id"]
        if ident in ids:
            report("error", "duplicate_id", ident, "capability IDs must be unique")
        if manifest["repository"] in repos:
            report("error", "duplicate_repository", ident, "one canonical manifest per repository is required")
        ids[ident], repos[manifest["repository"]] = manifest, ident
        graph[ident] = [d["id"] for d in manifest["dependencies"] if not d["optional"]]
        for capability in manifest["capabilities"]:
            capabilities.setdefault(capability, []).append(ident)
        for kind in ("tools", "connectors", "dependencies"):
            values = [item["id"] for item in manifest[kind]]
            if len(values) != len(set(values)):
                report("error", "duplicate_member", ident, f"duplicate IDs in {kind}")
        tool_ids = {t["id"] for t in manifest["tools"]}
        open_capabilities = {c for t in manifest["tools"] if t["licence_class"] == "open_source" for c in t["capabilities"]}
        for tool in manifest["tools"]:
            urls.setdefault(tool["url"], []).append(ident)
            if not tool["interfaces"]:
                report("warning", "unsupported_tool", ident, f"{tool['id']} declares no automation interface")
            if tool["licence_class"] != "open_source":
                missing = sorted(set(tool["capabilities"]) - open_capabilities)
                if missing:
                    report("warning", "missing_open_alternative", ident, f"{tool['id']}: {', '.join(missing)}; review fidelity and limitations")
        for connector in manifest["connectors"]:
            if connector["tool"] not in tool_ids:
                report("error", "unsupported_connector_tool", ident, f"{connector['id']} references unknown tool {connector['tool']}")
            urls.setdefault(connector["repository"], []).append(ident)
            if connector["status"] == "supported" and not connector["supported_versions"]:
                report("warning", "unversioned_connector", ident, connector["id"])
        references = manifest["documentation"] + manifest["validation"]["evidence"]
        for reference in references:
            if reference.startswith("https://"):
                urls.setdefault(reference, []).append(ident)
            else:
                try:
                    # Even snapshots reject traversal; existence needs a checkout.
                    reference_path = urlsplit(reference).path
                    path = confined(root or ROOT, reference_path)
                    if root and not path.is_file():
                        report("error", "documentation_drift", ident, f"missing file: {reference}")
                except RegistryError as exc:
                    report("error", "unsafe_reference", ident, str(exc))
        provenance = entry.get("provenance", {})
        if provenance.get("committed_at"):
            try:
                committed = dt.datetime.fromisoformat(provenance["committed_at"].replace("Z", "+00:00")).date()
                if (today - committed).days > stale_days:
                    report("warning", "stale_repository", ident, f"last observed commit {committed}; review activity, do not auto-delete")
            except ValueError:
                report("error", "invalid_provenance", ident, "invalid committed_at timestamp")
        if provenance.get("manifest_dirty"):
            report("warning", "uncommitted_snapshot", ident, "manifest bytes are hash-pinned but not committed at the observed Git revision")
        if manifest["status"] == "deprecated":
            report("warning", "legacy_replacement", ident, "review replacement/migration documentation before use")
        if manifest["license"] == "NOASSERTION":
            report("warning", "unresolved_license", ident, "rights remain unconfirmed; no open-source licence inferred")
    # A next step points downstream, at a capability that is not a dependency and so is usually absent when a
    # repository validates its own manifest. It is therefore checked against every id the Registry indexes as well
    # as the manifests given. For the full index the two sets are the same, so that check is unchanged.
    known = set(ids) | indexed_ids()
    for ident, manifest in sorted(ids.items()):
        for task in manifest.get("tasks", []):
            if task["capability"] not in manifest["capabilities"]:
                report("error", "unknown_task_capability", ident, f"task names {task['capability']}, which this manifest does not declare")
            for target in task.get("next", []):
                if target == ident or target not in known:
                    report("error", "unknown_next_step", ident, f"task '{task['task']}' names next step {target}")
        line = manifest["compatibility"]["core"]
        if served is not None and ident != CORE_ID and line not in served:
            report("error", "unserved_contract_line", ident, f"compatibility.core {line} is not served by the indexed {CORE_ID} ({', '.join(served) or 'none'})")
        for dependency in manifest["dependencies"]:
            target = ids.get(dependency["id"])
            if target is None and dependency["id"] in known:
                # Indexed by the Registry but not among the manifests given: the id is real, its contract line
                # cannot be compared here. Say so instead of failing a repository that validates its manifest alone.
                report("warning", "dependency_not_given", ident, f"{dependency['id']} is indexed but its manifest was not given; its contract line was not checked")
            elif target is None:
                report("error", "unknown_dependency", ident, dependency["id"])
            elif dependency["id"] == CORE_ID:
                # A dependency on Core names the contract line the dependent is written against.
                if dependency["version"] not in served:
                    report("error", "dependency_conflict", ident, f"incompatible dependency: {CORE_ID} {dependency['version']} is not served ({', '.join(served) or 'none'})")
                elif dependency["version"] != line:
                    report("error", "dependency_conflict", ident, f"incompatible dependency: depends on {CORE_ID} {dependency['version']} but declares compatibility.core {line}")
            elif dependency["version"] != target["compatibility"]["core"]:
                # Two capabilities written against different Core lines can still be indexed together while
                # repositories move one by one; whether they interoperate is for their own tests to show.
                report("warning", "contract_line_mismatch", ident, f"{dependency['id']} is consumed as {dependency['version']} but declares compatibility.core {target['compatibility']['core']}")
    # Detect required-dependency cycles once per cycle component.
    visited, active, cycles = set(), [], set()

    def visit(ident):
        if ident in active:
            cycles.add(tuple(sorted(active[active.index(ident):])))
            return
        if ident in visited:
            return
        active.append(ident)
        for target in sorted(graph.get(ident, [])):
            visit(target)
        active.pop()
        visited.add(ident)

    for ident in sorted(graph):
        visit(ident)
    for cycle in sorted(cycles):
        report("error", "dependency_cycle", cycle[0], ", ".join(cycle))
    for capability, owners in sorted(capabilities.items()):
        if len(owners) > 1:
            report("warning", "duplicate_capability", owners[0], f"{capability}: {', '.join(sorted(owners))}; may be intentional alternatives")
    if check_links:
        for url, owners in sorted(urls.items()):
            try:
                request = Request(url, headers={"User-Agent": "AIPE-Registry/0.1", "Range": "bytes=0-0"})
                with urlopen(request, timeout=10) as response:
                    response.read(1)
            except Exception as exc:  # Maintenance failures are reported, never rewritten.
                report("warning", "dead_link", sorted(owners)[0], f"{url}: {type(exc).__name__}: {exc}")
    return sorted(diagnostics, key=lambda d: (d["severity"], d["id"], d["code"], d["message"]))


def require_valid(entries, **kwargs):
    diagnostics = validate(entries, **kwargs)
    errors = [d for d in diagnostics if d["severity"] == "error"]
    if errors:
        raise RegistryError("validation failed; no output written:\n" + "\n".join(f"{d['id']} [{d['code']}] {d['message']}" for d in errors))
    return diagnostics


def document(entries):
    return {"schema_version": VERSION, "capabilities": sorted([e["manifest"] for e in entries], key=lambda m: m["id"])}


def graduation(entries):
    """Stage of every capability, decided by the Registry source list and never by a manifest."""
    result = {}
    for entry in entries:
        manifest, provenance = entry["manifest"], entry.get("provenance") or {}
        item = {"stage": stage_of(provenance), "group": group_of(provenance), "repository": manifest["repository"]}
        for field in ("commit", "release"):
            if provenance.get(field):
                item[field] = provenance[field]
        result[manifest["id"]] = item
    return {"schema_version": VERSION,
            "rule": "graduated = listed as graduated in the Registry source list, repository under "
                    f"{GRADUATED_ORGANISATION}, pinned at the commit of a tagged release; everything else is incubating",
            "capabilities": dict(sorted(result.items()))}


OPENING = ("AIPE Labs publishes open engineering data, tools and agent workflows for power electronics.",
           "This index lists what exists today, how to start each one, and what usually comes next.")
SUBTITLES = {"design-flow": "Design flow", "periphery": "Periphery"}


def _escape(value):
    return str(value).replace("&", "&amp;").replace("<", "&lt;").replace("|", "\\|").replace("\n", " ")


def _code(value):
    """Inline code that survives a Markdown table cell."""
    return "`" + str(value).replace("`", "'").replace("|", "\\|") + "`"


def quickstart_status(status, manifest, source):
    """'verified YYYY-MM-DD' when the weekly job passed install and self-test for the pinned release, else None."""
    record = ((status or {}).get("capabilities") or {}).get(manifest["id"])
    if not record or record.get("release") != (source or {}).get("release"):
        return None
    if record.get("install") == "passed" and record.get("self_test") == "passed":
        return f"verified {record['checked_at'][:10]}"
    return None


def how_to_start(manifest, source, status):
    """One table cell: the command when install and self-test are declared, otherwise what is missing."""
    quick = manifest.get("quickstart") or {}
    missing = [f"`quickstart.{field}`" for field in ("install", "self_test") if field not in quick]
    if missing:
        return "Not ready to start with one command. Missing: " + ", ".join(missing) + "."
    verified = quickstart_status(status, manifest, source) or "not verified"
    parts = [_code(quick["install"]), f"self-test {_code(quick['self_test'])} ({verified})"]
    if "mcp" in quick:
        parts.append(f"MCP server {_code(quick['mcp']['command'])}")
    for entry in quick.get("entry_points", []):
        parts.append(f"[{entry['kind'].replace('_', ' ')}]({entry['url']})")
    return "; ".join(parts)


def _ordered(payload, provenance):
    """Graduated before incubating, design flow before periphery, then by id (the payload order)."""
    return [m for stage in STAGES for group in GROUPS for m in payload["capabilities"]
            if stage_of(provenance.get(m["id"])) == stage and group_of(provenance.get(m["id"])) == group]


def _dependents(payload):
    result = {}
    for m in payload["capabilities"]:
        for dependency in m["dependencies"]:
            result.setdefault(dependency["id"], []).append(m["id"])
    return result


def opening_lines(payload, provenance):
    released = sum(1 for m in payload["capabilities"] if stage_of(provenance.get(m["id"])) == "graduated")
    count = f"{released} of {len(payload['capabilities'])} capabilities are released and pinned at a version; the others are work in progress and are marked so."
    return [*OPENING, count]


def task_table(payload, provenance, status=None, card_link=None):
    """Find-by-task table of the design flow. Rows are never hidden: an empty start says what is missing."""
    card_link = card_link or (lambda m: None)
    names = {m["id"]: m["name"] for m in payload["capabilities"]}
    lines = ["| Task | Capability | How to start | Usual next step |", "| --- | --- | --- | --- |"]
    for m in _ordered(payload, provenance):
        source = provenance.get(m["id"])
        if group_of(source) != "design-flow":
            continue
        release = (source or {}).get("release")
        label = f"{_escape(m['name'])} (`{m['id']}`), " + (f"`{release}`" if release else "work in progress")
        if card_link(m):
            label = f"[{_escape(m['name'])}]({card_link(m)}) (`{m['id']}`), " + (f"`{release}`" if release else "work in progress")
        start = how_to_start(m, source, status)
        tasks = m.get("tasks") or [None]
        for task in tasks:
            # Without declared tasks the capability's own description stands in, marked as such.
            summary = m["description"].split(". ")[0].rstrip(".")
            summary = summary if len(summary) <= 160 else summary[:157].rsplit(" ", 1)[0] + " ..."
            phrase = _escape(task["task"]) if task else "*No task declared; from its description:* " + _escape(summary) + ("" if summary.endswith("...") else ".")
            following = ", ".join(f"{_escape(names[i])} (`{i}`)" for i in (task or {}).get("next", [])) or "not declared"
            lines.append(f"| {phrase} | {label} | {start} | {following} |")
    return lines


def capability_card(m, provenance, status=None, payload=None, heading="##"):
    """Everything the index knows about one capability; used in aipe.md and as capabilities/<id>.md."""
    source = provenance.get(m["id"])
    stage, release = stage_of(source), (source or {}).get("release")
    label = f"Stage: **{stage}**" + (f", release `{release}`." if release else ", no tagged release pinned.") + f" Group: {SUBTITLES[group_of(source)].lower()}."
    lines = [f"{heading} {_escape(m['name'])}", "", _escape(m["description"]), "", label, "",
             f"Repository: {m['repository']}. Licence: `{_escape(m['license'])}`. Validation: `{m['validation']['status']}`.", "",
             f"Capabilities: {', '.join(m['capabilities'])}.", ""]
    quick = m.get("quickstart") or {}
    lines += ["How to start:", ""]
    if "install" in quick:
        lines.append(f"- Install: `{quick['install']}`")
    for requirement in quick.get("requires", []):
        lines.append(f"- Needs, not installed by the command above: {_escape(requirement)}")
    if "self_test" in quick:
        lines.append(f"- Self-test: `{quick['self_test']}` ({quickstart_status(status, m, source) or 'not verified'})")
    if "first_command" in quick:
        lines.append(f"- First command: `{quick['first_command']}`")
    if "mcp" in quick:
        lines.append(f"- MCP server: `{quick['mcp']['command']}`" + (f" ({quick['mcp']['transport']})" if "transport" in quick["mcp"] else ""))
    for plugin in quick.get("plugins", []):
        lines.append(f"- Plugin for {plugin['host']}: " + " then ".join(f"`{c}`" for c in plugin["commands"]))
    for entry in quick.get("entry_points", []):
        lines.append(f"- {entry['kind'].replace('_', ' ').capitalize()}: {entry['url']}")
    missing = [f"`quickstart.{field}`" for field in ("install", "self_test") if field not in quick]
    if missing:
        lines.append("- Not ready to start with one command. Missing in the manifest: " + ", ".join(missing) + ".")
    lines.append("")
    if m.get("tasks"):
        lines += ["Tasks:", ""]
        for task in m["tasks"]:
            following = (" Usual next step: " + ", ".join(f"`{i}`" for i in task["next"]) + ".") if task.get("next") else ""
            lines.append(f"- {_escape(task['task'])} (`{task['capability']}`).{following}")
        lines.append("")
    users = sorted(_dependents(payload).get(m["id"], [])) if payload else []
    if users:
        lines += ["Used by (derived from declared dependencies): " + ", ".join(f"`{i}`" for i in users) + ".", ""]
    for tool in sorted(m["tools"], key=lambda t: t["id"]):
        lines.append(f"- [{_escape(tool['name'])}]({tool['url']}): {tool['licence_class']}; {'optional' if tool['optional'] else 'required'}; interfaces: {', '.join(tool['interfaces']) or 'none declared'}.")
    for limitation in m["validation"]["limitations"]:
        lines.append(f"- Limitation: {_escape(limitation)}")
    for ref in m["documentation"]:
        if not ref.startswith('https://') and source and source.get('state') == 'pending_pr' and not source.get('ref', '').startswith('refs/pull/'):
            lines.append(f"- Documentation staged locally (publication pending): `{_escape(ref)}`")
            continue
        revision = source['commit'] if source else 'HEAD'
        url = ref if ref.startswith("https://") else f"{m['repository']}/blob/{revision}/{ref}"
        lines.append(f"- [Documentation: {_escape(ref)}]({url})")
    return lines


def governance(payload, provenance):
    def members(stage, group):
        return [m for m in payload["capabilities"] if stage_of(provenance.get(m["id"])) == stage and group_of(provenance.get(m["id"])) == group]

    lines = ["## Stages and groups", "",
             "Capabilities are **graduated** or **incubating**. The Registry assigns the stage; a repository cannot",
             f"declare itself graduated. Graduated means: reviewed, living under {GRADUATED_ORGANISATION} and pinned",
             "here at a tagged release. Incubating capabilities are work in progress and may change or move.",
             "",
             "Capabilities are also listed in two groups. The **design flow** is what a converter design passes",
             "through: contracts, data, design, simulation, CAD, PCB and the workflow that connects them.",
             "**Periphery** is everything around it: teaching, publishing, presentation and catalogues. The group",
             "says nothing about quality or stage.",
             "The same information is machine-readable in `graduation.json`."]
    titles = {"graduated": "Graduated capabilities", "incubating": "Incubating capabilities"}
    for stage in STAGES:
        lines += ["", f"### {titles[stage]}"]
        if not any(members(stage, group) for group in GROUPS):
            lines += ["", "None."]
            continue
        for group in GROUPS:
            if not members(stage, group):
                continue
            lines += ["", f"#### {SUBTITLES[group]}", "", "| Capability | Type | Maturity | Integration | Release | Canonical repository |", "| --- | --- | --- | --- | --- | --- |"]
            for m in members(stage, group):
                tag = f"`{provenance.get(m['id'], {}).get('release')}`" if provenance.get(m["id"], {}).get("release") else "untagged"
                lines.append(f"| {_escape(m['name'])} (`{m['id']}`) | {m['type']} | {m['maturity']} | {m['compatibility']['integration']} | {tag} | [Repository]({m['repository']}) |")
    return lines


def _text(lines):
    return "\n".join(lines).rstrip() + "\n"


def markdown(payload, provenance=None, status=None):
    """The full index: opening, find-by-task table, every capability card, then stages and groups."""
    provenance = provenance or {}
    lines = ["# AIPE Labs", "", *opening_lines(payload, provenance), "",
             "Generated from validated capability manifests. Shorter forms of this file: `llms.txt` (this opening and",
             "the task table) and `capabilities/<id>.md` (one capability each).", "",
             "## Design flow", "",
             "Arrows are the usual next step as the capabilities declare it; an arrow implied by two others is not drawn.",
             "The same diagram is in `flow.mmd`.", "",
             "```mermaid", *flow_diagram(payload, provenance).rstrip("\n").split("\n"), "```", "",
             "## Find by task", "", *task_table(payload, provenance, status)]
    for m in _ordered(payload, provenance):
        lines += ["", *capability_card(m, provenance, status, payload)]
    lines += ["", *governance(payload, provenance)]
    return _text(lines)


SHARED_TYPES = ("standard", "registry", "skill_collection")


def _label(value):
    """Text that is safe inside a quoted Mermaid label whatever a manifest holds: letters, digits and . , : / + - only."""
    return " ".join("".join(ch if ch.isalnum() or ch in ".,:/+-" else " " for ch in str(value)).split())


def _few_words(description, limit=64):
    """The opening clause of a description, for a diagram node. Manifests have no short tagline field."""
    text = " ".join(str(description).split())
    cut = min([text.find(mark) for mark in (": ", " (", ". ", " - ") if text.find(mark) > 0] or [len(text)])
    text = text[:cut].rstrip(".")
    if len(text) > limit:
        comma = text.rfind(", ", 0, limit)
        text = text[:comma] if comma >= 20 else text[:limit + 1].rsplit(" ", 1)[0] + " ..."
    return _label(text)


def flow_parts(payload, provenance=None):
    """Sort the design-flow capabilities into shared, orchestrators and steps, and reduce the next-step edges.

    All from manifest data. Shared: type standard, registry or skill_collection (used at every step, so drawn
    without edges). Orchestrator: a capability that declares a dependency on more than half of the remaining
    ones (it runs them, so it frames them; the schema has no type that says so). Steps: the rest. Edges are
    the steps' tasks[].next among steps, without duplicates; an edge is dropped when another path of two or
    more edges leads from the same step to the same step (transitive reduction), unless the edges form a
    cycle, in which case all are kept.
    """
    provenance = provenance or {}
    flow = [m for m in payload["capabilities"] if group_of(provenance.get(m["id"])) == GROUPS[0]]
    shared = [m for m in flow if m["type"] in SHARED_TYPES]
    rest = [m for m in flow if m["type"] not in SHARED_TYPES]
    ids = {m["id"] for m in rest}
    frames = [m for m in rest if 2 * len({d["id"] for d in m["dependencies"]} & (ids - {m["id"]})) > len(ids) - 1]
    steps = [m for m in rest if m not in frames]
    step_ids = {m["id"] for m in steps}
    edges = sorted({(m["id"], target) for m in steps for task in m.get("tasks", []) for target in task.get("next", [])
                    if target in step_ids and target != m["id"]})
    following = {ident: sorted(b for a, b in edges if a == ident) for ident in step_ids}

    def reaches(start, goal, skip, seen):
        for nxt in following[start]:
            if (start, nxt) == skip or nxt in seen:
                continue
            if nxt == goal or reaches(nxt, goal, skip, seen | {nxt}):
                return True
        return False

    cyclic = any(reaches(ident, ident, None, set()) for ident in step_ids)
    reduced = edges if cyclic else [edge for edge in edges if not reaches(edge[0], edge[1], edge, {edge[0]})]
    return {"shared": shared, "frames": frames, "steps": steps, "edges": reduced, "all_edges": edges}


def flow_diagram(payload, provenance=None):
    """generated/flow.mmd: the design flow as Mermaid flowchart source. Deterministic; follows the index."""
    provenance = provenance or {}
    parts = flow_parts(payload, provenance)

    def node(m, indent):
        note = "" if stage_of(provenance.get(m["id"])) == "graduated" else " - work in progress"
        return f'{indent}{_node_id(m["id"])}["{_label(m["name"])}{note}<br/>{_few_words(m["description"])}"]'

    lines = ["flowchart TB"]
    if parts["shared"]:
        lines += ['  subgraph shared["Shared by every step"]', "    direction LR", *(node(m, "    ") for m in parts["shared"]), "  end"]
    frame = "Run by " + " and ".join(_label(m["name"]) for m in parts["frames"]) if parts["frames"] else "Design flow"
    lines += [f'  subgraph flow["{frame}"]', "    direction TB", *(node(m, "    ") for m in parts["steps"]),
              *(f"    {_node_id(a)} --> {_node_id(b)}" for a, b in parts["edges"]), "  end"]
    return _text(lines)


def _node_id(ident):
    return "n_" + "".join(ch if ch.isascii() and ch.isalnum() else "_" for ch in ident)


def start_table(payload, provenance, status=None):
    """How to start, once per design-flow capability. A missing or unverified start is stated, never left out."""
    lines = ["| Capability | Install | Self-test | First command | Status |", "| --- | --- | --- | --- | --- |"]
    for m in _ordered(payload, provenance):
        source = provenance.get(m["id"])
        if group_of(source) != "design-flow":
            continue
        quick = m.get("quickstart") or {}
        release = (source or {}).get("release")
        label = f"[`{m['id']}`](capabilities/{m['id']}.md) " + (f"`{release}`" if release else "work in progress")
        missing = [field for field in ("install", "self_test") if field not in quick]
        state = ("missing: " + ", ".join(missing)) if missing else (quickstart_status(status, m, source) or "not verified")
        cells = [_code(quick[field]) if field in quick else "" for field in ("install", "self_test", "first_command")]
        lines.append(f"| {label} | {cells[0]} | {cells[1]} | {cells[2]} | {state} |")
    return lines


def short_task_table(payload, provenance):
    """Task, capability, usual next step. The capability links to its card; its start is one row in the start table."""
    lines = ["| Task | Capability | Usual next step |", "| --- | --- | --- |"]
    for m in _ordered(payload, provenance):
        if group_of(provenance.get(m["id"])) != "design-flow":
            continue
        link = f"[`{m['id']}`](capabilities/{m['id']}.md)"
        for task in m.get("tasks") or [None]:
            if task:
                phrase = _escape(task["task"])
            else:
                summary = m["description"].split(". ")[0].rstrip(".")
                summary = summary if len(summary) <= 100 else summary[:97].rsplit(" ", 1)[0] + " ..."
                phrase = "*No task declared.* " + _escape(summary)
            following = ", ".join(f"`{i}`" for i in (task or {}).get("next", []))
            lines.append(f"| {phrase} | {link} | {following} |")
    return lines


def entry_file(payload, provenance=None, status=None):
    """llms.txt: what AIPE Labs is, tasks, and each capability's start once. Says nothing about a data server's own API."""
    provenance = provenance or {}
    lines = ["# AIPE Labs", "", "> " + " ".join(opening_lines(payload, provenance)), "",
             "Find the task, follow the capability to its row under \"How to start\", or open its card for everything else.", "",
             "## Find by task", "", *short_task_table(payload, provenance), "",
             "## How to start", "",
             "\"verified\" with a date: install and self-test passed in a clean environment for that release. "
             "\"missing\": the capability has not declared that command.", "",
             *start_table(payload, provenance, status)]
    others = [m for m in _ordered(payload, provenance) if group_of(provenance.get(m["id"])) != "design-flow"]
    if others:
        lines += ["", "## Around the design flow", "",
                  "Teaching, publishing, presentation and catalogues: " + ", ".join(f"[{_escape(m['name'])}](capabilities/{m['id']}.md)" for m in others) + "."]
    servers = [(m, e) for m in _ordered(payload, provenance) for e in (m.get("quickstart") or {}).get("entry_points", []) if e["kind"] == "llms_txt"]
    if servers:
        lines += ["", "## Data servers with their own llms.txt", ""]
        lines += [f"- [{_escape(m['name'])}]({e['url']})" for m, e in servers]
    lines += ["", "## Optional", "", "- [Full index](aipe.md): every card in one file, then stages and groups.",
              "- [Machine-readable manifests](aipe.json) and [stages](graduation.json)."]
    return _text(lines)


def capability_files(payload, provenance=None, status=None):
    provenance = provenance or {}
    return {f"capabilities/{m['id']}.md": _text(capability_card(m, provenance, status, payload, heading="#")) for m in payload["capabilities"]}
