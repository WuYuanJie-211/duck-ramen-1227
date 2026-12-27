#!/usr/bin/env python3
"""One-line ramen recipe entry for make.fun.

Writes the single-sentence recipe to /output/entry.txt as UTF-8.
"""
import os

ENTRY = (
    "Dry-char 30g ginger in a hot pot 3 min, simmer in 500ml duck stock "
    "15 min, pour over 20ml white soy + 5ml rice vinegar tare, add 120g "
    "noodles boiled 90s, top with seared duck, scallions, yuzu."
)


def main():
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.endswith(".") and "\n" not in ENTRY
    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        target = "./entry.txt"
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
