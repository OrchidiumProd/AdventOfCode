from pathlib import Path

from adventofcode.y2026.day04 import part1, part2

EXAMPLE = (Path(__file__).parent / "day04_example.txt").read_text()


def test_part1():
    assert part1(EXAMPLE.split("\n\n")[0]) == 16


def test_part2():
    assert part2(EXAMPLE.split("\n\n")[1]) == 16
