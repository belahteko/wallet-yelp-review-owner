"""Entry program for the wallet Yelp-review bounty.

The judged text is a single line: a tired wallet's Yelp-style review
of its owner. Running this file stores that line where the grader
expects it.
"""

import os

LINE = (
    "★★☆☆☆ Would not be carried again: he taps me for gas-station "
    "energy drinks all week, ignores my low-balance sighs, then still "
    "acts shocked when rent bounces off my empty lining."
)

TARGET = "/output/entry.txt"
# Local runs without a writable /output land beside the program instead.
FALLBACK = "entry.txt"


def validate(line: str) -> None:
    """Enforce the bounty gate before anything is written.

    The entry must be exactly one line of 1-199 characters and must
    contain real text, not only whitespace. Raising here keeps a bad
    edit from silently producing an entry the grader would reject.
    """
    if not 1 <= len(line) <= 199:
        raise SystemExit("entry line is outside the 1-199 character gate")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line without newlines")
    if not line.strip():
        raise SystemExit("entry line must not be only whitespace")


def save(text: str) -> str:
    """Persist *text*, preferring the grader directory."""
    folder = os.path.dirname(TARGET)
    try:
        os.makedirs(folder, exist_ok=True)
        with open(TARGET, "w", encoding="utf-8") as handle:
            handle.write(text)
        return TARGET
    except OSError:
        with open(FALLBACK, "w", encoding="utf-8") as handle:
            handle.write(text)
        return FALLBACK


if __name__ == "__main__":
    validate(LINE)
    save(LINE)
