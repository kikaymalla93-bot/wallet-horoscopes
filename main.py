"""Wallet Horoscopes — one-line entry for next week.

Prints and saves a single funny horoscope-style prediction for a
crypto wallet's coming week to /output/entry.txt.

The bounty gate requires the output file to be UTF-8 text of 1 to 140
characters, not only white space, and a single line of at most 20
words: this module checks the entry against exactly those limits
before writing it, so a bad entry fails loudly here instead of
silently failing the gate on the grader. The entry line itself is
fixed — the horoscope is written once, and the program just delivers
it faithfully.
"""

import os

ENTRY = (
    "Next week, your wallet predicts a windfall: you find $0.43 of dust, "
    "lose $12 to gas, and call it destiny."
)


def validate_entry(text: str) -> str:
    """Check the entry against the bounty gate before writing it.

    The gate requires 1-140 UTF-8 characters, not only white space,
    and a single line of at most 20 words. Raises ValueError with a
    clear reason otherwise.
    """
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} characters, must be 1-140")
    if len(text.split()) > 20:
        raise ValueError(
            f"entry is {len(text.split())} words, must be at most 20"
        )
    text.encode("utf-8")  # fail loudly if the text is not valid UTF-8
    return text


def write_entry(entry: str) -> str:
    """Write the validated entry to /output/entry.txt (falling back to a
    local output/ directory) and return the path that was written."""
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(entry)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(entry)
    return path


def main() -> None:
    entry = validate_entry(ENTRY)
    path = write_entry(entry)
    print(entry)
    print(f"Wrote {len(entry)} characters to {path}")


if __name__ == "__main__":
    main()
