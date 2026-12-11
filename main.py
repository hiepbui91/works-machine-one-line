#!/usr/bin/env python3
"""Write the one-line excuse for the make.fun bounty to entry.txt."""

import os
from pathlib import Path

LINE = (
    "It works on my machine \u2014 mine still runs the 2:47 a.m. hotfix I "
    "hand-edited into node_modules and never committed, and you're "
    "screen-sharing prod right now."
)


def output_path() -> Path:
    base = os.environ.get("MAKEFUN_OUTPUT_DIR")
    directory = Path(base) if base else Path("output")
    return directory / "entry.txt"


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")


def main() -> None:
    validate(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
