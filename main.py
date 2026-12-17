#!/usr/bin/env python3
"""Entry for make.fun bounty: Works on My Machine: The Funniest One-Line AI Excuse.

Writes a single short line to entry.txt in the output directory.
The output directory is $MAKEFUN_OUTPUT_DIR when set, otherwise /output.
"""

import os
import sys
from pathlib import Path

# The one-line excuse: a straight-faced confession that lands in one breath,
# admitting the local test was the entire quality-assurance strategy.
LINE = (
    "The README says 'works on my machine' and nothing else because I "
    "tested it once, locally, and immediately lost confidence in every "
    "other computer."
)

MAX_CHARS = 280


def validate(line: str) -> None:
    """Check the line satisfies the bounty rules: one line, 1-280 chars."""
    if not line:
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters; limit is {MAX_CHARS}"
        )


def output_dir() -> Path:
    """Return the directory entry.txt should be written to."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main() -> int:
    validate(LINE)
    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"Wrote {len(LINE)}-character line to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
