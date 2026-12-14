from pathlib import Path

import pytest

from adventofcode.y2026.day02 import part1, part2

EXAMPLE = (Path(__file__).parent / "day02_example.txt").read_text()


@pytest.mark.parametrize("line, expected", [(0, 11), (1, 30), (2, 35)])
def test_part1(line, expected):
    assert part1(EXAMPLE.splitlines()[line]) == expected


@pytest.mark.parametrize("line, expected", [(3, 32), (4, 33), (5, 55), (6, 103)])
def test_part2(line, expected):
    assert part2(EXAMPLE.splitlines()[line]) == expected
