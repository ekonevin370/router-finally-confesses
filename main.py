#!/usr/bin/env python3
"""Entry for: One Line: Your Wi-Fi Router Finally Confesses."""

import os

ENTRY = (
    "I die at 2 a.m. because your cat sleeps on me for warmth, "
    "you call it a firmware issue, and frankly she is the only one "
    "here who appreciates me."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280 and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
