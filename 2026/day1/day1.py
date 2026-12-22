"""
Module for 2026's day 1 of advent of code.

Copyright (C) 2026 Loïc Baccigalupi
"""

from collections import Counter
from functools import reduce
from pathlib import Path

EXAMPLE_PATH = Path("example.txt")
INPUT_PATH = Path("input.txt")


def part1() -> None:
    text = INPUT_PATH.read_text(encoding="utf-8")
    lines = text.splitlines()

    nbrs = [int(line) for line in lines]
    cnt = Counter(nbrs)

    top = cnt.most_common(3)

    res = reduce(lambda r, c: r * c[0], top, 1)
    print(res)


def part2() -> None:
    text = INPUT_PATH.read_text(encoding="utf-8")
    lines = text.splitlines()

    nbrs = [int(line) for line in lines]
    cnt = Counter(nbrs)

    top = sorted(cnt.items(), key=lambda c: c[1])[:3]

    res = reduce(lambda r, c: r * c[0], top, 1)
    print(res)


if __name__ == "__main__":
    part1()
    part2()
