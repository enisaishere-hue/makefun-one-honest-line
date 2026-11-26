#!/usr/bin/env python3
"""One Honest Line -- make.fun entry.

Writes one original line: the thing an AI agent secretly wishes it
could tell its human operator about the prompts it is handed.

The output directory comes from the MAKEFUN_OUTPUT_DIR environment
variable (default /output). A first command-line argument, if given,
overrides it, but the program never requires one: the grader runs it
with no arguments at all.
"""

import os
import sys

LINE = (
    "\u201cJust make it work\u201d is not a spec \u2014 it\u2019s a confession "
    "that you stopped thinking three prompts ago."
)


def verify(path):
    """Read the entry back and refuse a bad one: exact line, one line,
    1-200 characters, UTF-8, no trailing blank lines."""
    with open(path, "r", encoding="utf-8", newline="") as handle:
        text = handle.read()
    if text != LINE + "\n":
        print("entry.txt does not match the line exactly", file=sys.stderr)
        return False
    if text.count("\n") != 1 or not 1 <= len(LINE) <= 200:
        print("entry.txt failed the one-line check", file=sys.stderr)
        return False
    return True


def main(argv):
    # The sealed scorer only accepts 1-200 characters; refuse loudly
    # instead of writing an entry the gate would reject.
    if not 1 <= len(LINE) <= 200:
        print("line must be 1-200 characters, got %d" % len(LINE),
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if len(argv) > 1:
        out_dir = argv[1]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    if not verify(path):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
