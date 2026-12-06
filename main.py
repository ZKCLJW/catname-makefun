#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That: One Line.

Writes one line of plain text — the cat's name and the story behind it —
to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt when unset).
Pure standard library, deterministic, no network.
"""

import os
import sys

LINE = "Beans \u2014 named for the pink jellybeans on his paws, which he shows off every night by flopping belly-up in the middle of the hallway."


def main() -> int:
    # Self-check against the sealed gate: 1-280 UTF-8 chars, not only whitespace.
    # The line must land exactly as written — one line, no trailing newline.
    if not (1 <= len(LINE) <= 280):
        print(f"gate fail: line is {len(LINE)} chars, must be 1-280", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("gate fail: line is only whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    # Verify what landed on disk matches the line exactly, byte for byte.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("gate fail: written text differs from the line", file=sys.stderr)
        return 1

    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
