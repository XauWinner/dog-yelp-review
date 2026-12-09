#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review.

Writes one line — the Yelp review a dog would write about the squirrel
that stole its sticks — to /output/entry.txt. Deterministic: the same
line every run.

The line (120 characters, 120 bytes, one line, no trailing newline):
    One star: the squirrel stole all three of my sticks, buried them in
    the neighbor's yard, and mailed me a thank-you note.
"""

import os
import sys

ENTRY = (
    "One star: the squirrel stole all three of my sticks, buried them "
    "in the neighbor's yard, and mailed me a thank-you note."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(text):
    """Enforce the sealed gate: 1-200 UTF-8 chars, one line, not blank."""
    if not isinstance(text, str):
        raise SystemExit("guard: entry is not text")
    if "\n" in text or "\r" in text:
        raise SystemExit("guard: entry must be a single line")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        raise SystemExit(
            "guard: entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise SystemExit("guard: entry must not be only whitespace")
    return text


def main():
    line = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR", "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # Round-trip check: what landed on disk must still pass the gate,
    # byte for byte — a write that silently changed the text (newline
    # translation, encoding fallback) must fail loudly here, not at grade.
    with open(path, "r", encoding="utf-8", newline="") as f:
        on_disk = f.read()
    if on_disk != line:
        raise SystemExit("guard: entry on disk differs from entry in memory")
    validate(on_disk)
    return 0


if __name__ == "__main__":
    sys.exit(main())
