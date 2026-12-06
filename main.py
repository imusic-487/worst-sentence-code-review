#!/usr/bin/env python3
"""The Worst Sentence in a Code Review.

Writes a single line -- the worst sentence someone could hear in a
code review -- to /output/entry.txt.

Self-contained: no network, no environment secrets, no files read
from outside this repository. The entry is a constant in this file.
"""

import os

ENTRY = (
    "You fixed the failing test by deleting it, then renamed the PR "
    "'cleanup' and asked for a review."
)

# Absolute output path required by the competition. Overridable only
# for local testing; the grader runs with the default.
OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt")


def validate_entry(text: str) -> None:
    """Fail loudly instead of writing an entry the gate would refuse."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > 280:
        raise ValueError(f"entry is {len(text)} chars, over the 280 limit")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")


def main() -> None:
    validate_entry(ENTRY)
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
