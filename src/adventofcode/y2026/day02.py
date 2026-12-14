from pathlib import Path
from queue import Queue

checkpoints = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}


def dist(a: str, b: str) -> int:
    if a == b:
        return 6
    return (checkpoints[b] - checkpoints[a]) % 6


def farthest(a: str, ava) -> str:
    dists = {}
    max = ava[0]
    for c in ava:
        if c == a:
            dists[c] = 6
        else:
            dists[c] = (checkpoints[c] - checkpoints[a]) % 6
        if dists[c] > dists[max]:
            max = c
    return max


def rearrange(data: str) -> str:
    res = ""
    occ = {}
    for c in data:
        if c in occ:
            occ[c] += 1
        else:
            occ[c] = 1

    ava = list(occ.keys())
    curr = "r"
    while sum(occ.values()) > 0:
        f = farthest(curr, ava)
        occ[f] -= 1
        res = res + f
        if occ[f] < 1:
            del occ[f]
        ava = list(occ.keys())
    return res


def part1(data: str) -> int:
    total = 0
    pos = 0
    last = "r"
    for c in data:
        total += dist(last, c)
        last = c
    return total


def part2(data: str) -> int:
    total = 0
    return part1(rearrange(data))


if __name__ == "__main__":
    ROOT = Path(__file__).resolve().parents[3]
    data = Path(ROOT / "inputs" / "2026" / "day02.txt").read_text()
    print(f"1st part: {part1(data)}")
    print(f"2nd part: {part2(data)}")
