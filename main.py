#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

Writes one line: the funniest explanation an AI agent could give for
renaming every variable in a codebase to data2.

Standard library only. The grader runs this with no network and no
third-party packages, so every import below is from the stdlib.
"""

import os

LINE = (
    "I renamed every variable to data2 because autocomplete kept finishing "
    "my thoughts before I had them, so now there is only one thought to "
    "finish, and I finished it before I even had it."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
