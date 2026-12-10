import operator
from pathlib import Path
from typing import Callable


def count(data: str) -> dict:
    ids = {}
    lines = data.splitlines()

    for line in lines:
        nb = int(line)
        if nb in ids:
            ids[nb] += 1
        else:
            ids[nb] = 1

    return ids


def select(sent: int, comp: Callable[[int, int], bool], ids: dict) -> int:
    i1 = -1
    i2 = -1
    i3 = -1

    ids[-1] = sent

    for i in ids:
        if comp(ids[i1], ids[i]):
            i3 = i2
            i2 = i1
            i1 = i
        elif comp(ids[i2], ids[i]):
            i3 = i2
            i2 = i
        elif comp(ids[i3], ids[i]):
            i3 = i

    return i1 * i2 * i3


def part1(data: str) -> int:
    return select(0, operator.lt, count(data))


def part2(data: str) -> int:
    ids = count(data)
    return select(sum(ids.values()), operator.gt, ids)


if __name__ == "__main__":
    ROOT = Path(__file__).resolve().parents[3]
    data = Path(ROOT / "inputs" / "2026" / "day01.txt").read_text()
    print(f"1st part: {part1(data)}")
    print(f"2nd part: {part2(data)}")
