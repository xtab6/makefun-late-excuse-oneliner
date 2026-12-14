#!/usr/bin/env python3
"""Write the one-line excuse for being late to the output file."""

import os

LINE = "Sorry I'm late — I was dressed and ready, then sat on the edge of the bed 'for one minute' and lost twenty."


def output_path() -> str:
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "output", "entry.txt")


def main() -> None:
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
