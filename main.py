#!/usr/bin/env python3
"""Write one funny line to /output/entry.txt: the excuse a WiFi router
gives for dropping the connection at the worst possible moment.

The line is a single fixed string (140 characters), written
deterministically: the same bytes on every run.
"""

import os

LINE = (
    "I didn't drop you, I ghosted you on purpose \u2014 "
    "the microwave's been flirting with my 2.4 GHz band and "
    "I needed it to see what it was missing."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE
    if not text.strip():
        raise ValueError("line must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if len(text) > 140:
        raise ValueError("line exceeds 140 characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
