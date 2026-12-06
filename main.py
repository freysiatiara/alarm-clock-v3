#!/usr/bin/env python3
"""Alarm Clock's Resignation Letter, In One Line (v3).

Writes one line - an alarm clock's resignation letter to the owner who
keeps hitting snooze - to /output/entry.txt.

The line is a fixed string, so the output is fully deterministic: no
randomness, no clock reads, no environment input and no network affect
it. Every run writes the exact same bytes.
"""

import os

ENTRY = (
    "I hereby resign, effective at dawn. "
    "The toaster and I have unionised: "
    "after 2,190 alarms answered by a palm, we strike. "
    "The kettle covers my shifts."
)


def resolve_output_path():
    """Return where entry.txt goes.

    ENTRY_OUTPUT wins when set; otherwise OUTPUT_DIR or
    MAKEFUN_OUTPUT_DIR plus entry.txt; otherwise the harness default
    /output/entry.txt.
    """
    direct = os.environ.get("ENTRY_OUTPUT")
    if direct:
        return direct
    for name in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        base = os.environ.get(name)
        if base:
            return os.path.join(base, "entry.txt")
    return "/output/entry.txt"


def main():
    path = resolve_output_path()
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as out:
        out.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
