#!/usr/bin/env python3
"""One-line excuse for wearing pajamas all day.

Writes exactly one line (1-200 chars, UTF-8) to /output/entry.txt.
An optional argv[1] overrides the output path for local testing.
Pure Python standard library.
"""
import os
import sys

LINE = (
    "I only meant to wear them until nine, but my pajamas auto-renewed "
    "at 9:01, and canceling requires pants \u2014 a clear conflict of interest."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
