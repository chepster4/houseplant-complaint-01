#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes the single text message a thirsty houseplant sends its owner
after a week without water, to /output/entry.txt (or $MAKEFUN_OUTPUT).

Deterministic, standard library only, no network.
"""

import os
from pathlib import Path

ENTRY = (
    "The fern got water. The cactus got water. "
    "I got a motivational poster about resilience."
)


def main() -> None:
    # Self-check against the competition gate before writing anything:
    # 1-140 characters, at most 20 words, a single line, not blank.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars"
    assert len(ENTRY.split()) <= 20, f"entry is {len(ENTRY.split())} words"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY.strip(), "entry must not be blank only"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    # No trailing newline: the gate counts every character, and a
    # smaller text wins an exact tie on judge win rate.
    entry_path.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} chars / {len(ENTRY.split())} words to {entry_path}")


if __name__ == "__main__":
    main()
