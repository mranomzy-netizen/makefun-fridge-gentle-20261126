#!/usr/bin/env python3
"""Write a one-line smart-fridge roast to /output/entry.txt."""

# A smart fridge that treats a snack like a security incident.
import os
from pathlib import Path

LINE = "My smart fridge files a complaint every time I open it: 'Emotional support yogurt was exposed for 11 seconds.'"

OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
