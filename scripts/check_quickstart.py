#!/usr/bin/env python3
"""Run the declared `quickstart.install` and `quickstart.self_test` of graduated capabilities in fresh environments.

Writes generated/quickstart-status.json. This is the only script of the Registry that executes commands taken from
manifests, so it is never part of the build or of pull-request CI: it runs on a schedule, in a throwaway runner, and its
result reaches the index through a reviewed pull request. A failure never blocks the index; it changes "verified" to
"not verified" on the page.

Each capability gets its own virtual environment and an empty working directory. `install` runs first; `self_test`
runs only if `install` succeeded, with the environment's bin directory first on PATH.
"""
import argparse
import datetime as dt
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import tempfile
import time
import venv

from registry import ROOT, RegistryError, discover, json_text, stage_of

VERSION = "0.1.0"


def run(command, cwd, env, timeout):
    started = time.monotonic()
    try:
        done = subprocess.run(["bash", "-c", command], cwd=cwd, env=env, capture_output=True, text=True, timeout=timeout, check=False)
        outcome = "passed" if done.returncode == 0 else "failed"
        tail = (done.stdout + done.stderr)[-400:].strip() or f"exit status {done.returncode}, no output"
    except subprocess.TimeoutExpired:
        outcome, tail = "timeout", f"no result within {timeout} s"
    return outcome, round(time.monotonic() - started, 1), tail.strip()


def check(manifest, release, workdir, timeout, now):
    quick = manifest["quickstart"]
    environment = Path(workdir) / "env"
    venv.EnvBuilder(with_pip=True, clear=True).create(environment)
    binary = environment / ("Scripts" if os.name == "nt" else "bin")
    empty = Path(workdir) / "work"
    empty.mkdir()
    env = {**os.environ, "PATH": f"{binary}{os.pathsep}{os.environ.get('PATH', '')}", "VIRTUAL_ENV": str(environment), "PIP_DISABLE_PIP_VERSION_CHECK": "1"}
    env.pop("PYTHONPATH", None)
    record = {"release": release, "checked_at": now, "install": "not_declared", "self_test": "not_declared", "seconds": 0.0}
    if "install" in quick:
        record["install"], seconds, tail = run(quick["install"], empty, env, timeout)
        record["seconds"] += seconds
        if record["install"] != "passed":
            record["detail"] = tail
    if "self_test" in quick:
        if record["install"] == "passed":
            record["self_test"], seconds, tail = run(quick["self_test"], empty, env, timeout)
            record["seconds"] = round(record["seconds"] + seconds, 1)
            if record["self_test"] != "passed":
                record["detail"] = tail
        else:
            record["self_test"] = "not_run"
    return record


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--sources", type=Path, default=ROOT / "sources/repositories.yaml")
    parser.add_argument("--output", type=Path, default=ROOT / "generated/quickstart-status.json")
    parser.add_argument("--only", action="append", help="capability id; repeatable (default: every graduated capability with a quickstart)")
    parser.add_argument("--timeout", type=int, default=600, help="seconds per command")
    parser.add_argument("--now", help="RFC 3339 timestamp to record (default: current UTC time)")
    args = parser.parse_args(argv)
    now = args.now or dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    try:
        entries = discover(args.sources)
    except (RegistryError, OSError, UnicodeError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    results = {}
    for entry in entries:
        manifest, provenance = entry["manifest"], entry["provenance"]
        if stage_of(provenance) != "graduated" or "quickstart" not in manifest or (args.only and manifest["id"] not in args.only):
            continue
        workdir = tempfile.mkdtemp(prefix="aipe-quickstart-")
        try:
            results[manifest["id"]] = check(manifest, provenance.get("release"), workdir, args.timeout, now)
        finally:
            shutil.rmtree(workdir, ignore_errors=True)
        record = results[manifest["id"]]
        print(f"{manifest['id']}: install {record['install']}, self-test {record['self_test']}, {record['seconds']} s")
    document = {"schema_version": VERSION,
                "note": "Written by scripts/check_quickstart.py. 'passed' means the declared command exited 0 in a fresh environment; it says nothing about engineering correctness.",
                "environment": {"python": platform.python_version(), "platform": platform.system().lower()},
                "capabilities": dict(sorted(results.items()))}
    args.output.write_text(json_text(document), encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
