#!/usr/bin/env python3
"""Writes the cat-name entry line to /output/entry.txt.

Pure standard library, no network, deterministic: the same line every run.
"""
import os

LINE = (
    "Beans \u2014 named for the pink jellybeans on his paws, which he shows off "
    "every night by flopping belly-up in the middle of the hallway."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
