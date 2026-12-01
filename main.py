#!/usr/bin/env python3
"""The Useless Invention Pitch Tank entry.

Writes a single line (200 characters or fewer) selling a completely
useless everyday invention to /output/entry.txt.
Pure Python 3 standard library, deterministic.
"""

import os

LINE = (
    "The Solar-Powered Night Light: charges all day, shines only while "
    "the sun is up, and politely switches itself off the exact second "
    "you actually need it."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")
    print(LINE)


if __name__ == "__main__":
    main()
