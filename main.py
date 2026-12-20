#!/usr/bin/env python3
"""What the Fridge Grumbles at 2 AM — make.fun entry.

Writes one refrigerator complaint (a single line, at most 139
characters) to /output/entry.txt for the judge. For local testing,
set MAKEFUN_OUTPUT_DIR to redirect the output directory.
"""

import os
import sys
from pathlib import Path

LINE = (
    "2 AM: I froze your engagement ring in an ice cube for a week, "
    "and you just served it to your mother-in-law in lemonade."
)

MAX_CHARS = 139


def check(line: str) -> None:
    """Fail closed unless the line satisfies the bounty gate."""
    if not line.strip():
        raise ValueError("entry line is empty or whitespace only")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing space")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters; gate allows 1-{MAX_CHARS}"
        )
    line.encode("utf-8")  # must be valid UTF-8 text


def main() -> int:
    check(LINE)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE, encoding="utf-8")

    # Round-trip check: what landed on disk is exactly the line,
    # still inside the gate.
    written = entry_path.read_text(encoding="utf-8")
    if written != LINE:
        raise ValueError("round-trip mismatch: file content differs from LINE")
    check(written)

    print(f"wrote {len(LINE)} characters to {entry_path}")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
