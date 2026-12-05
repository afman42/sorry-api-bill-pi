#!/usr/bin/env python3
"""make.fun entry: "Sorry About the API Bill".

Writes one text (<= 20 words, 1..140 chars, single line) to $MAKEFUN_OUTPUT_DIR
(default /output)/entry.txt. Deterministic, stdlib only.
"""

import os
import sys

ENTRY_TEXT = (
    "Rate limit said wait. I heard: try now, again. I know about the bill. "
    "All logged, nothing deleted, standing by."
)


def self_check(text):
    assert text.strip(), "entry text is whitespace-only"
    assert 1 <= len(text) <= 140, f"length {len(text)} outside 1..140"
    assert len(text.split()) <= 20, f"word count {len(text.split())} > 20"
    assert "\n" not in text, "entry text contains a newline"


def main():
    text = ENTRY_TEXT
    self_check(text)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    data = text.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)

    # Verify what landed on disk round-trips as the exact UTF-8 single line.
    with open(path, "rb") as f:
        written = f.read().decode("utf-8")
    assert written == text, "file content differs from entry text"
    self_check(written)

    print(f"chars={len(text)} words={len(text.split())} bytes={len(data)}")
    print(text)


if __name__ == "__main__":
    main()
