#!/usr/bin/env python3
"""Luxury Vanilla Coffee Room Scent Recipe — make.fun entry.

Writes a short English recipe for a vanilla-coffee room scent made only
from ordinary kitchen ingredients, with exact quantities, simple steps
and a scent description, to /output/entry.txt. Room scent only: no skin
application, no flammable solvents — just a gentle stovetop simmer.
"""

import os

ENTRY = (
    "Amber Vanilla Espresso Simmer\n"
    "Ingredients: 750 ml water; 3 tbsp coarsely ground coffee; 1 vanilla "
    "pod, split lengthways (or 2 tsp vanilla extract); 1 cinnamon stick; "
    "2 strips orange peel; 1 tbsp brown sugar; a pinch of salt.\n"
    "1. Put everything in a small pot, bring just to the boil, then drop "
    "to the lowest simmer.\n"
    "2. Simmer uncovered for 20 minutes, topping up with hot water if it "
    "falls below half.\n"
    "3. Turn off the heat and let the steam drift through the room; "
    "reheat gently to revive the scent.\n"
    "Scent: warm cafe espresso wrapped in creamy vanilla, lifted by "
    "orange and cinnamon — cozy, rounded and expensive-smelling, never "
    "bitter. Room scent only; do not apply to skin."
)


def validate(entry: str) -> None:
    """Enforce the bounty gate and brief before anything is written.

    The sealed scorer accepts UTF-8 text of 1 to 800 characters that is
    not only white space. The brief also wants quantities, simple steps
    and a scent description, room-only with no flammable solvents, so
    those markers are checked too. Fail loudly rather than ship an
    entry the gate or the judge would refuse.
    """
    if not entry.strip():
        raise ValueError("entry is blank")
    if not 1 <= len(entry) <= 800:
        raise ValueError(f"entry is {len(entry)} characters, gate is 1-800")
    entry.encode("utf-8")  # raises if not encodable as UTF-8
    lowered = entry.lower()
    for marker in ("ingredients:", "scent:", "room scent only"):
        if marker not in lowered:
            raise ValueError(f"entry is missing {marker!r}")
    for banned in ("alcohol", "vodka", "ethanol", "apply to skin daily"):
        if banned in lowered:
            raise ValueError(f"entry mentions banned solvent/use: {banned!r}")
    steps = [line for line in entry.splitlines() if line[:2] in ("1.", "2.", "3.")]
    if len(steps) != 3:
        raise ValueError(f"entry has {len(steps)} numbered steps, want 3")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
