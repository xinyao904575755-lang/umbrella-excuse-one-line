#!/usr/bin/env python3
"""Your Umbrella Broke in the Rain: One Sentence, Its Funniest Excuse
(make.fun entry).

Writes a single-sentence excuse from the umbrella itself to
/output/entry.txt, UTF-8, 1-200 characters, not only whitespace.
"""

import os
import sys

LINE = (
    "I didn't break, I retired: that gust caught me from below just as "
    "you hopped the puddle in your good shoes, and after a hundred "
    "drizzles I'd earned my pension."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    if "\n" in LINE or "\r" in LINE:
        print("line must be a single line", file=sys.stderr)
        return 1
    if not (1 <= len(LINE) <= 200):
        print(f"line is {len(LINE)} characters, must be 1-200", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("line must not be only whitespace", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
