#!/usr/bin/env python3
"""The Funniest Deadline Excuse — writes the winning line to /output/entry.txt.

The line is the entry itself: one excuse, at most 120 characters, that a
human would actually say out loud for missing a deadline.
"""

import os

LINE = "My cat sat on the keyboard and submitted a better draft than mine."


def main():
    # The gate requires 1-120 characters of non-whitespace UTF-8 text.
    if not (1 <= len(LINE) <= 120 and LINE.strip()):
        raise SystemExit("entry line fails the 1-120 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
