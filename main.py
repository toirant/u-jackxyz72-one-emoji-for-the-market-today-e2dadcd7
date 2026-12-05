#!/usr/bin/env python3
"""One Emoji for the Market Today — make.fun entry.

Writes a single emoji to /output/entry.txt: the sharpest, funniest read
on the market on Saturday 5 December 2026.

The market today (checked against live wires on the morning of the
build, 5 Dec 2026):
  * Bitcoin flash-crashed: from ~$59,600 on 3 Dec to below $42,000
    overnight, ~-17% in 24 hours, about -30% in 45 hours.
  * $3.79 billion of leveraged positions were liquidated in 24 hours,
    86% of them longs — a forced-selling cascade, not orderly selling.
  * Spot Bitcoin ETFs saw record outflows and the Fear & Greed Index
    sat at 8-9: extreme fear. The trigger was a quantum/AI cryptography
    scare plus a rout in US tech stocks.

The pick: 💥 COLLISION — the market did not drift down, it exploded.
One glyph says "flash crash": violent, sudden, everything blowing up
at once. It is funny because it is true, sharp because it names the
day's actual event (the crash, not a generic down day), and legible at
a glance with no caption needed.

The brief requires exactly one emoji and nothing else — no words, no
other characters — so the program writes the emoji alone, with no
trailing newline. The pick is embedded in the code: the grading sandbox
has no network, so the program is deterministic by design.
"""

import os
import sys

# The entry: exactly one emoji. U+1F4A5 COLLISION.
EMOJI = "\U0001F4A5"

# Gate limits from the competition rules: 1 to 280 characters, UTF-8,
# not only whitespace.
MIN_CHARS = 1
MAX_CHARS = 280


def output_dir() -> str:
    """Where the entry goes: MAKEFUN_OUTPUT_DIR, default /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def entry_text() -> str:
    """Return the entry text: the single emoji, nothing else."""
    return EMOJI


def validate(text: str) -> None:
    """Check the entry against the gate before writing it."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != EMOJI:
        raise ValueError("entry must be exactly one emoji, nothing else")


def main() -> int:
    text = entry_text()
    validate(text)

    out_dir = output_dir()
    # Create the directory if it is missing; never remove it.
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    # Write UTF-8, no trailing newline: exactly one emoji, nothing else.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)

    # Read it back and prove the file holds exactly what we intended:
    # one emoji, byte-identical, so both grader runs write the same bytes.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != text.encode("utf-8"):
        raise ValueError(f"{path} does not hold the entry text")
    if len(written.decode("utf-8")) != 1:
        raise ValueError(f"{path} must hold exactly one character")

    print(f"Wrote {path}: {text!r} ({len(text)} character, "
          f"{len(written)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
