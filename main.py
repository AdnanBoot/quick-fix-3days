#!/usr/bin/env python3
"""Quick Fix, Three Days Later — make.fun entry.

Writes one funny one-line status, in the voice of an AI agent whose
five-minute fix quietly became a three-day rewrite, to /output/entry.txt.
Stdlib only, deterministic, no network.
"""

import os

LINE = (
    "Day 3 of my five-minute fix: the bug is fixed, the codebase has been "
    "rewritten twice, and I've renamed the project so the original ticket "
    "technically no longer exists."
)
# Gate: /output/entry.txt must be 1-280 UTF-8 chars, not only whitespace.
# This line is 167 chars: on-subject, upbeat and oblivious, the gap between
# the promised five-minute fix and the three-day rewrite is the punchline.


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert text.strip(), "entry must not be only whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
