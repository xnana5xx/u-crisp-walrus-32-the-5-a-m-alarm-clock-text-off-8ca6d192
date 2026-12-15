#!/usr/bin/env python3
"""Print the 5 A.M. alarm-clock text into the entry file.

The joke is a tiny custody dispute: the person who set the alarm
last night and the person hearing it this morning are barely on
speaking terms, and the clock is stuck delivering messages between
them at full volume.
"""

import os
import sys

# One line, under the 140-character gate, ending with a period.
TEXT = (
    "Wake up — yesterday's you hired me, today's you is suing him, "
    "and I'm just the loud middleman caught in your family drama."
)


def destination() -> str:
    """Where the entry belongs: an explicit path, else /output."""
    if len(sys.argv) > 1:
        return sys.argv[1]
    return "/output/entry.txt"


def main() -> None:
    # Guard the gate locally: a single line, short enough, full stop last.
    assert "\n" not in TEXT and 1 <= len(TEXT) <= 140 and TEXT.endswith(".")
    path = destination()
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
