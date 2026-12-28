import copy
import datetime as dt
import itertools
import json
import re
from pathlib import Path
import subprocess
import sys

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_registry
import refresh
import registry


@pytest.fixture
def manifest():
    """The Registry's own manifest as a bare capability: no dependency, no declared start, no tasks."""
    value = registry.read_yaml(ROOT / "aipe.yaml")
    value["dependencies"] = []
    value.pop("quickstart", None)
    value.pop("tasks", None)
    return value


def entry(manifest, root=None, provenance=None):
    return {"manifest": manifest, "root": root, "provenance": provenance or {}}


def errors(manifests):
    return [d for d in registry.validate([entry(m) for m in manifests]) if d["severity"] == "error"]


@pytest.fixture
def sources(tmp_path, manifest):
    directory = tmp_path / "sources"
    directory.mkdir()
    source = {"id": manifest["id"], "repository": manifest["repository"], "ref": "a" * 40, "state": "pinned", "path": "aipe.yaml"}
    path = directory / "repositories.yaml"
    path.write_text(yaml.safe_dump({"schema_version": "0.1.0", "repositories": [source]}), encoding="utf-8")
    snapshot = directory / "snapshots" / "registry.yaml"
    snapshot.parent.mkdir()
    data = yaml.safe_dump(manifest).encode()
    snapshot.write_bytes(data)
    lock = {"schema_version": "0.1.0", "sources": [{**source, "snapshot": "snapshots/registry.yaml", "sha256": registry.sha256(data), "commit": "a" * 40, "committed_at": "2026-10-07T00:00:00Z", "manifest_dirty": False, "origin": "remote"}]}
    (directory / "snapshots.lock.json").write_text(registry.json_text(lock), encoding="utf-8")
    (directory / "diagram.yaml").write_text(yaml.safe_dump({"schema_version": "0.1.0", "labels": {manifest["id"]: {"label": "index"}}}), encoding="utf-8")
    return path


def test_schema_accepts_own_shape(manifest):
    registry.Draft202012Validator.check_schema(json.loads((ROOT / 'schema/capability-manifest.schema.json').read_text()))
    assert errors([manifest]) == []


@pytest.mark.parametrize("mutate", [
    lambda m: m.update(unknown="typo"),
    lambda m: m.pop("repository"),
    lambda m: m.update(id="Bad ID"),
    lambda m: m.update(type="monolith"),
    lambda m: m.update(schema_version="0.2.0"),
    lambda m: m["compatibility"].update(core="1.x"),
    lambda m: m["compatibility"].update(integration="certified"),
    lambda m: m["tools"][0].update(licence_class="commercial", optional=False),
    lambda m: m["tools"][0].update(licence_class="free_proprietary", optional=False),
    lambda m: m["tools"][0].update(url="not-a-uri"),
    lambda m: m.update(extensions={"unscoped": {}}),
    lambda m: m["inputs"][0].update(schema="relative/path"),
    lambda m: m["inputs"][0].update(schema="https://example.com/space in uri"),
    lambda m: m["dependencies"].append({"id": "aipe.core", "version": "1.x", "optional": False}),
])
def test_invalid_manifest_rejected(manifest, mutate):
    mutate(manifest)
    assert errors([manifest])


@pytest.mark.parametrize("data", ["id: aipe.one\nid: aipe.two", "value: .nan", "date: 2026-10-07", "x: !!python/object:bad {}", "x: &x [*x]", "? [complex, key]\n: value"])
def test_unsafe_or_non_json_yaml_rejected(data):
    with pytest.raises(registry.RegistryError):
        registry.parse_yaml(data)


def test_yaml_12_boolean_words_are_strings():
    assert registry.parse_yaml('id: on\nname: yes\nenabled: false') == {'id': 'on', 'name': 'yes', 'enabled': False}


def test_missing_uri_checker_fails_closed(manifest, monkeypatch):
    monkeypatch.delitem(registry.FormatChecker.checkers, 'uri')
    with pytest.raises(registry.RegistryError, match='format validation'):
        registry.validate([entry(manifest)])


def test_duplicate_id_and_unknown_optional_dependency(manifest):
    duplicate = copy.deepcopy(manifest)
    assert any(d["code"] == "duplicate_id" for d in errors([manifest, duplicate]))
    manifest["dependencies"] = [{"id": "aipe.missing", "version": "0.1.x", "optional": True}]
    assert any(d["code"] == "unknown_dependency" for d in errors([manifest]))


def test_dependency_cycle(manifest):
    other = copy.deepcopy(manifest)
    other.update(id="aipe.other", repository="https://github.com/FulongLi/AIPE-Other")
    manifest["dependencies"] = [{"id": other["id"], "version": "0.1.x", "optional": False}]
    other["dependencies"] = [{"id": manifest["id"], "version": "0.1.x", "optional": False}]
    assert any(d["code"] == "dependency_cycle" for d in errors([manifest, other]))


def test_connector_must_reference_declared_tool(manifest):
    manifest["connectors"] = [{"id": "unknown", "tool": "missing", "type": "api", "repository": "https://example.com/api", "license": "MIT", "status": "evaluated", "supported_versions": [], "platforms": ["linux"], "security_notes": ["Review before running."]}]
    assert any(d["code"] == "unsupported_connector_tool" for d in errors([manifest]))


def test_diagnostics_are_read_only_and_repeatable(manifest, tmp_path):
    manifest.update(status="deprecated", license="NOASSERTION")
    manifest["tools"][0].update(licence_class="commercial", optional=True, interfaces=[])
    original = copy.deepcopy(manifest)
    diagnostic = registry.validate([entry(manifest, tmp_path, {"committed_at": "2020-01-01T00:00:00Z"})], today=dt.date(2026, 10, 7))
    assert {"stale_repository", "legacy_replacement", "unresolved_license", "documentation_drift", "unsupported_tool", "missing_open_alternative"} <= {d["code"] for d in diagnostic}
    assert manifest == original


@pytest.mark.parametrize("reference", ["../private.txt", "%2e%2e/private.txt", "https://example.com/../safe"])
def test_reference_confinement(manifest, reference):
    manifest["documentation"] = [reference]
    found = errors([manifest])
    assert bool(found) == (not reference.startswith("https://"))


def test_network_is_opt_in_and_failures_are_reported(monkeypatch, manifest):
    calls = []
    def fail(request, timeout):
        calls.append(request.full_url)
        raise OSError("test dead link")
    monkeypatch.setattr(registry, "urlopen", fail)
    registry.validate([entry(manifest)])
    assert calls == []
    result = registry.validate([entry(manifest)], check_links=True)
    assert calls and any(d["code"] == "dead_link" for d in result)


def test_offline_build_deterministic_and_tamper_fails_without_partial_write(sources, tmp_path, monkeypatch):
    def no_network(*args, **kwargs):
        raise AssertionError("offline build attempted network")
    monkeypatch.setattr(registry, "urlopen", no_network)
    first, second = tmp_path / "one", tmp_path / "two"
    assert build_registry.main(["--sources", str(sources), "--output-dir", str(first)]) == 0
    assert build_registry.main(["--sources", str(sources), "--output-dir", str(second)]) == 0
    for name in ("aipe.json", "aipe.md"):
        assert (first / name).read_bytes() == (second / name).read_bytes()
    assert build_registry.main(["--sources", str(sources), "--output-dir", str(first), "--check"]) == 0
    original = (first / "aipe.json").read_bytes()
    (sources.parent / "snapshots/registry.yaml").write_text("id: tampered", encoding="utf-8")
    assert build_registry.main(["--sources", str(sources), "--output-dir", str(first)]) == 1
    assert (first / "aipe.json").read_bytes() == original


def test_missing_snapshot_fails_complete_discovery(sources):
    (sources.parent / "snapshots/registry.yaml").unlink()
    with pytest.raises(registry.RegistryError):
        registry.discover(sources)


def test_source_lock_drift_and_duplicate_source_rejected(sources):
    document = registry.read_yaml(sources)
    document["repositories"][0]["ref"] = "b" * 40
    sources.write_text(yaml.safe_dump(document), encoding="utf-8")
    with pytest.raises(registry.RegistryError, match="drift"):
        registry.discover(sources)
    document["repositories"].append(document["repositories"][0])
    sources.write_text(yaml.safe_dump(document), encoding="utf-8")
    with pytest.raises(registry.RegistryError, match="duplicate"):
        registry.source_records(sources)


def test_build_output_order_independent_of_discovery_order(manifest):
    other = copy.deepcopy(manifest)
    other.update(id="aipe.another", repository="https://github.com/FulongLi/AIPE-Another")
    left = registry.document([entry(manifest), entry(other)])
    right = registry.document([entry(other), entry(manifest)])
    assert registry.json_text(left) == registry.json_text(right)
    assert registry.markdown(left) == registry.markdown(right)
    assert set(left) == {"schema_version", "capabilities"}


def test_malformed_lock_fails_with_actionable_error(sources):
    (sources.parent / 'snapshots.lock.json').write_text('{"schema_version":"0.1.0","sources":[{}]}')
    with pytest.raises(registry.RegistryError, match='provenance fields'):
        registry.discover(sources)


def test_markdown_uses_observed_revision_and_marks_unpublished_sources(manifest):
    payload = registry.document([entry(manifest)])
    published = {manifest['id']: {'commit': 'a' * 40, 'state': 'pending_pr', 'ref': 'refs/pull/1/head'}}
    assert '/blob/' + 'a' * 40 + '/README.md' in registry.markdown(payload, published)
    published[manifest['id']]['ref'] = 'codex/staged'
    assert 'publication pending' in registry.markdown(payload, published)
    assert '/blob/' not in registry.markdown(payload, published)


def test_remote_refresh_resolves_branch_once_then_fetches_commit(sources, manifest, monkeypatch):
    doc = registry.read_yaml(sources)
    doc["repositories"][0].update(ref="feature", state="pending_pr")
    sources.write_text(yaml.safe_dump(doc), encoding="utf-8")
    urls = []
    commit = "c" * 40
    def fetch(url):
        urls.append(url)
        if "api.github.com" in url:
            return json.dumps({"sha": commit, "commit": {"committer": {"date": "2026-10-07T00:00:00Z"}}}).encode()
        return yaml.safe_dump(manifest).encode()
    monkeypatch.setattr(refresh, "fetch", fetch)
    assert refresh.refresh(sources, remote=True) == 1
    assert len(urls) == 2 and f"/{commit}/aipe.yaml" in urls[1]
    assert registry.discover(sources)[0]["provenance"]["commit"] == commit


def test_refresh_failure_preserves_snapshot_lock(sources, monkeypatch):
    lock_path = sources.parent / "snapshots.lock.json"
    before = lock_path.read_bytes()
    monkeypatch.setattr(refresh, "fetch", lambda url: (_ for _ in ()).throw(OSError("offline")))
    with pytest.raises(OSError):
        refresh.refresh(sources, remote=True)
    assert lock_path.read_bytes() == before


@pytest.mark.parametrize("script", ["discover.py", "validate.py", "build_registry.py", "refresh.py"])
def test_cli_help(script):
    result = subprocess.run([sys.executable, str(ROOT / "scripts" / script), "--help"], capture_output=True, text=True)
    assert result.returncode == 0 and "usage:" in result.stdout


LABS = "https://github.com/AIPE-Labs/AIPE-Registry"


def rewrite_source(sources, **changes):
    """Apply the same change to the source list and its lock, as a refresh would."""
    document = registry.read_yaml(sources)
    document["repositories"][0].update(changes)
    sources.write_text(yaml.safe_dump(document), encoding="utf-8")
    lock_path = sources.parent / "snapshots.lock.json"
    lock = json.loads(lock_path.read_text())
    lock["sources"][0].update(changes)
    lock_path.write_text(registry.json_text(lock), encoding="utf-8")


@pytest.mark.parametrize("changes, message", [
    ({"stage": "graduated"}, "tagged release"),
    ({"stage": "graduated", "release": "v0.1.0", "repository": "https://github.com/FulongLi/AIPE-Registry"}, "must live under"),
    ({"stage": "finished"}, "stage must be"),
    ({"release": "latest"}, "version tag"),
    ({"release": "v0.1.0", "state": "pending_pr", "ref": "refs/pull/1/head"}, "pinned commit"),
])
def test_graduation_rule_is_enforced_by_the_source_list(sources, changes, message):
    document = registry.read_yaml(sources)
    document["repositories"][0].update({"repository": LABS, **changes})
    sources.write_text(yaml.safe_dump(document), encoding="utf-8")
    with pytest.raises(registry.RegistryError, match=message):
        registry.source_records(sources)


def test_manifest_cannot_declare_itself_graduated(manifest):
    for field in ("stage", "release", "graduated"):
        claimed = {**manifest, field: "graduated"}
        assert any(e["code"] == "schema" for e in errors([claimed]))


def test_stage_change_without_refresh_is_lock_drift(sources):
    assert registry.discover(sources)[0]["provenance"].get("stage") is None
    document = registry.read_yaml(sources)
    document["repositories"][0].update(stage="graduated", release="v0.1.0")
    sources.write_text(yaml.safe_dump(document), encoding="utf-8")
    with pytest.raises(registry.RegistryError, match="drift"):
        registry.discover(sources)


def test_graduated_listed_first_and_index_envelope_unchanged(sources, manifest, tmp_path):
    assert manifest["repository"] == LABS
    rewrite_source(sources, stage="graduated", release="v0.1.0")
    out = tmp_path / "out"
    assert build_registry.main(["--sources", str(sources), "--output-dir", str(out)]) == 0
    assert set(json.loads((out / "aipe.json").read_text())) == {"schema_version", "capabilities"}
    stages = json.loads((out / "graduation.json").read_text())
    assert stages["capabilities"] == {manifest["id"]: {"stage": "graduated", "group": "design-flow", "release": "v0.1.0", "commit": "a" * 40, "repository": LABS}}
    text = (out / "aipe.md").read_text()
    assert "Stage: **graduated**, release `v0.1.0`." in text
    assert text.index("## Find by task") < text.index("## AIPE Registry") < text.index("## Stages and groups")
    assert text.index("### Graduated capabilities") < text.rindex(f"(`{manifest['id']}`)") < text.index("### Incubating capabilities")

    other = copy.deepcopy(manifest)
    other.update(id="aipe.aaa", name="Earlier Name", repository="https://github.com/FulongLi/AIPE-Other")
    payload = registry.document([entry(other), entry(manifest)])
    text = registry.markdown(payload, {manifest["id"]: {"stage": "graduated", "release": "v0.1.0", "commit": "a" * 40}})
    assert text.index("## AIPE Registry") < text.index("## Earlier Name")
    assert "Stage: **incubating**, no tagged release pinned." in text
    assert registry.graduation([entry(other)])["capabilities"]["aipe.aaa"]["stage"] == "incubating"


def test_remote_refresh_rejects_release_tag_on_another_commit(sources, manifest, monkeypatch):
    document = registry.read_yaml(sources)
    document["repositories"][0].update(stage="graduated", release="v0.1.0")
    sources.write_text(yaml.safe_dump(document), encoding="utf-8")
    before = (sources.parent / "snapshots.lock.json").read_bytes()
    tag_commit = ["b" * 40]

    def fetch(url):
        if url.endswith("/commits/v0.1.0"):
            return json.dumps({"sha": tag_commit[0]}).encode()
        if "api.github.com" in url:
            return json.dumps({"sha": "a" * 40, "commit": {"committer": {"date": "2026-10-07T00:00:00Z"}}}).encode()
        return yaml.safe_dump(manifest).encode()
    monkeypatch.setattr(refresh, "fetch", fetch)
    with pytest.raises(registry.RegistryError, match="release v0.1.0"):
        refresh.refresh(sources, remote=True)
    assert (sources.parent / "snapshots.lock.json").read_bytes() == before
    tag_commit[0] = "a" * 40
    assert refresh.refresh(sources, remote=True) == 1
    assert registry.discover(sources)[0]["provenance"]["release"] == "v0.1.0"


def test_checked_in_graduates_meet_the_rule():
    graduated = [r for r in registry.source_records() if r.get("stage") == "graduated"]
    assert graduated, "at least one graduated capability is expected"
    for record in graduated:
        assert record["repository"].startswith(registry.GRADUATED_ORGANISATION) and record["release"] and record["state"] == "pinned"


def core_and(manifest, core_release=None, **dependent):
    """A Core entry (optionally pinned at a release) and one dependent manifest."""
    core = copy.deepcopy(manifest)
    core.update(id="aipe.core", name="Core", repository="https://github.com/AIPE-Labs/AIPE-Core", dependencies=[])
    core["compatibility"].update(core=dependent.get("core_line", "0.1.x"))
    other = copy.deepcopy(manifest)
    line = dependent.get("line", "0.1.x")
    other["compatibility"].update(core=line, engineering_state=line)
    other["dependencies"] = [{"id": "aipe.core", "version": dependent.get("depends", line), "optional": False}]
    provenance = {"release": core_release} if core_release else {}
    return registry.validate([entry(core, provenance=provenance), entry(other)])


def codes(diagnostics, severity="error"):
    return {d["code"] for d in diagnostics if d["severity"] == severity}


def test_both_contract_lines_are_valid_manifest_values(manifest):
    for line in ("0.1.x", "0.2.x"):
        manifest["compatibility"].update(core=line, engineering_state=line)
        assert errors([manifest]) == []
    manifest["compatibility"].update(core="0.3.x")
    assert any(e["code"] == "schema" for e in errors([manifest]))


def test_core_release_decides_which_contract_lines_are_served(manifest):
    # Core 0.1 serves only 0.1.x; Core 0.2 ships the frozen 0.1.0 schemas and serves both.
    assert codes(core_and(manifest, "v0.1.0", line="0.1.x")) == set()
    assert codes(core_and(manifest, "v0.1.0", line="0.2.x")) == {"unserved_contract_line", "dependency_conflict"}
    assert codes(core_and(manifest, "v0.2.0", line="0.1.x")) == set()
    assert codes(core_and(manifest, "v0.2.3", line="0.2.x")) == set()
    # A Core release line the Registry does not know serves nothing: fail closed until the table is extended.
    assert codes(core_and(manifest, "v0.3.0", line="0.2.x")) == {"unserved_contract_line", "dependency_conflict"}
    # Without a pinned release the line Core declares for itself stands in for its release line.
    assert codes(core_and(manifest, None, line="0.1.x")) == set()
    assert codes(core_and(manifest, None, line="0.2.x")) == {"unserved_contract_line", "dependency_conflict"}
    assert codes(core_and(manifest, None, line="0.1.x", core_line="0.2.x")) == set()
    assert codes(core_and(manifest, None, line="0.2.x", core_line="0.2.x")) == set()


def test_core_dependency_must_match_the_declared_compatibility_line(manifest):
    assert codes(core_and(manifest, "v0.2.0", line="0.1.x", depends="0.2.x")) == {"dependency_conflict"}


def test_different_lines_between_capabilities_warn_but_do_not_block(manifest):
    old = copy.deepcopy(manifest)
    new = copy.deepcopy(manifest)
    new.update(id="aipe.other", repository="https://github.com/FulongLi/AIPE-Other")
    new["compatibility"].update(core="0.2.x", engineering_state="0.2.x")
    old["dependencies"] = [{"id": "aipe.other", "version": "0.1.x", "optional": False}]
    diagnostics = registry.validate([entry(old), entry(new)])
    assert codes(diagnostics) == set()
    assert "contract_line_mismatch" in codes(diagnostics, "warning")


def test_checked_in_core_serves_every_line_in_use():
    entries = registry.discover()
    core = next(e for e in entries if e["manifest"]["id"] == registry.CORE_ID)
    served = registry.core_lines(core)
    assert served, "the pinned Core release must be in CORE_SERVES"
    assert {e["manifest"]["compatibility"]["core"] for e in entries if e is not core} <= set(served)


def test_group_is_set_in_the_source_list_and_never_changes_the_stage(sources, manifest, tmp_path):
    assert registry.group_of(registry.discover(sources)[0]["provenance"]) == "design-flow"
    document = registry.read_yaml(sources)
    document["repositories"][0].update(group="periphery")
    sources.write_text(yaml.safe_dump(document), encoding="utf-8")
    with pytest.raises(registry.RegistryError, match="drift"):
        registry.discover(sources)  # the lock must be refreshed, as for stage and release
    document["repositories"][0].update(group="marketing")
    sources.write_text(yaml.safe_dump(document), encoding="utf-8")
    with pytest.raises(registry.RegistryError, match="group must be"):
        registry.source_records(sources)
    assert any(e["code"] == "schema" for e in errors([{**manifest, "group": "periphery"}]))
    payload = registry.document([entry(manifest)])
    text = registry.markdown(payload, {manifest["id"]: {"group": "periphery", "commit": "a" * 40}})
    assert "#### Periphery" in text and "#### Design flow" not in text
    assert "Stage: **incubating**, no tagged release pinned. Group: periphery." in text
    stages = registry.graduation([entry(manifest, provenance={"group": "periphery"})])["capabilities"][manifest["id"]]
    assert stages["stage"] == "incubating" and stages["group"] == "periphery"


def test_checked_in_groups():
    groups = {r["id"]: r.get("group", "design-flow") for r in registry.source_records()}
    assert {i for i, g in groups.items() if g == "periphery"} == {
        "aipe.academy", "aipe.doc", "aipe.ieee-paper-agent", "aipe.open-source-catalogue", "aipe.presentation", "aipe.sketch"}


def test_release_notes_pick_the_newest_released_section():
    import release_notes
    version, notes = release_notes.newest("# Changelog\n\n## Unreleased\n\n- pending\n\n## 1.2.3 — 2026-01-01\n\n- a\n- b\n\n## 1.2.2\n\n- old\n")
    assert version == "1.2.3" and notes == "- a\n- b\n"
    assert release_notes.newest("# Changelog\n\n## Unreleased\n\n- pending\n") == (None, None)
    checked_in, _ = release_notes.newest((ROOT / "CHANGELOG.md").read_text(encoding="utf-8"))
    schema_id = json.loads((ROOT / "schema/capability-manifest.schema.json").read_text())["$id"]
    released = set(re.findall(r"^## (\d+\.\d+\.\d+)", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"), re.M))
    named = re.search(r"/AIPE-Registry/v(\d+\.\d+\.\d+)/", schema_id).group(1)
    assert named in released and checked_in in released, "the schema $id names the release in which the schema last changed"


QUICK = {"install": 'python -m pip install "aipe-registry==0.3.0"', "self_test": "aipe-registry --self-test",
         "first_command": "aipe-registry validate", "requires": ["python>=3.10"],
         "mcp": {"command": "aipe-registry-mcp", "transport": "stdio"},
         "plugins": [{"host": "claude-code", "commands": ["claude plugin install aipe-registry"]}],
         "entry_points": [{"kind": "explorer", "url": "https://example.org/explorer/"}, {"kind": "llms_txt", "url": "https://example.org/llms.txt"}]}


def test_quickstart_and_tasks_are_optional_and_validated(manifest):
    assert errors([manifest]) == []  # a manifest without the new fields stays valid
    manifest["quickstart"] = copy.deepcopy(QUICK)
    manifest["tasks"] = [{"task": "Validate a capability manifest", "capability": manifest["capabilities"][0]}]
    assert errors([manifest]) == []
    for mutate in (lambda m: m["quickstart"].update(install="two\nlines"),
                   lambda m: m["quickstart"].pop("install"),                      # self_test needs install
                   lambda m: m["quickstart"]["entry_points"][0].update(url="http://example.org/"),
                   lambda m: m["quickstart"]["entry_points"][0].update(kind="blog"),
                   lambda m: m["quickstart"].update(unknown="x"),
                   lambda m: m.update(quickstart={}),
                   lambda m: m["tasks"][0].update(task="a | b in a table"),
                   lambda m: m["tasks"][0].pop("capability")):
        broken = copy.deepcopy(manifest)
        mutate(broken)
        assert any(e["code"] == "schema" for e in errors([broken])), mutate


def test_task_must_name_own_capability_and_known_next_step(manifest):
    other = copy.deepcopy(manifest)
    other.update(id="aipe.other", repository="https://github.com/FulongLi/AIPE-Other")
    manifest["tasks"] = [{"task": "Validate a capability manifest", "capability": manifest["capabilities"][0], "next": ["aipe.other"]}]
    assert errors([manifest, other]) == []
    manifest["tasks"][0]["capability"] = "not-declared-here"
    assert {e["code"] for e in errors([manifest, other])} == {"unknown_task_capability"}
    manifest["tasks"][0].update(capability=manifest["capabilities"][0], next=["aipe.missing"])
    assert {e["code"] for e in errors([manifest, other])} == {"unknown_next_step"}
    manifest["tasks"][0]["next"] = ["aipe.magnetic-design"]  # misspelt: still an error for a manifest validated alone
    assert {e["code"] for e in errors([manifest])} == {"unknown_next_step"}
    manifest["tasks"][0]["next"] = [manifest["id"]]  # a capability is not its own next step
    assert {e["code"] for e in errors([manifest, other])} == {"unknown_next_step"}


def test_task_table_never_hides_a_capability_and_says_what_is_missing(manifest):
    payload = registry.document([entry(manifest)])
    table = "\n".join(registry.task_table(payload, {}))
    assert f"(`{manifest['id']}`)" in table and "No task declared" in table
    assert "Missing: `quickstart.install`, `quickstart.self_test`." in table
    manifest["quickstart"] = {"install": QUICK["install"]}
    table = "\n".join(registry.task_table(registry.document([entry(manifest)]), {}))
    assert "Missing: `quickstart.self_test`." in table and "pip install" not in table
    # periphery is listed in cards and governance, not in the task table
    assert registry.task_table(payload, {manifest["id"]: {"group": "periphery"}})[2:] == []


def test_verified_only_for_the_pinned_release_with_both_steps_passed(manifest):
    manifest["quickstart"] = copy.deepcopy(QUICK)
    manifest["tasks"] = [{"task": "Validate a capability manifest", "capability": manifest["capabilities"][0]}]
    payload = registry.document([entry(manifest)])
    source = {manifest["id"]: {"stage": "graduated", "release": "v0.3.0", "commit": "a" * 40}}
    record = {"release": "v0.3.0", "install": "passed", "self_test": "passed", "checked_at": "2026-12-05T05:17:00Z", "seconds": 4.0}

    def cell(**changes):
        status = {"capabilities": {manifest["id"]: {**record, **changes}}}
        return "\n".join(registry.task_table(payload, source, status))

    assert "(verified 2026-12-05)" in cell() and "Validate a capability manifest" in cell()
    assert "(not verified)" in "\n".join(registry.task_table(payload, source, None))
    assert "(not verified)" in cell(release="v0.2.9")          # checked for another release
    assert "(not verified)" in cell(self_test="failed")
    assert "(not verified)" in cell(install="failed", self_test="not_run")


def test_build_writes_entry_file_and_one_card_per_capability(sources, manifest, tmp_path):
    out = tmp_path / "out"
    assert build_registry.main(["--sources", str(sources), "--output-dir", str(out)]) == 0
    assert sorted(p.name for p in out.iterdir()) == ["aipe.json", "aipe.md", "capabilities", "flow.svg", "graduation.json", "llms.txt"]
    card = (out / "capabilities" / f"{manifest['id']}.md").read_text()
    entry_text = (out / "llms.txt").read_text()
    assert card.startswith("# AIPE Registry\n") and "How to start:" in card
    assert entry_text.startswith("# AIPE Labs\n\n> AIPE Labs publishes open engineering data, tools and agent workflows for power electronics.")
    assert f"](capabilities/{manifest['id']}.md)" in entry_text and "Spirit Connect" not in entry_text
    assert len(entry_text.encode()) < len((out / "aipe.md").read_text().encode())
    assert build_registry.main(["--sources", str(sources), "--output-dir", str(out), "--check"]) == 0
    picture = out / "flow.svg"
    kept = picture.read_text(encoding="utf-8")
    picture.write_text(kept.replace("index", "INDEX"), encoding="utf-8")
    assert build_registry.main(["--sources", str(sources), "--output-dir", str(out), "--check"]) == 1  # the picture is covered by --check
    picture.write_text(kept, encoding="utf-8")
    labels = sources.parent / "diagram.yaml"
    labels.rename(labels.with_suffix(".away"))
    assert build_registry.main(["--sources", str(sources), "--output-dir", str(out), "--check"]) == 1  # no labels file, no build
    labels.with_suffix(".away").rename(labels)
    (out / "capabilities" / "aipe.gone.md").write_text("stale")
    assert build_registry.main(["--sources", str(sources), "--output-dir", str(out), "--check"]) == 1  # stale card is drift
    assert build_registry.main(["--sources", str(sources), "--output-dir", str(out)]) == 0
    assert not (out / "capabilities" / "aipe.gone.md").exists()


def test_quickstart_status_file_is_an_input_of_the_build(sources, manifest, tmp_path):
    out = tmp_path / "out"
    out.mkdir()
    (out / "quickstart-status.json").write_text(json.dumps({"schema_version": "0.1.0", "capabilities": {}}))
    assert build_registry.main(["--sources", str(sources), "--output-dir", str(out)]) == 0
    assert json.loads((out / "quickstart-status.json").read_text())["capabilities"] == {}  # read, never rewritten


def test_check_quickstart_records_pass_fail_and_skips_self_test_after_a_failed_install(manifest, tmp_path):
    import check_quickstart
    manifest["quickstart"] = {"install": "python -c \"print('installed')\"", "self_test": "python -c \"import sys; sys.exit(0)\""}
    passed = check_quickstart.check(manifest, "v0.3.0", tmp_path / "a", 120, "2026-12-05T00:00:00Z") if (tmp_path / "a").mkdir() is None else None
    assert (passed["install"], passed["self_test"], passed["release"]) == ("passed", "passed", "v0.3.0") and "detail" not in passed
    manifest["quickstart"]["self_test"] = "python -c \"import sys; print('no data'); sys.exit(3)\""
    (tmp_path / "b").mkdir()
    failed = check_quickstart.check(manifest, "v0.3.0", tmp_path / "b", 120, "2026-12-05T00:00:00Z")
    assert (failed["install"], failed["self_test"]) == ("passed", "failed") and "no data" in failed["detail"]
    manifest["quickstart"]["install"] = "python -c \"import sys; sys.exit(1)\""
    (tmp_path / "c").mkdir()
    broken = check_quickstart.check(manifest, "v0.3.0", tmp_path / "c", 120, "2026-12-05T00:00:00Z")
    assert (broken["install"], broken["self_test"]) == ("failed", "not_run")


def test_next_step_may_point_downstream_when_a_repository_validates_alone():
    """The AIPE-Magnetics-Database case: its tasks name aipe.magnetics-design, which is never in its own CI set."""
    database = registry.read_yaml(ROOT / "sources/snapshots/aipe.magnetics-database.yaml")
    core = registry.read_yaml(ROOT / "sources/snapshots/aipe.core.yaml")
    database["tasks"] = [{"task": f"Look up magnetic data, case {n}", "capability": "magnetics-material-lookup", "next": ["aipe.magnetics-design"]} for n in range(4)]
    assert errors([database]) == []                       # alone
    assert errors([database, core]) == []                 # with its usual companion
    design = registry.read_yaml(ROOT / "sources/snapshots/aipe.magnetics-design.yaml")
    assert errors([database, core, design]) == []         # and with the downstream manifest present
    database["tasks"][0]["next"] = ["aipe.magnetics-desing"]
    assert [e["code"] for e in errors([database, core])] == ["unknown_next_step"]
    database["tasks"][0]["next"] = [database["id"]]
    assert [e["code"] for e in errors([database, core])] == ["unknown_next_step"]


def test_next_step_check_of_the_full_index_is_still_strict(monkeypatch):
    entries = registry.discover()
    assert registry.indexed_ids() == {e["manifest"]["id"] for e in entries}
    first = copy.deepcopy(entries[0])
    first["manifest"]["tasks"] = [{"task": "A task with a next step outside the index", "capability": first["manifest"]["capabilities"][0], "next": ["aipe.not-indexed"]}]
    codes_found = {d["code"] for d in registry.validate([first, *entries[1:]]) if d["severity"] == "error"}
    assert codes_found == {"unknown_next_step"}
    monkeypatch.setattr(registry, "source_records", lambda *a, **k: (_ for _ in ()).throw(registry.RegistryError("unreadable")))
    assert registry.indexed_ids() == set()                # an unreadable source list narrows the check, never widens it


def test_entry_file_states_each_start_once_and_keeps_missing_starts_visible(manifest):
    declared = copy.deepcopy(manifest)
    declared.update(id="aipe.declared", name="Declared", repository="https://github.com/AIPE-Labs/AIPE-Declared")
    declared["quickstart"] = copy.deepcopy(QUICK)
    declared["tasks"] = [{"task": f"Do the declared thing number {n}", "capability": declared["capabilities"][0], "next": [manifest["id"]]} for n in range(3)]
    payload = registry.document([entry(manifest), entry(declared)])
    source = {"aipe.declared": {"stage": "graduated", "release": "v1.0.0", "commit": "a" * 40}}
    status = {"capabilities": {"aipe.declared": {"release": "v1.0.0", "install": "passed", "self_test": "passed", "checked_at": "2026-12-09T00:00:00Z"}}}
    text = registry.entry_file(payload, source, status)
    assert text.index("## Find by task") < text.index("## How to start")
    assert text.count(QUICK["install"].replace("|", "\\|")) == 1, "three tasks, one statement of the install command"
    assert text.count("Do the declared thing number") == 3
    assert text.count("](capabilities/aipe.declared.md)") == 4, "every task row and the start row link to the card"
    assert "| verified 2026-12-09 |" in text
    assert f"[`{manifest['id']}`](capabilities/{manifest['id']}.md) work in progress |  |  |  | missing: install, self_test |" in text
    assert "*No task declared.*" in text
    assert "| not verified |" in registry.entry_file(payload, source, None)
    # the full index keeps one self-contained row per task
    assert registry.markdown(payload, source, status).count(QUICK["install"]) >= 3


def test_dependency_on_an_indexed_capability_may_be_validated_without_its_manifest():
    """The AIPE-Thermal-Design case: validated alone, its dependency on aipe.core is known to the Registry."""
    thermal = registry.read_yaml(ROOT / "sources/snapshots/aipe.thermal-design.yaml")
    core = registry.read_yaml(ROOT / "sources/snapshots/aipe.core.yaml")
    assert [d["id"] for d in thermal["dependencies"]] == ["aipe.core"]
    alone = registry.validate([entry(thermal)])
    assert codes(alone) == set() and "dependency_not_given" in codes(alone, "warning")
    together = registry.validate([entry(thermal), entry(core)])
    assert codes(together) == set() and "dependency_not_given" not in codes(together, "warning")
    thermal["dependencies"][0]["id"] = "aipe.cor"           # misspelt: still an error
    assert codes(registry.validate([entry(thermal)])) == {"unknown_dependency"}
    # given together, the contract line is still compared: a line Core does not serve is an error
    thermal["dependencies"][0].update(id="aipe.core", version="0.1.x")
    thermal["compatibility"]["core"] = "0.2.x"
    assert "dependency_conflict" in codes(registry.validate([entry(thermal), entry(core)]))


def test_own_manifest_declares_a_start_at_the_newest_changelog_version_and_valid_tasks():
    own = registry.read_yaml(ROOT / "aipe.yaml")
    version = re.search(r"^## (\d+\.\d+\.\d+)", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"), re.M).group(1)
    quick = own["quickstart"]
    assert f"--branch v{version} " in quick["install"], "the clone line names the release it is written in"
    assert all(f"/v{version}/" in point["url"] for point in quick["entry_points"])
    assert "git" in quick["requires"]
    assert {task["capability"] for task in own["tasks"]} <= set(own["capabilities"])
    core = registry.read_yaml(ROOT / "sources/snapshots/aipe.core.yaml")
    assert codes(registry.validate([entry(own), entry(core)])) == set()


def test_check_quickstart_strict_fails_and_names_the_failing_command(sources, manifest, tmp_path, capsys):
    import check_quickstart
    results = {"aipe.ok": {"release": "v1.0.0", "install": "passed", "self_test": "passed", "seconds": 1.0},
               "aipe.bare": {"release": "v1.0.0", "install": "passed", "self_test": "not_declared", "seconds": 1.0},
               "aipe.rot": {"release": "v2.0.0", "install": "passed", "self_test": "failed", "seconds": 2.0, "detail": "no data"},
               "aipe.gone": {"release": "v3.0.0", "install": "timeout", "self_test": "not_run", "seconds": 600.0, "detail": "no result within 600 s"}}
    assert check_quickstart.failed(results) == ["aipe.gone", "aipe.rot"]
    commands = {"aipe.rot": {"install": "pip install rot", "self_test": "rot self-test"}, "aipe.gone": {"install": "pip install gone", "self_test": "gone self-test"}}
    text = check_quickstart.summary(results, check_quickstart.failed(results), commands)
    assert "2 of 4 capabilities passed" in text
    assert "### Failed: `aipe.rot` v2.0.0" in text and "rot self-test" in text and "no data" in text
    assert "### Failed: `aipe.gone` v3.0.0" in text and "pip install gone" in text and "gone self-test" not in text
    # end to end on the one-capability fixture: not graduated, so nothing runs and strict is green
    out, note = tmp_path / "status.json", tmp_path / "summary.md"
    assert check_quickstart.main(["--sources", str(sources), "--output", str(out), "--strict", "--summary", str(note)]) == 0
    assert json.loads(out.read_text(encoding="utf-8"))["capabilities"] == {} and "0 of 0" in note.read_text(encoding="utf-8")


def test_weekly_job_changes_nothing_in_the_repository():
    workflow = yaml.safe_load((ROOT / ".github/workflows/quickstart.yml").read_text(encoding="utf-8"))
    assert workflow["permissions"] == {"contents": "read"}
    text = (ROOT / ".github/workflows/quickstart.yml").read_text(encoding="utf-8")
    for forbidden in ("git push", "git commit", "gh pr", "pull-requests", "contents: write"):
        assert forbidden not in text
    assert "--strict" in text and "$GITHUB_STEP_SUMMARY" in text and "generated/quickstart-status.json" not in text


# --- the design-flow picture (scripts/flow_diagram.py) -------------------------------------------------------

import xml.dom.minidom

import flow_diagram


def flow_case(manifest, steps=("a", "b", "c"), links=(("a", "b"), ("b", "c"), ("a", "c")), data=(("db", "b"),), extra=None):
    """A small flow: a standard, a runner that depends on everything, a database, and tool steps with next-links.

    `data` pairs a database with the step that depends on it. Returns (payload, provenance, overlay, make).
    """
    def make(ident, kind="tool", next_ids=(), deps=(), name=None):
        m = copy.deepcopy(manifest)
        m.update(id=f"aipe.{ident}", name=name or f"AIPE {ident.title()}", type=kind,
                 dependencies=[{"id": f"aipe.{d}", "version": "0.2.x", "optional": False} for d in deps])
        if next_ids:
            m["tasks"] = [{"task": f"Do the {ident} thing", "capability": m["capabilities"][0], "next": [f"aipe.{n}" for n in next_ids]}]
        return m
    made = {"std": make("std", "standard", next_ids=steps[:1])}
    for db, user in data:
        made[db] = make(db, "database")
    for step in steps:
        made[step] = make(step, next_ids=[b for a, b in links if a == step], deps=[db for db, user in data if user == step])
    made["run"] = make("run", deps=[*steps, *(db for db, _ in data)])
    made.update(extra or {})
    overlay = {m["id"]: {"label": "short label"} for m in made.values()}
    payload = registry.document([entry(m) for m in made.values()])
    return payload, {m["id"]: {"stage": "graduated"} for m in made.values()}, overlay, make


def svg_texts(svg):
    return [node.firstChild.data for node in xml.dom.minidom.parseString(svg).getElementsByTagName("text") if node.firstChild and node.firstChild.nodeType == 3]


def test_flow_roles_order_and_what_a_step_draws_on_come_from_the_manifests(manifest):
    payload, provenance, overlay, make = flow_case(manifest)
    parts = flow_diagram.flow_parts(payload, provenance, overlay)
    assert [m["id"] for m in parts["shared"]] == ["aipe.std"]                  # by type
    assert [m["id"] for m in parts["frames"]] == ["aipe.run"]                  # depends on more than half of the others
    assert [m["id"] for m in parts["data"]] == ["aipe.db"]                     # by type database: not a step
    assert [m["id"] for m in parts["steps"]] == ["aipe.a", "aipe.b", "aipe.c"] # topological order of the links
    assert parts["all_links"] == [("aipe.a", "aipe.b"), ("aipe.a", "aipe.c"), ("aipe.b", "aipe.c")]
    assert parts["links"] == [("aipe.a", "aipe.b"), ("aipe.b", "aipe.c")]      # a -> c is implied by the other two
    assert parts["draws_on"] == {"aipe.a": [], "aipe.b": ["aipe.db"], "aipe.c": []}   # by declared dependency
    # the other way a step is tied to data: the data capability names the step as its next step
    payload, provenance, overlay, make = flow_case(manifest, data=(), extra=None)
    db = make("db", "database", next_ids=("c",))
    payload, provenance, overlay, _ = flow_case(manifest, data=(), extra={"db": db})
    assert flow_diagram.flow_parts(payload, provenance, overlay)["draws_on"]["aipe.c"] == ["aipe.db"]
    # ties in the order go by id; a manifest of another type becomes data only when the overlay says so
    payload, provenance, overlay, make = flow_case(manifest, steps=("b", "a"), links=(), data=())
    assert [m["id"] for m in flow_diagram.flow_parts(payload, provenance, overlay)["steps"]] == ["aipe.a", "aipe.b"]
    overlay["aipe.a"]["role"] = "data"
    assert [m["id"] for m in flow_diagram.flow_parts(payload, provenance, overlay)["data"]] == ["aipe.a"]
    # periphery is not in the picture; a cycle has no order
    assert "aipe.b" not in [m["id"] for m in flow_diagram.flow_parts(payload, {"aipe.b": {"group": "periphery"}}, overlay)["steps"]]
    payload, provenance, overlay, _ = flow_case(manifest, links=(("a", "b"), ("b", "c"), ("c", "a")))
    with pytest.raises(registry.RegistryError, match="cycle"):
        flow_diagram.flow_parts(payload, provenance, overlay)


def test_flow_labels_file_is_checked_in_both_directions(manifest):
    payload, provenance, overlay, _ = flow_case(manifest)
    assert flow_diagram.flow_svg(payload, provenance, overlay)
    for change, message in [
        (lambda o: o.pop("aipe.b"), "aipe.b has no entry"),                                   # a step without a label
        (lambda o: o.pop("aipe.db"), "aipe.db has no entry"),                                 # a data repository without one
        (lambda o: o.update({"aipe.gone": {"label": "x"}}), "aipe.gone is not a capability of the design flow"),
        (lambda o: o["aipe.a"].update(label="x" * 23), "aipe.a: label must be 1 to 22"),
        (lambda o: o["aipe.a"].update(colour="red"), "allowed keys"),
        (lambda o: o["aipe.a"].update(role="frame"), "only role the overlay may set is data"),
        (lambda o: o["aipe.std"].update(engine={"name": "x", "label": "y"}), "only a step drives an engine"),
        (lambda o: o["aipe.a"].update(engine={"name": "x"}), "engine needs name and label"),
    ]:
        broken = copy.deepcopy(overlay)
        change(broken)
        with pytest.raises(registry.RegistryError, match=message):
            flow_diagram.flow_svg(payload, provenance, broken)


def test_flow_picture_layout_limits(manifest):
    payload, provenance, overlay, _ = flow_case(manifest)
    overlay["aipe.b"]["engine"] = {"name": "engine one", "label": "does things"}
    svg = flow_diagram.flow_svg(payload, provenance, overlay)
    texts = svg_texts(svg)
    assert [t for t in texts if t in ("1", "2", "3")] == ["1", "2", "3"] and "4" not in texts
    assert svg.count('class="tool"') == 3 + 1 and svg.count('class="data"') == 1 + 1 and svg.count('class="engine"') == 1 + 1   # boxes + legend
    assert svg.count('class="head"') == 2                                         # arrows a -> b and b -> c
    # a step that draws on nothing has no lower box and no connector; one that draws on two has them stacked
    assert svg.count('<line class="wire"') == 2 + 1                               # two arrows, one connector (under b)
    plain, plain_provenance, plain_overlay, _ = flow_case(manifest, data=())
    bare = flow_diagram.flow_svg(plain, plain_provenance, plain_overlay)
    assert 'class="data"' not in bare and "AIPE open data" not in bare            # the legend lists only what is drawn
    assert int(re.search(r'height="(\d+)"', bare).group(1)) < int(re.search(r'height="(\d+)"', svg).group(1))
    three, three_provenance, three_overlay, _ = flow_case(manifest, data=(("db", "b"), ("dc", "b")))
    three_overlay["aipe.b"]["engine"] = {"name": "engine", "label": "x"}
    with pytest.raises(registry.RegistryError, match="draws on 3 things"):
        flow_diagram.flow_svg(three, three_provenance, three_overlay)
    # no arrow between neighbours without a declared link
    loose, loose_provenance, loose_overlay, _ = flow_case(manifest, links=(("a", "b"),), data=())
    assert flow_diagram.flow_svg(loose, loose_provenance, loose_overlay).count('class="head"') == 1
    # seven steps fit (long names wrap onto two lines, the boxes grow); eight do not
    names = ("a", "b", "c", "d", "e", "f", "g")
    chain = tuple(zip(names, names[1:]))
    long_name = {"d": None}
    seven, seven_provenance, seven_overlay, make = flow_case(manifest, steps=names, links=chain, data=())
    long_name["d"] = make("d", next_ids=("e",), name="AIPE Semiconductor Selection")
    seven, seven_provenance, seven_overlay, _ = flow_case(manifest, steps=names, links=chain, data=(), extra=long_name)
    wide = flow_diagram.flow_svg(seven, seven_provenance, seven_overlay)
    assert "Semiconductor" in svg_texts(wide) and "Selection" in svg_texts(wide) and 'height="88"' in wide
    eight, eight_provenance, eight_overlay, _ = flow_case(manifest, steps=(*names, "h"), links=(*chain, ("g", "h")), data=())
    with pytest.raises(registry.RegistryError, match="at most 7"):
        flow_diagram.flow_svg(eight, eight_provenance, eight_overlay)
    seven_overlay["aipe.a"]["label"] = "a label of twenty-two."                    # allowed by the file, too wide for seven boxes
    with pytest.raises(registry.RegistryError, match="too long for its box with 7 steps"):
        flow_diagram.flow_svg(seven, seven_provenance, seven_overlay)


def test_flow_picture_is_plain_escaped_and_free_of_dates_and_paths(manifest):
    payload, provenance, overlay, make = flow_case(manifest)
    hostile = make("a", next_ids=("b", "c"), name='AIPE <b>&"x"</b>')
    payload, provenance, overlay, _ = flow_case(manifest, extra={"a": hostile})
    overlay["aipe.a"]["label"] = '</text><script>&'
    svg = flow_diagram.flow_svg(payload, provenance, overlay)
    xml.dom.minidom.parseString(svg)                                              # well-formed whatever the texts hold
    assert "<script" not in svg and "<b>" not in svg and "&lt;/text&gt;&lt;script&gt;&amp;" in svg
    assert '<b>&"x"</b>' in svg_texts(svg)                                        # the title is shown as text, not as markup
    assert svg == flow_diagram.flow_svg(payload, provenance, overlay)             # deterministic
    for forbidden in ("foreignObject", "href", "<image", "javascript", str(ROOT), "/tmp/", "202"):
        assert forbidden not in svg


def test_generated_flow_picture_matches_the_index():
    entries = registry.discover()
    payload, provenance = registry.document(entries), {e["manifest"]["id"]: e["provenance"] for e in entries}
    overlay = flow_diagram.load_overlay()
    svg = (ROOT / "generated/flow.svg").read_text(encoding="utf-8")
    assert svg == flow_diagram.flow_svg(payload, provenance, overlay)
    parts = flow_diagram.flow_parts(payload, provenance, overlay)
    assert {m["id"] for m in parts["shared"]} == {"aipe.core", "aipe.registry", "aipe.simulation-skills"}
    assert [m["id"] for m in parts["frames"]] == ["aipe.workflows"]
    assert {m["id"] for m in parts["data"]} == {"aipe.magnetics-database", "aipe.semiconductor-database"}
    assert [m["id"] for m in parts["steps"]] == ["aipe.electrical-design", "aipe.magnetics-design", "aipe.thermal-design",
                                                 "aipe.field-simulation", "aipe.cad-agent", "aipe.pcb-agent"]
    assert parts["draws_on"]["aipe.magnetics-design"] == ["aipe.magnetics-database"]          # a declared dependency
    assert parts["draws_on"]["aipe.thermal-design"] == ["aipe.semiconductor-database"]       # the database's next step
    assert "![AIPE design flow" in (ROOT / "generated/aipe.md").read_text(encoding="utf-8")
    assert len(svg.encode()) < 10_000


# --- data rights (docs/proposals/0002-data-rights.md) --------------------------------------------------------

RIGHTS = [
    {"scope": "Model tables from one maker (40 records)", "status": "owner_determination", "licence": "NOASSERTION",
     "basis": "https://github.com/AIPE-Labs/AIPE-Example/blob/v1.2.0/LICENSING.md"},
    {"scope": "Values transcribed from datasheets (12 records)", "status": "source_terms_restrict_reuse", "licence": "NOASSERTION",
     "basis": "https://github.com/AIPE-Labs/AIPE-Example/blob/v1.2.0/LICENSING.md", "reviewed": "machine"},
    {"scope": "The project's own measurements", "status": "own_work", "licence": "CC-BY-4.0",
     "basis": "https://doi.org/10.0000/example", "reviewed": "person"},
]


def test_data_rights_is_optional_and_its_shape_is_checked(manifest):
    assert errors([manifest]) == []                                    # every manifest valid before is valid now
    manifest["data_rights"] = copy.deepcopy(RIGHTS)
    assert errors([manifest]) == []
    for change in (lambda e: e.pop("licence"),                         # "no licence" must be said, not left out
                   lambda e: e.pop("basis"),
                   lambda e: e.update(status="public_domain"),         # not in the vocabulary
                   lambda e: e.update(reviewed="twice"),
                   lambda e: e.update(scope="short"),
                   lambda e: e.update(basis="http://example.org/x"),   # https only
                   lambda e: e.update(note="extra")):
        broken = copy.deepcopy(manifest)
        change(broken["data_rights"][0])
        assert codes(registry.validate([entry(broken)])) == {"schema"}
    manifest["data_rights"] = []
    assert codes(registry.validate([entry(manifest)])) == {"schema"}     # an empty list says nothing


def test_data_rights_basis_must_be_pinned_and_unclear_rights_warn(manifest):
    manifest["data_rights"] = copy.deepcopy(RIGHTS)
    found = registry.validate([entry(manifest)])
    assert codes(found) == set()
    unclear = [d for d in found if d["code"] == "data_rights_unclear"]
    assert len(unclear) == 1 and "transcribed from datasheets" in unclear[0]["message"]   # one of the three, by name
    for ref, pinned in (("main", False), ("HEAD", False), ("feature/x", False), ("v1.2.0", True), ("3.5.1", True),
                        ("a" * 40, True), ("a" * 7, False)):
        manifest["data_rights"][0]["basis"] = f"https://github.com/AIPE-Labs/AIPE-Example/blob/{ref}/LICENSING.md"
        assert ("data_rights_basis_not_pinned" in codes(registry.validate([entry(manifest)]))) is not pinned, ref
    manifest["data_rights"][0]["basis"] = "https://raw.githubusercontent.com/AIPE-Labs/AIPE-Example/main/LICENSING.md"
    assert "data_rights_basis_not_pinned" in codes(registry.validate([entry(manifest)]))
    manifest["data_rights"][0]["basis"] = "https://raw.githubusercontent.com/AIPE-Labs/AIPE-Example/v1.2.0/LICENSING.md"
    assert codes(registry.validate([entry(manifest)])) == set()
    assert registry.basis_ref("https://doi.org/10.0000/example") is None      # a link outside GitHub is not judged


def test_a_data_repository_without_data_rights_is_named(manifest):
    assert "data_rights_not_declared" not in codes(registry.validate([entry(manifest)]), "warning")   # a registry is not one
    manifest["type"] = "database"
    assert "data_rights_not_declared" in codes(registry.validate([entry(manifest)]), "warning")
    manifest["data_rights"] = copy.deepcopy(RIGHTS[2:])
    assert "data_rights_not_declared" not in codes(registry.validate([entry(manifest)]), "warning")
    # the diagram labels mark a data repository whose manifest type does not say so
    assert registry.data_ids() == {"aipe.magnetics-database"}
    marked = registry.read_yaml(ROOT / "sources/snapshots/aipe.magnetics-database.yaml")
    assert marked["type"] != "database" and "data_rights" not in marked
    assert "data_rights_not_declared" in codes(registry.validate([entry(marked)]), "warning")


def test_card_says_the_data_rights_in_words_and_llms_points_to_the_card(manifest):
    plain = "\n".join(registry.capability_card(manifest, {}))
    assert "Licence: `MIT`. Validation" in plain and "Data:" not in plain     # nothing changes for a capability without data
    manifest["data_rights"] = copy.deepcopy(RIGHTS)
    card = "\n".join(registry.capability_card(manifest, {}))
    assert "Licence: `MIT` (code). Validation" in card
    assert ("Data: Model tables from one maker (40 records): published on the repository owner's own determination; no "
            "permission from the data's owner is recorded; no licence named. [basis](https://github.com/AIPE-Labs/AIPE-Example/blob/v1.2.0/LICENSING.md)") in card
    assert ("Data: Values transcribed from datasheets (12 records): the source's published terms restrict reuse and no consent "
            "was obtained; no licence named; read by machine, not reviewed by a person. [basis](") in card
    assert "Data: The project's own measurements: the project's own work; licence `CC-BY-4.0`; every record reviewed by a person." in card
    for code in ("owner_determination", "source_terms_restrict_reuse", "own_work"):
        assert code not in card                                         # words, not enum codes
    assert set(registry.RIGHTS_WORDS) == set(json.loads((ROOT / "schema/capability-manifest.schema.json").read_text())["$defs"]["dataRights"]["properties"]["status"]["enum"])
    manifest["quickstart"] = copy.deepcopy(QUICK)
    payload = registry.document([entry(manifest)])
    source = {manifest["id"]: {"stage": "graduated", "release": "v1.0.0", "commit": "a" * 40}}
    assert "| not verified; data rights: see card |" in registry.entry_file(payload, source, None)
    manifest["data_rights"] = copy.deepcopy(RIGHTS[2:])                # only settled rights: no marker
    assert "data rights" not in registry.entry_file(registry.document([entry(manifest)]), source, None)
    manifest["data_rights"][0]["scope"] = "A scope with <b>markup</b> in it"
    assert "A scope with &lt;b>markup&lt;/b> in it" in "\n".join(registry.capability_card(manifest, {}))   # scope is data


STATUS_CELL = re.compile(r"(verified \d{4}-\d{2}-\d{2}|not verified|missing: (install|self_test)(, self_test)?)(; [^|;]+)?")


def status_cells(text):
    rows = text.split("| Capability | Install | Self-test | First command | Status |\n", 1)[1].splitlines()[1:]
    return [row.rsplit(" | ", 1)[1].removesuffix(" |") for row in itertools.takewhile(lambda row: row.startswith("|"), rows)]


def test_status_cell_of_the_start_table_keeps_the_shape_the_website_parses(manifest):
    checked_in = status_cells((ROOT / "generated/llms.txt").read_text(encoding="utf-8"))
    assert checked_in and all(STATUS_CELL.fullmatch(cell) for cell in checked_in), checked_in
    source = {manifest["id"]: {"stage": "graduated", "release": "v1.0.0", "commit": "a" * 40}}
    status = {"capabilities": {manifest["id"]: {"release": "v1.0.0", "install": "passed", "self_test": "passed", "checked_at": "2026-12-09T00:00:00Z"}}}

    def cell(quick, rights, record):
        m = {**copy.deepcopy(manifest), "quickstart": quick, "data_rights": copy.deepcopy(rights)}
        [found] = status_cells(registry.entry_file(registry.document([entry(m)]), source, record))
        assert STATUS_CELL.fullmatch(found), found
        return found

    assert cell(QUICK, [], status) == "verified 2026-12-09"
    assert cell(QUICK, RIGHTS, status) == "verified 2026-12-09; data rights: see card"
    assert cell(QUICK, [], None) == "not verified"
    assert cell({}, RIGHTS, None) == "missing: install, self_test; data rights: see card"
