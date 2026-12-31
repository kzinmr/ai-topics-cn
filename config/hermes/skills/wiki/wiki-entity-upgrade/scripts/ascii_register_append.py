#!/usr/bin/env python3
"""Append a dated section to a git-tracked, append-only learnings register.

Usage: python3 ascii_register_append.py <register-path> <lines-json-file>

- Refuses to run if the register is mass-deleted vs HEAD (sibling wipe);
  instructs `git checkout -- <path>` first.
- Appends the JSON-array lines with a newline after a blank separator.
- Verifies an append-only invariant after the write: the register must gain
  exactly len(lines)+2 lines and `git diff` must show zero deletion lines.
"""
import io
import json
import subprocess
import sys


def main():
    if len(sys.argv) != 3:
        sys.exit("usage: ascii_register_append.py <register-path> <lines-json-file>")
    path, lines_file = sys.argv[1], sys.argv[2]

    lines = json.load(io.open(lines_file, encoding="utf-8"))
    assert isinstance(lines, list) and all(isinstance(l, str) for l in lines), \
        "lines file must be a JSON array of strings"

    blob = subprocess.check_output(
        ["git", "show", "HEAD:" + _rel(path)]).decode("utf-8")
    cur = io.open(path, encoding="utf-8").read()
    blob_lines = blob.count("\n")
    cur_lines = cur.count("\n")
    if cur_lines < blob_lines - 20:
        sys.exit("register looks wiped vs HEAD (%d lines now vs %d committed); "
                 "run `git checkout -- %s` first" % (cur_lines, blob_lines, path))

    if not cur.endswith("\n"):
        cur += "\n"
    new = cur + "\n" + "\n".join(lines) + "\n"
    io.open(path, "w", encoding="utf-8").write(new)

    chk = io.open(path, encoding="utf-8").read()
    assert chk.count("\n") == cur_lines + len(lines) + 1, "line-count invariant"
    diff = subprocess.check_output(["git", "diff", "--", path]).decode("utf-8")
    dels = [l for l in diff.splitlines() if l.startswith("-") and not l.startswith("---")]
    assert not dels, "append-only invariant violated: %d deletion lines" % len(dels)
    print("APPEND OK: %d lines, 0 deletions" % len(lines))


def _rel(path):
    # path may be absolute under the repo; git show needs a repo-relative path
    out = subprocess.check_output(
        ["git", "rev-parse", "--show-toplevel"]).decode("utf-8").strip()
    if path.startswith(out + "/"):
        return path[len(out) + 1:]
    return path


if __name__ == "__main__":
    main()
