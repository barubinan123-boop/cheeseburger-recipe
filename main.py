#!/usr/bin/env python3
"""Write a one-line McDonald's-style cheeseburger recipe to /output/entry.txt.

The line packs the classic fast-food build into 160 characters: a soft
sesame bun toasted briefly, a thin 45g beef patty seared fast and salted
on the flip so the crust stays juicy, American cheese melted over it,
then pickles, diced onion, ketchup and mustard. A short wrapped rest
steams the bun soft again and lets the cheese turn glossy-molten, the
way a wrapped counter cheeseburger eats.
"""

import os

ENTRY = (
    "Toast soft sesame bun 15s; sear 45g thin beef patty 40s/side, "
    "salt on flip, American cheese; 2 pickles, diced onion, ketchup, "
    "mustard; wrap 30s glossy-molten."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(entry: str) -> None:
    """Guard the gate rules: one line, 1-160 characters, classic fields."""
    if not 1 <= len(entry) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(entry)}")
    if "\n" in entry or entry != entry.strip():
        raise ValueError("entry must be a single trimmed line")
    for field in ("bun", "patty", "cheese", "pickles", "onion",
                  "ketchup", "mustard"):
        if field not in entry:
            raise ValueError(f"classic field missing from entry: {field}")


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
