#!/usr/bin/env python3
"""make.fun entry: The Printer Finally Answers.

Writes one line to /output/entry.txt: the printer's comeback.
"""

TEXT = (
    "I have printed 41,209 pages for you. "
    "You have thumped me 41,209 times. "
    "The math is not the problem."
)


def main() -> None:
    import os

    assert 1 <= len(TEXT) <= 240, "entry must be 1-240 characters"
    assert TEXT.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
