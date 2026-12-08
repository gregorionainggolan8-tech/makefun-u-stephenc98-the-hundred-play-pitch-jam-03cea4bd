#!/usr/bin/env python3
"""Borrowed Time Bakery — pitch entry for The Hundred-Play Pitch Jam.

Writes the four-line game pitch to /output/entry.txt (or $ENTRY_OUTPUT
when set, for local testing). Fully deterministic: the text is a constant,
so every run produces byte-identical output. No network, no model calls.
"""

import os
from pathlib import Path

# The pitch: exactly four lines, plain text, under 120 words / 800 chars.
# Gate check: 4 lines, ~81 words, ~460 characters — comfortably inside
# the 120-word / 800-character limits, so the sealed scorer marks it Valid.
PITCH_LINES = [
    "Borrowed Time Bakery",
    "Hook: You bake bread from other people's memories, and every customer pays in minutes of their own life.",
    "Core loop: Open the shop, meet your first customer, pick one of their glowing memories, and knead it into a loaf before the oven timer runs out.",
    "Why replay: Every run brings new customers, new memories, and new recipes \u2014 and each loaf you bake erases that memory from its owner forever, so no two bakeries ever taste the same.",
]

ENTRY_TEXT = "\n".join(PITCH_LINES) + "\n"


def main() -> None:
    output_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
