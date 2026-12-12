#!/usr/bin/env python3
"""One-line excuse entry.

The joke I want is not "computers are mysterious" -- everyone has heard
that one while production burned. The confession has to name the two
places the working version was hiding, because that is the part every
developer recognises in their stomach: the code that never got
committed, and the secret that only ever lived in one shell.

So the line is built from its beats below, checked against the
competition gate (one line, 1 to 200 characters), and only then
written out. If I ever edit a beat into something too long, the
program refuses instead of quietly shipping an invalid entry.
"""

import os
import sys

# The three beats, in the order a real excuse comes out of your mouth:
# first the claim, then the two reasons it was only ever true locally,
# then the witness who made the discovery unforgettable.
CLAIM = "It works on my machine"
HIDING_PLACES = (
    "because the fix lives in an uncommitted file",
    "the API key lives only in my shell history",
)
# A vague "this morning" lets the reader off the hook; 9:04 puts them
# in the room, four minutes into a demo that was going so well.
WITNESS = "and our CEO watched me learn both at 9:04"

MAX_CHARACTERS = 200
OUTPUT_PATH = "/output/entry.txt"


def build_line() -> str:
    """Assemble the excuse as a single line with a dash after the claim."""
    reasons = ", ".join(HIDING_PLACES)
    return f"{CLAIM} — {reasons}, {WITNESS}."


def check_line(line: str) -> None:
    """Fail loudly if the line would not pass the sealed gate."""
    if not line.strip():
        raise ValueError("the excuse is empty, which is a new low")
    if "\n" in line or "\r" in line:
        raise ValueError("one line means one line, no smuggled paragraphs")
    if len(line) > MAX_CHARACTERS:
        raise ValueError(
            f"excuse is {len(line)} characters; the limit is {MAX_CHARACTERS}"
        )


def main() -> int:
    line = build_line()
    check_line(line)

    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")

    print(line)
    print(f"({len(line)} characters, written to {OUTPUT_PATH})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
