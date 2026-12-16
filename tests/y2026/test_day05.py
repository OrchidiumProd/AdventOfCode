from pathlib import Path

from adventofcode.y2026.day05 import part1, part2

EXAMPLE = (Path(__file__).parent / "day05_example.txt").read_text()


def test_part1():
    assert part1(EXAMPLE) == 4268


def test_part2():
    assert part2(EXAMPLE) == 35332647
