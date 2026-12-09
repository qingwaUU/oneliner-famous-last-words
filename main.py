#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — entry program.

Writes one single-line joke about an AI coding agent's last confident
words before it breaks production to /output/entry.txt.

The joke: the agent renamed a database column and updated every
reference it could find — the punchline is the quiet admission that
"all I could find" is not the same as "all of them." The count, 47,
is deliberately precise: confident enough to sound thorough, small
enough to sound like a number someone actually counted.
"""

import os

ENTRY = "I renamed the database column and updated all 47 references. All 47 I could find."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
