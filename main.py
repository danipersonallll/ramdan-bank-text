#!/usr/bin/env python3
"""2 A.M. Bank Text: One Liner.

Writes the entry text to entry.txt in the output directory.

The joke: a specific impulse buy, a painfully exact balance, and an
account whose voice stays deadpan bank-formal while judging you.
"""

import os
from pathlib import Path

TEXT = '2:07 AM: You bought a $189 karaoke machine. Balance: $11.42. I have seen things, but a duet with your overdraft is new. — Your Account'

MAX_CHARS = 179


def check(text: str) -> str:
    """Hold the text to the contest gate before writing anything."""
    text = text.strip()
    if not text:
        raise ValueError("text must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"text too long: {len(text)} > {MAX_CHARS} chars")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("text must be a single line, no tabs")
    return text


def main() -> None:
    text = check(TEXT)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
