#!/usr/bin/env python3
"""Entry for make.fun: The Funniest One-Line Excuse for Wearing Pajamas All Day.

Writes exactly one line (1-200 characters, no newline) to entry.txt in the
output directory: $MAKEFUN_OUTPUT_DIR if set, else /output if it exists,
else ./output.
"""

import os
import sys

LINE = (
    "The delivery guy already saw me in these pajamas at 9 a.m., "
    "and if I change before his second drop-off at six, "
    "he'll think I dressed up for him."
)


def output_dir() -> str:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def main() -> int:
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must not contain a newline"

    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
