#!/usr/bin/env python3
"""Toddler's one-line negotiation: one line, at most 120 characters.

The toddler negotiates all three battlegrounds at once -- vegetables,
one more story, and bedtime -- with a child's bargaining logic: a precise
pea count, a story as payment, and a bedtime loophole outsourced to a
teddy whose eyes the toddler controls the reading of. Spoken rhythm,
no adult baby talk, one sentence.
"""

import os

ENTRY = (
    "Deal: three peas only, one more story, and I sleep when Teddy closes "
    "his eyes, because he is VERY awake right now."
)

MAX_CHARS = 120  # gate: UTF-8 text of 1 to 120 characters, not only whitespace


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, limit {MAX_CHARS}"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)

    with open("/output/entry.txt", encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY, "read-back does not match the entry text"
    assert "\n" not in written, "written entry must stay one line"
    assert 1 <= len(written) <= MAX_CHARS, f"gate: {len(written)} chars, limit {MAX_CHARS}"

    print(f"Wrote /output/entry.txt ({len(written)}/{MAX_CHARS} chars): {written}")


if __name__ == "__main__":
    main()
