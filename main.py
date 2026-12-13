#!/usr/bin/env python3
"""Write a one-line bathroom-mirror note to /output/entry.txt."""

import os

LINE = "Yes, that's your hair. No, we're not discussing it. You're loved anyway — go get 'em."


def main():
    # Gate: UTF-8 text, 1-140 characters, not only whitespace, single line.
    assert LINE.strip(), "entry must not be only whitespace"
    assert 1 <= len(LINE) <= 140, f"entry must be 1-140 characters, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
