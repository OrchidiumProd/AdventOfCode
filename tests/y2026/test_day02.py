from pathlib import Path

from adventofcode.y2026.day02 import part1, part2

EXAMPLE = (Path(__file__).parent / "day02_example.txt").read_text()


def test_part1():
    lines = EXAMPLE.splitlines()
    assert part1(lines[0]) == 11
    assert part1(lines[1]) == 30
    assert part1(lines[2]) == 35


def test_part2():
    lines = EXAMPLE.splitlines()
    assert part2(lines[3]) == 32
    assert part2(lines[4]) == 33
    assert part2(lines[5]) == 55
    assert part2(lines[6]) == 103
