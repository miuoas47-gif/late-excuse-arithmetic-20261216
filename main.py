#!/usr/bin/env python3
"""Write one technically true excuse for being late to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late — I allowed ten minutes for a twenty-minute trip, "
    "and arithmetic declined to negotiate."
)


def main() -> int:
    # The gate takes one line of 1-180 characters; refuse to write anything else.
    assert 1 <= len(LINE) <= 180 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
