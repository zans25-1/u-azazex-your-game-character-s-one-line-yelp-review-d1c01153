#!/usr/bin/env python3
"""Your Game Character's One-Line Yelp Review of How You Play.

Writes one Yelp-style line (<=199 chars) to /output/entry.txt:
the character reviewing the player who save-scums dialogue.
"""

import os

MAX_LEN = 199

LINE = (
    "\u2605\u2605\u2606\u2606\u2606 He reloads every conversation three times "
    "until the NPCs like him, then calls it charisma. Sir, that's not "
    "charisma \u2014 that's save-scumming with witnesses."
)


def main() -> None:
    if not 1 <= len(LINE) <= MAX_LEN:
        raise SystemExit(f"line is {len(LINE)} characters, must be 1-{MAX_LEN}")
    if LINE != LINE.strip() or "\n" in LINE:
        raise SystemExit("line must be a single line with no surrounding space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
