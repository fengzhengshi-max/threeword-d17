#!/usr/bin/env python3
"""Canary Died Screaming: a three-word production outage alert.

The first draft ("Prod Is Down") was form-perfect but generic: any
status page says that. A canary deployment exists precisely to die
quietly on a small slice of traffic before everyone else does, so a
canary that died *screaming* is already an escalation -- and the
parenthetical lands the real incident, which is that the warning was
seen and shipped past anyway. Three words of alert, one brief reason,
and the whole postmortem in a single line an on-call engineer would
paste straight into the incident channel.

Writes that one line to /output/entry.txt, or to
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set.
"""

import os

ENTRY = "Canary Died Screaming (we shipped it anyway)"


def check(entry):
    """Refuse to write anything that breaks the stated form."""
    assert 1 <= len(entry) <= 140, "entry must be 1-140 characters"
    assert "\n" not in entry, "entry must be a single line"
    head, sep, reason = entry.partition(" (")
    assert sep and reason.endswith(")"), "needs a parenthetical reason"
    assert len(head.split()) == 3, "alert must be exactly three words"
    assert reason[:-1].strip(), "parenthetical reason must not be empty"


def main():
    check(ENTRY)
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(f"wrote {path}: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
