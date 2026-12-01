#!/usr/bin/env python3
"""Standup Alibi Sprint entry.

Writes one single-sentence excuse for missing the morning standup
meeting to <output dir>/entry.txt.
"""
import os

LINE = "Sorry I missed standup \u2014 the lift stalled between floors with a cellist who wouldn't let anyone out until he'd finished the Bach suite."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.umask(0o022)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
