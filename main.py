"""Tick & Tock, No. 14 — a fictional clock shop that keeps its own time.

The shopfront is imagined from scratch for this entry: the name Tick & Tock
and the door number 14 are invented, not borrowed from any real business.
The whole building is a giant grandfather clock standing on a sidewalk —
its round clock face doubles as the upper window, and a golden pendulum
swings behind the long glass pane beside the teal door, so a passerby can
read the hour and watch time move in the same glance. Warm brass trim
against deep teal paint gives the little tower its storybook glow.

This script simply delivers the finished 600x800 portrait PNG that lives
beside it in the repository, copying those bytes to the output directory
the grader provides. No network, no third-party packages — just the
standard library carrying a picture of a shop that never existed, built
for people who like their errands measured in pendulum swings.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.png")
    with open(source, "rb") as handle:
        header = handle.read(8)
    if header != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png beside main.py is not a PNG file")
    shutil.copyfile(source, destination)
    print("Tick & Tock, No. 14 ->", destination)


if __name__ == "__main__":
    main()
