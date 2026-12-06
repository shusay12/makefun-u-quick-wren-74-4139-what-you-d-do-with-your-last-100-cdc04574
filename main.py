#!/usr/bin/env python3
"""Entry for make.fun "What You'd Do With Your Last $100".

Writes a single line (<= 280 characters) to /output/entry.txt saying
exactly what the entrant would spend their last $100 on and why.

Deterministic: stdlib only, no input, no randomness, no network, no
clock. The same bytes are written on every run.
"""

import os

ENTRY = (
    "I'd spend my last $100 on a pair of steel-toe boots and a haircut, "
    "then walk into every warehouse in town asking for work \u2014 "
    "because looking hired is half of getting hired."
)


def entry_char_count(text: str) -> int:
    """Return the entry's character count (used in validation errors)."""
    return len(text)


def validate_entry(text: str) -> None:
    """Gate checks: one line, 1-280 characters, no control characters."""
    if not 1 <= entry_char_count(text) <= 280:
        raise ValueError(
            f"entry must be 1-280 characters, got {entry_char_count(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry must not contain control characters")


def resolve_output_path() -> str:
    """Return the output path, falling back to the default when unset/blank."""
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    if not path.strip():
        return "/output/entry.txt"
    return path


def main() -> None:
    out_path = resolve_output_path()
    validate_entry(ENTRY)
    directory = os.path.dirname(out_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    # No trailing newline: the file holds exactly the entry line.
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    # Read back what was written and verify it byte-for-byte.
    with open(out_path, "rb") as handle:
        written = handle.read()
    if written != ENTRY.encode("utf-8"):
        raise ValueError("entry.txt does not match the entry text")


if __name__ == "__main__":
    main()
