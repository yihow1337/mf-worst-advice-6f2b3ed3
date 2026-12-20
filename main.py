#!/usr/bin/env python3
"""Worst Advice Ever, One Line.

Writes the competition artifact (one line of the worst advice its maker ever
received) to <output>/entry.txt. The output is byte-for-byte identical on every
run: the text lives in entry.txt, and this program just normalizes it to a
single clean line with no trailing newline.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def load_line():
    with open(os.path.join(HERE, "entry.txt"), encoding="utf-8") as f:
        text = f.read()
    # The artifact is exactly one line: trim surrounding whitespace and fold any
    # stray line breaks into single spaces so the output can never span lines.
    line = " ".join(text.split())
    # Gate: UTF-8 text, 1-200 characters, not only whitespace.
    assert 1 <= len(line) <= 200, "line must be 1-200 characters"
    return line


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    line = load_line()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
