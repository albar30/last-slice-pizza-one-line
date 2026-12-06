#!/usr/bin/env python3
"""Last Slice, One Line — make.fun entry.

Writes exactly one line to /output/entry.txt: the joke spoken by the
last slice of pizza left in the box that nobody took.

Entry (winner of a 5-candidate review; ranked #1 for the sharpest
double meaning — "tomorrow" from the same person who said
"one more episode"):
    The lid clicked shut and I heard someone say 'tomorrow'—bold
    words from a person who also said 'one more episode.'

Gate rules enforced here before writing:
  * UTF-8 text, exactly one line, 1-140 characters, not only whitespace.
The program re-reads the file after writing (round-trip check) and
fails loudly if anything differs.
"""

import os
import sys

ENTRY = "The lid clicked shut and I heard someone say 'tomorrow'\u2014bold words from a person who also said 'one more episode.'"

OUTPUT_PATH = "/output/entry.txt"
MIN_LEN = 1
MAX_LEN = 140


def validate(text: str) -> None:
    """Enforce the bounty gate on the entry text."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text) < MIN_LEN or len(text) > MAX_LEN:
        raise ValueError(
            f"entry must be {MIN_LEN}-{MAX_LEN} characters, got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")


def main() -> int:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    # Round-trip verification: read back and compare exactly.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != ENTRY:
        raise RuntimeError("round-trip mismatch: file differs from entry")
    validate(written)
    print(f"wrote {len(written)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
