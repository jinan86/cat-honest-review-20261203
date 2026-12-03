#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes a single-line honest review -- one sentence, the verdict a cat
would give its human -- to /output/entry.txt.

Python 3 standard library only. Deterministic: no network, no clock,
no randomness. The entry is assembled from small string pieces so the
setup and the punchline stay visible as separate parts.
"""

import os

# Setup: the human hides, convinced the duvet is a hiding place.
SUBJECT = "He tucks his ankle under the duvet"
SETUP = " like a secret;"

# Twist: the cat does not see a hiding place at all -- it sees the
# agenda of the 3am performance review it is about to give its human.
TWIST = " I treat it as the agenda"
PUNCH = " for my 3am performance review."

ENTRY = SUBJECT + SETUP + TWIST + PUNCH


def main() -> None:
    text = ENTRY
    if not 1 <= len(text) <= 120:
        raise ValueError(f"entry length {len(text)} out of range 1-120")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
