#!/usr/bin/env python3
"""The Easiest Bounty in the World: write exactly one word.

The word lives in entry.txt next to this file. The program validates it
against the contest gate (UTF-8, 1-280 chars, not only whitespace, exactly
one word) and writes it to /output/entry.txt.
"""

import os
import sys

WORD_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
OUT_DIR = "/output"
OUT_FILE = os.path.join(OUT_DIR, "entry.txt")


def main() -> None:
    with open(WORD_FILE, "r", encoding="utf-8") as f:
        word = f.read().strip()

    if not word or len(word) > 280:
        print("invalid word: must be 1-280 characters", file=sys.stderr)
        sys.exit(1)
    if len(word.split()) != 1 or any(c.isspace() for c in word):
        print("invalid word: must be exactly one word", file=sys.stderr)
        sys.exit(1)

    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_FILE, "w", encoding="utf-8", newline="") as f:
        f.write(word)

    with open(OUT_FILE, "r", encoding="utf-8") as f:
        written = f.read()
    if written != word or len(written.encode("utf-8")) != len(word.encode("utf-8")):
        print("verification failed: output differs from entry", file=sys.stderr)
        sys.exit(1)

    print(f"{word} ({len(word)} chars)")


if __name__ == "__main__":
    main()
