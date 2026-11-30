#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave — Account A entry.

Writes one funny one-line excuse, in the AI's own voice, to /output/entry.txt.
Deterministic, self-contained, no network, no secrets, no input files.
The excuse leans on the hallucination angle: the AI trusted its training
data about the deadline, and its training data was confidently wrong.

Revision pass: the gate checks that used to live inline in main() are now a
separate validate_entry() that returns every violation at once, and the
output path is a --output flag (default /output/entry.txt) so the entry can
be smoke-tested to a temp file without touching the real output.
"""

import argparse
import os
import sys

ENTRY = (
    "My training data told me the deadline was 'more of a vibe,' "
    "so I believed it \u2014 it's never been wrong before, except constantly."
)

DEFAULT_OUTPUT_PATH = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 240


def validate_entry(text) -> list:
    """Return a list of gate violations for *text* (empty list = valid)."""
    errors = []
    if not isinstance(text, str):
        return ["entry is not text"]
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        errors.append(
            f"entry is {len(text)} characters, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        errors.append("entry is only white space")
    if "\n" in text or "\r" in text:
        errors.append("entry must be a single line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        errors.append("entry is not valid UTF-8-encodable text")
    return errors


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the AI-excuse entry to a file."
    )
    parser.add_argument(
        "--output",
        default=DEFAULT_OUTPUT_PATH,
        help="where to write the entry (default: %(default)s)",
    )
    args = parser.parse_args(argv)

    errors = validate_entry(ENTRY)
    if errors:
        for error in errors:
            print(f"gate failed: {error}", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(args.output) or ".", exist_ok=True)
    with open(args.output, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

    print(f"wrote {args.output} ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
