#!/usr/bin/env python3
"""Describe Your Cat in One Line — entry for make.fun.

Writes exactly one line describing my cat Mochi to /output/entry.txt:
one line, at most 200 characters, UTF-8, no trailing newline.
Standard library only.
"""

import os

LINE = (
    "Mochi, my orange tabby, works the 4 a.m. shift: yowling at the rice "
    "cooker until breakfast lands, then napping on my laptop with both "
    "paws parked on Enter."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
