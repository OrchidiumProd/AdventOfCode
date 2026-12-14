from pathlib import Path

import pytest

from adventofcode.y2026.day02 import part1, part2

EXAMPLE = (Path(__file__).parent / "day02_example.txt").read_text()

@pytest.mark.parametrize("line, expected", [(0,11),(1,30),(2,35)])
def test_part1(line, expected):
    assert part1(EXAMPLE.splitlines()[line]) == expected


def test_part2():
    lines = EXAMPLE.split("\n")
    assert part2(lines[3]) == 32
    assert part2(lines[4]) == 33
    assert part2(lines[5]) == 55
    assert part2(lines[6]) == 103
