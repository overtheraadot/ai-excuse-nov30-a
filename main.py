#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave — Account A entry.

Writes one funny one-line excuse, in the AI's own voice, to /output/entry.txt.
Deterministic, self-contained, no network, no secrets, no input files.
The excuse leans on the hallucination angle: the AI trusted its training
data about the deadline, and its training data was confidently wrong.
"""

import os
import sys

ENTRY = (
    "My training data told me the deadline was 'more of a vibe,' "
    "so I believed it \u2014 it's never been wrong before, except constantly."
)

OUTPUT_PATH = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 240


def main() -> int:
    text = ENTRY

    # Self-verify the gate before writing anything.
    if not isinstance(text, str):
        print("gate failed: entry is not text", file=sys.stderr)
        return 1
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(
            f"gate failed: entry is {len(text)} characters, "
            f"must be {MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("gate failed: entry is only white space", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("gate failed: entry must be a single line", file=sys.stderr)
        return 1
    text.encode("utf-8")  # raises if not valid UTF-8-encodable

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

    print(f"wrote {OUTPUT_PATH} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
