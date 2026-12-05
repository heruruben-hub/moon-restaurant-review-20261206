#!/usr/bin/env python3
"""Write a one-sentence review of a restaurant on the Moon."""

import os

OPENING = (
    "I paid $340 for the Earth-view table and a sealed pouch of soup "
    "in a dining room with no air, "
)
PUNCHLINE = (
    "which would be forgivable if the "
    "main flavour were not my own recycled breath."
)
ENTRY = OPENING + PUNCHLINE


def main() -> None:
    if os.path.isdir("/output"):
        output_dir = "/output"
    else:
        output_dir = os.path.join(os.getcwd(), "output")

    assert 1 <= len(ENTRY) <= 240

    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
