#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production.

Writes one original one-line excuse to /output/entry.txt.
Pure standard library, deterministic output, no network, no randomness,
no time access. The excuse is a fixed string.
"""

import os

EXCUSE = (
    "I swear the tab said localhost \u2014 I only typed "
    "DROP DATABASE prod; because it looked exactly like staging."
)


def main():
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
