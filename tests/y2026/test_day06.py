from pathlib import Path

from adventofcode.y2026.day06 import part1, part2

EXAMPLE = (Path(__file__).parent / "day06_example.txt").read_text()


def test_part1():
    assert part1(EXAMPLE.split("\n\n")[0]) == 6


def test_part2():
    assert part2(EXAMPLE.split("\n\n")[0], EXAMPLE.split("\n\n")[1]) == "12,22"
