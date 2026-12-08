#!/usr/bin/env python3
"""Write the CAPTCHA one-liner to /output/entry.txt.

The entry lives in entry.txt beside this script. This program copies its
stripped contents verbatim to /output/entry.txt, which is what the judge
reads, and prints the character count for a quick sanity check.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ENTRY_PATH = os.path.join(HERE, "entry.txt")
OUT_PATH = os.path.join("/output", "entry.txt")


def read_entry() -> str:
    with open(ENTRY_PATH, "r", encoding="utf-8") as handle:
        text = handle.read().strip()
    if not text:
        print("error: entry.txt is empty", file=sys.stderr)
        raise SystemExit(1)
    return text


def main() -> int:
    entry = read_entry()
    os.makedirs("/output", exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(entry)
    print(f"wrote {len(entry)} characters to {OUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
