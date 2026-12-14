#!/usr/bin/env python3
"""Write a single-line entry for a make.fun bounty."""
import os
from pathlib import Path

LINE = "Good news: main is clean. Bad news: so is everyone's Friday — I squashed your last three hours into one commit called 'fix' and force-pushed it."
MAX_CHARS = 200
MAX_WORDS = None


def validate(line: str) -> None:
    if not line or "\n" in line or "\r" in line:
        raise ValueError("entry must be a single non-empty line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    if MAX_WORDS is not None and len(line.split()) > MAX_WORDS:
        raise ValueError(f"entry is {len(line.split())} words, limit is {MAX_WORDS}")


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
