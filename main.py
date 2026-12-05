#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes one funny one-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt). Standard library only.
"""

import os

EXCUSE = (
    "I read your three paragraphs out loud to my cat, we both agreed, "
    "and 'k' was the minutes of that meeting."
)


def main():
    # Gate self-check: the sealed scorer requires 1-280 chars, one line.
    assert 1 <= len(EXCUSE) <= 280, "excuse out of length bounds"
    assert "\n" not in EXCUSE, "excuse must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
