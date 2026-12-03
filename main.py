#!/usr/bin/env python3
"""Write the laptop's one-percent excuse to /output/entry.txt."""

import os

LINE = (
    "I'm dying at 1% the way I lived: crumbs in my keyboard, "
    "fan screaming, completely unthanked."
)


def validate(line: str) -> str:
    """Return *line* unchanged, or raise if it would fail the gate."""
    if not 1 <= len(line) <= 200:
        raise ValueError("line must be 1-200 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("line must not contain control characters")
    line.encode("utf-8")  # fail early if it cannot be written as UTF-8
    return line


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
