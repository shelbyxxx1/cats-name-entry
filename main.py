#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That: One Line.

Writes one line of plain text to /output/entry.txt: the cat's name and
why it is called that. Stdlib only, no network, no secrets, deterministic.
"""

import os
import sys

LINE = "Beans \u2014 named for his toe beans, which he plants on my face at 4 a.m. sharp every single morning."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def gate(text: str) -> str:
    """The sealed scorer's gate: one non-blank UTF-8 line, 1-280 chars."""
    text = text.strip()
    if not text:
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main() -> int:
    try:
        text = gate(LINE)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    # /output is a mount point at grade time: create it if missing, but
    # never delete the directory itself or its other contents.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Round-trip check: what the grader reads must be exactly the line.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        back = f.read()
    if back != text + "\n":
        print("round-trip mismatch", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
