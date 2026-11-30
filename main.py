#!/usr/bin/env python3
"""The Funniest Deadline Excuse entry for make.fun.

Writes one excuse (at most 120 characters) to <output>/entry.txt.
The line is fixed, so the program is fully deterministic: every run
writes the exact same bytes.

The chosen line (80 chars) won the in-session pairwise tournament
(candidates-v1.md) 9-0 against the other nine variants: a real excuse
(the work is gone, so the deadline was missed), a surprise twist
(autocorrect turned the whole document into a grocery list), concrete
details (laptop, autocorrect, grocery list), it sounds like something
a person would actually say out loud, and it is fresh wording -- no
dog, printer, traffic or dead-Wi-Fi cliche.
"""

import os
import sys

EXCUSE = "I finished it, then my laptop autocorrected the whole thing into a grocery list."

def validate(text: str) -> None:
    """Gate from RULES.txt: /output/entry.txt must be UTF-8 text of 1-120
    characters, not only whitespace, and a single line. Raises
    ValueError on any violation so a bad entry can never be written."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("excuse must not be empty or whitespace-only")
    if not 1 <= len(text) <= 120:
        raise ValueError(f"excuse is {len(text)} chars, gate is 1-120")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    if any(ord(ch) < 0x20 for ch in text):
        raise ValueError("excuse must not contain ASCII control characters")
    if text != text.strip():
        raise ValueError("excuse must not have leading/trailing whitespace")

def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = EXCUSE
    # Gate: 1-120 characters, not only whitespace, single line.
    try:
        validate(text)
    except ValueError as exc:
        print(f"error: excuse fails the 1-120 character gate: {exc}", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Self-check: read it back and fail hard if it is not exactly the excuse.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        print("error: entry.txt does not match the excuse", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} characters to {path}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
