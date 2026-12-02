#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — make.fun entry.

Writes the one-line pitch to /output/entry.txt.
"""

import os

ENTRY = "One pebble buys this hand-cut glacier cube \u2014 your own private iceberg, neighbours not included, and every penguin in the colony will waddle past twice just to look."

LIMIT = 199


def main() -> None:
    line = ENTRY.strip()
    assert 1 <= len(line) <= LIMIT, f"entry length {len(line)} outside 1..{LIMIT}"
    assert "\n" not in line, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
