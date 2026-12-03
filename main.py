#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes the cat's one-line verdict on its human to /output/entry.txt.

Python 3 standard library only. Deterministic: no network, no clock,
no randomness. The entry is built by joining short fragments so the
setup and the punchline remain separate, readable pieces.
"""

import os

FRAGMENTS = [
    # Setup: the human hides, convinced the duvet is a hiding place.
    "He tucks his ankle",
    " under the duvet",
    " like a secret;",
    # Twist: the cat does not see a hiding place at all -- it sees the
    # agenda of the 3am performance review it is about to give its human.
    " I treat it as the agenda",
    " for my 3am performance review.",
]

# Joined, the fragments read as one sentence of exactly 105 characters:
# "He tucks his ankle under the duvet like a secret; I treat it as the
# agenda for my 3am performance review."

ENTRY = "".join(FRAGMENTS)


def validate(text):
    """The competition wants exactly one line, 1-120 characters."""
    if not 1 <= len(text) <= 120:
        raise ValueError("entry length %d out of range 1-120" % len(text))
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
