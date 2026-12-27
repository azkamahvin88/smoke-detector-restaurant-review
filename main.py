#!/usr/bin/env python3
"""Smoke Detector Restaurant Review — one line, from the ceiling.

Writes the entry line to /output/entry.txt (the make.fun program/v1
contract). If /output is not writable (local test runs), falls back to
./output/entry.txt so the same line can be verified anywhere.
"""

from pathlib import Path

LINE = (
    "BEEP BEEP BEEP — one star: he waved a towel at me like I was the "
    "problem, threw open every window, and called the cremated garlic "
    "bread 'extra crispy.'"
)


def write_entry() -> Path:
    for base in (Path("/output"), Path("output")):
        try:
            base.mkdir(parents=True, exist_ok=True)
            target = base / "entry.txt"
            target.write_text(LINE + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("no writable output directory")


def main() -> None:
    assert 1 <= len(LINE) <= 180, "entry must be 1-180 characters"
    assert "\n" not in LINE, "entry must be a single line"
    path = write_entry()
    print(f"wrote {len(LINE)} chars to {path}")
    print(LINE)


if __name__ == "__main__":
    main()
