#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse.

Writes a single one-line excuse, spoken by the alarm clock itself,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
"""

import os

EXCUSE = "I rang at 7, but you sleep-mumbled 'five more minutes' \u2014 and I always obey my boss."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
