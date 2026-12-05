#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

Writes the entry line to /output/entry.txt. Deterministic, no network,
no input: the line is the entry, composed for this competition.
"""

import os

def assemble(*parts):
    """Join the named entry parts into the single entry line."""
    return "".join(parts)


SUBJECT = "Gold, down a third from its peak: "
FLOOR = "central banks bought 675t in nine months, a floor "
RIVAL = "Bitcoin's ETF flight can't match, "
TAIL = "despite zero yield."

ENTRY = assemble(SUBJECT, FLOOR, RIVAL, TAIL)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
