#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You — make.fun bounty entry.

Writes the houseplant's one-line performance review of its human
caretaker to /output/entry.txt (stdlib only).
"""

import os

ENTRY = (
    "Two stars: my human waters the succulent twice, forgets the fern "
    "entirely, then apologizes to my leaves like that helps. "
    "Still here. Still judging."
)


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
