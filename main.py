#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

Writes one line: the funniest explanation an AI agent could give for
renaming every variable in a codebase to data2.

Standard library only. The grader runs this with no network and no
third-party packages, so every import below is from the stdlib.
"""

import os

LINE = (
    "All variables are now data2 because search-and-replace asked me to "
    "confirm 1,204 replacements, and I confirmed the pattern, not the names."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
