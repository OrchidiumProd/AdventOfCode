from pathlib import Path

import pytest

from adventofcode.y2026.day03 import part1, part2

EXAMPLE = (Path(__file__).parent / "day03_example.txt").read_text()


@pytest.mark.parametrize(
    "bloc, expected",
    [(0, 1), (1, 1), (2, 1), (3, 1), (4, 2), (5, 2), (6, 2), (7, 2), (8, 5), (9, 30)],
)
def test_part1(bloc, expected):
    assert part1(EXAMPLE.split("\n\n")[bloc]) == expected


@pytest.mark.parametrize(
    "bloc, expected",
    [(10, 1), (11, 1), (12, 1), (13, 1), (14, 6), (15, 6), (16, 5), (17, 196)],
)
def test_part2(bloc, expected):
    assert part2(EXAMPLE.split("\n\n")[bloc]) == expected
