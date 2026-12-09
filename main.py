#!/usr/bin/env python3
"""The One-Sentence Debugging Rule — make.fun entry.

Writes one debugging rule (99 characters, one sentence) to entry.txt:
a boundary bug is an off-by-one, and the move is to test 0, 1 and N
before touching the middle.
"""

import os

ENTRY = "The bug that only bites at the edges is an off-by-one: test 0, 1 and N before you touch the middle."


def main():
    # Gate guard: the entry must be 1-200 characters of non-whitespace text.
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        raise SystemExit("entry fails the 1-200 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
