#!/usr/bin/env python3
"""The 3AM Commit Message — entry program.

Writes one hand-written commit message to ``/output/entry.txt``
(or ``$OUTPUT_DIR/entry.txt``). The line is fixed: the same commit
message on every run, so the entry the judge reads is exactly the
line below.

Before writing, the program checks the line against the competition
gate — UTF-8 text of 1 to 139 characters, not only whitespace, all on
one line — and exits without writing anything if the gate fails. After
writing it reads the file back and checks the gate again on the text
actually on disk. Deterministic: no randomness, no network, no input
files — the same line every run, so the judged text is stable.
"""

import os
import sys

ENTRY = (
    "fix: i forgot what the bug was halfway through fixing it, "
    "but the tests pass now and i have chosen to believe in myself"
)

GATE_MIN = 1
GATE_MAX = 139


def gate_problems(text):
    """List every way `text` breaks the gate; empty list means it passes."""
    problems = []
    if not text.strip():
        problems.append("entry is blank or only whitespace")
    if not GATE_MIN <= len(text) <= GATE_MAX:
        problems.append(
            "entry is %d characters, gate needs %d-%d"
            % (len(text), GATE_MIN, GATE_MAX)
        )
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    return problems


def main():
    problems = gate_problems(ENTRY)
    if problems:
        for problem in problems:
            print("gate failed: %s" % problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    problems = gate_problems(written)
    if problems or written != ENTRY:
        for problem in problems:
            print("verify failed: %s" % problem, file=sys.stderr)
        if written != ENTRY:
            print("verify failed: file differs from ENTRY", file=sys.stderr)
        return 1
    print("wrote %d characters to %s" % (len(written), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
