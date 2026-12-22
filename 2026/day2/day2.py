"""
Module for 2026's day 2 of advent of code.

Copyright (C) 2026 Loïc Baccigalupi
"""

from collections import Counter
from functools import reduce
from pathlib import Path

EXAMPLE_PATH = Path("example.txt")
INPUT_PATH = Path("input.txt")

PATTERN = "roygbv"


def total_distance(text: str) -> int:
    cur_pos = 0
    total_move = 0

    for next_c in text:
        if next_c not in PATTERN:
            continue

        next_c_i = PATTERN.index(next_c)

        if next_c_i <= cur_pos:
            total_move += (next_c_i + len(PATTERN)) - cur_pos
        else:
            total_move += (next_c_i - cur_pos) % len(PATTERN)

        cur_pos = next_c_i

    return total_move


def part1() -> None:
    text = INPUT_PATH.read_text(encoding="utf-8")
    total_move = total_distance(text)

    print(total_move)


def part2() -> None:
    text = INPUT_PATH.read_text(encoding="utf-8")

    sorting_order = "rvbgyo"

    chars = [c for c in text if c in PATTERN]
    sorted_chars = sorted(chars, key=sorting_order.index)

    total_move = total_distance("".join(sorted_chars))
    print(total_move)


if __name__ == "__main__":
    part1()
    part2()
