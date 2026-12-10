#!/usr/bin/env python3
"""One-line joke about robots taking over everyday life.

Writes a single joke to /output/entry.txt. The joke is built on one
specific everyday gadget (the robot vacuum) and turns on a fresh twist:
the robot is not the servant, it is the one keeping a file on us.
"""

import os

JOKE = (
    "My robot vacuum filed an HR complaint against me: apparently I'm the "
    "one making the mess, and it's just here to document it."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
