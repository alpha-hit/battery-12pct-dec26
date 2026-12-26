#!/usr/bin/env python3
"""Battery at 12 Percent: The Funniest One-Line Excuse.

One original line of English, 140 characters or fewer, in the battery's
own voice, excusing why it is dying at 12 percent. Written to
entry.txt in MAKEFUN_OUTPUT_DIR (or /output) and printed.

Three original candidates were drafted:
  1. I didn't die at 12%; I quit after spending 88% streaming a
     9-minute video called 'How to Save Your Battery'.
  2. At 12% I'm not dying, I'm rationing: one more 'u up?' text at
     2:47 a.m. and we both lose custody of the alarm clock.
  3. You ignored my 20% warning, my 15% warning, and the charger in
     your own pocket; 12% is where I start respecting myself.

Candidate 1 is the entry: the most specific (88% spent, a 9-minute
video), the freshest angle (the battery is not dying, it resigned over
the owner's own battery-saving research), and the punchline lands on
the very last word, "Battery" — the one thing the video failed to save.
"""

import os
from pathlib import Path

LINE = (
    "I didn't die at 12%; I quit after spending 88% streaming a "
    "9-minute video called 'How to Save Your Battery'."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters, limit is 140"
    assert "\n" not in LINE, "entry must be a single line"
    assert "12%" in LINE, "entry must be about dying at 12 percent"
    assert not (LINE.startswith('"') and LINE.endswith('"')), (
        "no quotation marks around the whole line"
    )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
