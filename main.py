#!/usr/bin/env python3
"""The Cat's One-Line Resignation Letter - make.fun entry.

Writes one line (at most 25 words, 1-200 characters) to entry.txt
in $MAKEFUN_OUTPUT_DIR, falling back to /output, then ./output.
"""

import os

ENTRY = (
    "Dear management, I resign: the red dot remains at large, "
    "and you have stopped even pretending to help me catch it."
)

MAX_CHARS = 200
MAX_WORDS = 25


def output_dir():
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def main():
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, f"gate: {len(text)} chars, max {MAX_CHARS}"
    words = len(text.split())
    assert words <= MAX_WORDS, f"brief: {words} words, max {MAX_WORDS}"
    assert text.isascii(), "entry must be plain ASCII so bytes equal characters"

    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)
    print(
        f"wrote {path}: {len(text)} chars, "
        f"{len(text.encode('utf-8'))} bytes, {words} words"
    )


if __name__ == "__main__":
    main()
