from collections import Counter

checkpoints = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
order = ["r","v","b","g","y","o"]

def dist(a: str, b: str) -> int:
    if a == b:
        return 6
    return (checkpoints[b] - checkpoints[a]) % 6


def rearrange(data: str) -> str:
    res = []
    occ = Counter(data)
    for o in order:
        if o in occ:
            res.append(o*occ[o])
    return "".join(res)


def part1(data: str) -> int:
    total = 0
    last = "r"
    for c in data:
        total += dist(last, c)
        last = c
    return total


def part2(data: str) -> int:
    return part1(rearrange(data))
