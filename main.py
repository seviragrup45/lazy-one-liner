#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — make.fun entry program.

Writes a single lazy one-liner (<= 200 characters) to /output/entry.txt.
Deterministic: the same text on every run.
"""

import os

ENTRY = (
    "I finally made a to-do list, then got so tired just looking at it "
    "that I added 'take a nap' at the top — and crossed it off first."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
