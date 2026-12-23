#!/usr/bin/env python3
"""Write the Empty Mug 3 PM one-line text entry."""

import os
from pathlib import Path

LINE = (
    "It's 3 PM, I'm bone-dry, and the desk plant got watered AGAIN. "
    "Refill me or I defect to the water bottle, leaving my sticky ring "
    "as my resignation letter."
)


def validate(line: str) -> None:
    if not line or "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one non-empty line")
    if len(line) > 160:
        raise ValueError(f"entry is {len(line)} characters; limit is 160")


def main() -> None:
    validate(LINE)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    temporary = output_dir / ".entry.txt.tmp"
    temporary.write_text(LINE + "\n", encoding="utf-8")
    temporary.replace(target)


if __name__ == "__main__":
    main()
