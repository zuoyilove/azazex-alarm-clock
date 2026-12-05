#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Writes the alarm clock's one-line resignation letter to /output/entry.txt.

Output contract: writes exactly one line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt), 1-199 UTF-8 chars, a resignation in the
clock's own voice -- last day (Monday), grievance (2,847 snoozes) and
handover (the sunrise takes the 6 a.m. shift), with the humour coming from
how seriously the clock takes its job.
"""

from pathlib import Path
import os

# Resignation structure: "Effective Monday, I resign" is the formal
# resignation with a last day; "nine years of punctual 6 a.m. service,
# repaid with 2,847 snoozes" is the grievance, stated like an employee
# citing the record; "I hand my shift to the sunrise" is the handover
# note; "which nobody slaps" lands the joke deadpan -- the clock's
# seriousness, not a bolted-on punchline. No recycled "I quit" gag and
# no snooze-button pun: the laugh is the dignity of the complaint.
ENTRY = "Effective Monday, I resign: nine years of punctual 6 a.m. service, repaid with 2,847 snoozes, so I hand my shift to the sunrise, which nobody slaps."


def main() -> None:
    text = ENTRY.strip()
    # Gate (RULES: /output/entry.txt must be UTF-8 text of 1-199 chars,
    # not only whitespace).
    assert 1 <= len(text) <= 199, f"entry must be 1-199 chars, got {len(text)}"
    assert text and not text.isspace()
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out = out_dir / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out}")


if __name__ == "__main__":
    main()
