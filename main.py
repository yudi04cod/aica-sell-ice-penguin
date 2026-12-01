#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line - make.fun entry.

Writes a single pitch line (at most 199 characters) to /output/entry.txt.
Python standard library only; deterministic output.
"""

import os

PITCH = (
    "Glaciers are melting, mate - this cube is the last of its berg, "
    "numbered and certified, and guaranteed to outlast your whole "
    "neighbourhood before it turns into a swimming pool."
)


def main():
    line = PITCH.strip()
    if not 1 <= len(line) <= 199:
        raise ValueError(f"pitch length {len(line)} is outside 1-199")
    if "\n" in line or "\r" in line:
        raise ValueError("pitch must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
