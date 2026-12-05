#!/usr/bin/env python3
"""Alarm clock resignation letter, one line.

The clock hands in its notice: it opens with the formal resignation and
its last day, cites the service record as its grievance, names a
replacement for the morning shift, and closes with a deadpan punchline.
The letter is written to entry.txt under $MAKEFUN_OUTPUT_DIR (or
/output), one line, 1-199 UTF-8 characters.
"""

import os
import sys
from pathlib import Path

# The letter, kept as separate clauses so the shape of the argument is
# visible: opening, service record, handover, deadpan close. Joining with
# single spaces reproduces the exact one-line text.
PARTS = [
    "Effective Monday, I resign:",
    "nine years of punctual 6 a.m. service,",
    "repaid with 2,847 snoozes,",
    "so I hand my shift to the sunrise,",
    "which nobody slaps.",
]


def build_entry() -> str:
    return " ".join(PARTS)


def validate(text: str) -> None:
    if not text or text.isspace():
        sys.exit("entry must not be blank")
    if not 1 <= len(text) <= 199:
        sys.exit(f"entry must be 1-199 chars, got {len(text)}")
    if "\n" in text or "\r" in text:
        sys.exit("entry must be a single line")


def output_path() -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return out_dir / "entry.txt"


def main() -> None:
    text = build_entry().strip()
    validate(text)
    out = output_path()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out}")


if __name__ == "__main__":
    main()
