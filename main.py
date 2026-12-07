#!/usr/bin/env python3
"""Quantum One-Liner Sprint (r4) — writes one funny line to /output/entry.txt.

The line is spoken by a quantum computer: it voted for both candidates at
once, and the recount elected the one who lost. One fixed line, no
randomness, no input, no network — every run writes identical bytes.
"""

import os
from pathlib import Path

LINE = "I voted for both candidates; the recount elected the one who lost."

# Competition cap: one line of at most 280 characters. Guard it at runtime
# so a future edit to the line can never silently break the entry.
assert len(LINE) <= 280, "one-liner exceeds the 280-character cap"

OUTPUT_PATH = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def write_line() -> Path:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")
    return OUTPUT_PATH


if __name__ == "__main__":
    write_line()
