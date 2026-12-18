#!/usr/bin/env python3
"""Write the cat's one-line resignation letter to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os
import stat
from pathlib import Path

LINE = (
    "Dear Rosa, I resign: you framed my paw print, "
    "sold three copies, and paid me in one (1) shrimp."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 200, f"entry is {len(LINE)} characters, limit is 200"
    assert len(LINE.split()) <= 25, f"entry is {len(LINE.split())} words, limit is 25"
    LINE.encode("ascii")  # raises if the entry is not plain ASCII

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(entry_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(LINE)


if __name__ == "__main__":
    main()
