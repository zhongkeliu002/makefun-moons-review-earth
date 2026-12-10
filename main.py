#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line, in the Moon's voice, reviewing Earth after
four billion years of watching it, to /output/entry.txt.

The line is framed as a landlord's complaint: four billion years of
unpaid tidal work, answered with light pollution that hides the
landlord from its own tenants.

Standard library only.
"""

from pathlib import Path

# The Moon speaks here as the patient landlord: tides pulled on the
# house for free, night skies flooded with borrowed light, and after
# four billion years of silence the rent notice finally arrives.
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
