#!/usr/bin/env python3
"""The Cat's One-Line Resignation Letter - make.fun entry (v3).

Writes the single resignation line to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output), prints it, and asserts the contest gate:
one line, <=195 characters (gate is 200, keeping margin), <=25 words,
plain ASCII.
"""

import os
from pathlib import Path

ENTRY = (
    "Dear Jess, I resign: you tattooed my face on your arm, "
    "then asked the artist to make me look friendlier."
)


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) <= 195, f"entry too long: {len(ENTRY)} characters"
    assert len(ENTRY.split()) <= 25, f"too many words: {len(ENTRY.split())}"
    encoded = ENTRY.encode("ascii")  # raises if any non-ASCII sneaks in
    # The kit gate counts bytes as well as characters; keep >=5 margin on both.
    assert len(encoded) <= 195, f"entry too long: {len(encoded)} bytes"
    assert 200 - len(encoded) >= 5, "byte margin under the 200 gate is too thin"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="ascii")
    print(ENTRY)


if __name__ == "__main__":
    main()
