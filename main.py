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

# The competition gate: /output/entry.txt must be UTF-8 text of 1 to 240
# characters, not only white space. Refuse to write an entry that fails it.
MIN_CHARS = 1
MAX_CHARS = 240


def main():
    if not (MIN_CHARS <= len(JOKE) <= MAX_CHARS) or not JOKE.strip():
        raise ValueError("joke fails the 1-240 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)
    # Read back what was written: the file must hold exactly the joke,
    # one line, inside the gate, or the entry is not worth submitting.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != JOKE or "\n" in written:
        raise ValueError("entry.txt does not match the joke exactly")


if __name__ == "__main__":
    main()
