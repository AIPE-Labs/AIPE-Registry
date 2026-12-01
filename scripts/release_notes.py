#!/usr/bin/env python3
"""Print the newest released version in CHANGELOG.md; with a path, also write that section there as release notes.

The newest version is the first heading of the form `## X.Y.Z` (an `## Unreleased` section is skipped).
Exits 1 when the changelog has no such section.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
HEADING = re.compile(r"^## (\d+\.\d+\.\d+)\b.*$")


def newest(text):
    lines = text.splitlines()
    for start, line in enumerate(lines):
        match = HEADING.match(line)
        if match:
            end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
            return match.group(1), "\n".join(lines[start + 1:end]).strip() + "\n"
    return None, None


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    version, notes = newest((ROOT / "CHANGELOG.md").read_text(encoding="utf-8"))
    if version is None or not notes.strip():
        print("CHANGELOG.md has no released section", file=sys.stderr)
        return 1
    if argv:
        Path(argv[0]).write_text(notes, encoding="utf-8", newline="\n")
    print(version)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
