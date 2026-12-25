#!/usr/bin/env python3
"""Santal 33 at the Kitchen Table: A Beginner's Perfume Recipe.

Writes the entry to /output/entry.txt.
Python 3 standard library only; no network and no external files.
"""

import os
import re
from decimal import Decimal

ENTRY = "Santal 33 at the Kitchen Table (inspired-by) — 100.00g batch\nPerfumer's alcohol (190-proof) 80.90g; sandalwood oil 6.00g; cedarwood oil 4.00g; ambroxan 3.00g; cardamom oil 1.50g; iris (alpha-isomethyl ionone) 1.50g; leather accord (10% in DPG) 1.00g; papyrus (cypriol oil) 0.80g; violet leaf absolute 0.30g; distilled water 1.00g. Total: 100.00g.\nMethod: weigh all on a 0.01g scale into a glass bottle. Add ambroxan to the alcohol first; swirl in warm (not hot) water until dissolved. Add sandalwood, cedar, cypriol, leather accord, iris, cardamom, violet leaf, then water last. Cap, shake 1 minute.\nMaceration/curing: store dark and cool 4 weeks, shaking daily the first week, then weekly; rest 2 more weeks before use (6 weeks total) so spice softens and woods/ambrox fuse. Filter through a coffee filter if cloudy.\nPatch test: dab a drop on the inner elbow, wait 24 hours, and do not use if redness, itching or burning appears. Flammable — keep from flame, eyes, broken skin and children."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARACTERS = 1000


def validate_entry(text: str) -> str:
    """Return text unchanged, or raise ValueError if it breaks the gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > MAX_CHARACTERS:
        raise ValueError(
            f"entry is {len(text)} characters; limit is {MAX_CHARACTERS}"
        )
    if "\r" in text:
        raise ValueError("entry must use plain newlines")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    quote_pairs = {'"': '"', "'": "'", "“": "”", "‘": "’"}
    if len(text) >= 2 and quote_pairs.get(text[0]) == text[-1]:
        raise ValueError("entry must not be wrapped in quotation marks")
    if "  " in text:
        raise ValueError("entry must use single spaces")
    lowered = text.lower()
    for note in ("sandalwood", "cardamom", "iris", "violet",
                 "ambrox", "leather", "papyrus", "cedar"):
        if note not in lowered:
            raise ValueError(f"recipe is missing the {note} note")
    for required in ("maceration", "curing", "patch test", "flammable"):
        if required not in lowered:
            raise ValueError(f"recipe is missing {required}")
    # The ingredient list is the second line; its grams (and only
    # those) must sum to exactly 100.00g for the 100g batch.
    lines = text.split("\n")
    if len(lines) != 5:
        raise ValueError("recipe must keep its five-line shape")
    grams = [Decimal(g) for g in re.findall(r"(\d+\.\d{2})g", lines[1])]
    # Drop the trailing "Total: 100.00g" restatement before summing.
    if not grams or grams[-1] != Decimal("100.00"):
        raise ValueError("ingredient list must state its 100.00g total")
    ingredients = grams[:-1]
    if len(ingredients) != 10:
        raise ValueError("recipe must list ten ingredients")
    if sum(ingredients) != Decimal("100.00"):
        raise ValueError(
            f"ingredient grams sum to {sum(ingredients)}g, not 100.00g"
        )
    # Each gram figure is also its percentage of the batch, so the
    # percentages must sum to exactly 100.00 as well.
    if sum(ingredients) / Decimal("100") * 100 != Decimal("100.00"):
        raise ValueError("ingredient percentages do not sum to 100.00")
    return text


def write_entry(path: str = OUTPUT_PATH, text: str = ENTRY) -> str:
    """Validate, write, and read back the entry; return what was read."""
    validate_entry(text)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    validate_entry(written)
    if written != text:
        raise ValueError("readback does not match the entry that was written")
    return written


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
