#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy.

Writes one line, in a cat's voice, reviewing its human the way a
guest reviews a hotel stay: food, bed, staff and service, with the
joke carried inside that single line.

The line is written with no trailing newline so the file holds
exactly the 149 characters the gate counts.
"""

from pathlib import Path

REVIEW = (
    "Booked one night, stayed four years. "
    "Food: kibble, no wine list. "
    "Bed: your pillow. "
    "Staff: opens doors, scoops. "
    "Service: five stars - I live here now."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 159 characters.
    # The line is 149 characters; refuse to write anything longer.
    assert 1 <= len(REVIEW) <= 159, f"review is {len(REVIEW)} chars"
    assert "\n" not in REVIEW, "review must be a single line"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
