from collections import Counter

CYCLE = "roygbv"
CHECKPOINTS = {c: i for i, c in enumerate(CYCLE)}
ORDER = "r" + CYCLE[:0:-1]


def dist(a: str, b: str) -> int:
    if a == b:
        return len(CYCLE)
    return (CHECKPOINTS[b] - CHECKPOINTS[a]) % len(CYCLE)


def rearrange(data: str) -> str:
    occ = Counter(data)
    return "".join(c * occ[c] for c in ORDER)


def part1(data: str) -> int:
    total = 0
    last = "r"
    for c in data:
        total += dist(last, c)
        last = c
    return total


def part2(data: str) -> int:
    return part1(rearrange(data))
