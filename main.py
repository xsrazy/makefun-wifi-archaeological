#!/usr/bin/env python3
"""One word for today's Wi-Fi speed, plus a short note.

The entry format is a single word, a full stop, then a note of at
most eight words, with the whole line at most 180 characters.
This program writes that line, exactly and deterministically,
to /output/entry.txt with no trailing newline.
"""

import os
import stat

WORD = "Archaeological"
NOTE = "Video calls load one fossil at a time"

MAX_TOTAL_CHARS = 180
MAX_NOTE_WORDS = 8
OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def build_entry() -> str:
    """Assemble and validate the one-line entry."""
    entry = f"{WORD}. {NOTE}."
    assert " " not in WORD, "the opening must be a single word"
    assert len(NOTE.split()) <= MAX_NOTE_WORDS, "note is over eight words"
    assert len(entry) <= MAX_TOTAL_CHARS, "entry is over 180 characters"
    assert "\n" not in entry, "entry must be a single line"
    return entry


def write_entry(entry: str) -> None:
    """Write the entry bytes with fixed, readable permissions."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    os.chmod(OUTPUT_DIR, 0o755)
    data = entry.encode("utf-8")
    fd = os.open(OUTPUT_PATH, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, data)
    finally:
        os.close(fd)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


def main() -> None:
    entry = build_entry()
    write_entry(entry)
    print(entry)


if __name__ == "__main__":
    main()
