#!/usr/bin/env python3
"""Writes a one-line review of my own life in 2026 to /output/entry.txt."""
import os

TEXT = (
    "Two stars: our hero spends 2026 deleting 4,000 screenshots "
    "to dodge a $2.99 storage bill, then bins the one photo "
    "he actually wanted."
)


def main():
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print("wrote %s (%d chars)" % (path, len(TEXT)))


if __name__ == "__main__":
    main()
