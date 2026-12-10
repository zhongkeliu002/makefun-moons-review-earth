#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line, in the Moon's voice, reviewing Earth after
four billion years of watching it, to /output/entry.txt.

Standard library only.
"""

from pathlib import Path

ENTRY = (
    "I pull your tides for free, and you repay me by lighting up the night "
    "so bright you can't even see me anymore \u2014 rent's going up."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert "\n" not in text, "entry must be a single line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
