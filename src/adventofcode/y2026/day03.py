from itertools import product


def isSquare(i, j, vx, vy, ps) -> bool:
    res = True
    for x, y in corners(i, j, vx, vy):
        res = res and (x, y) in ps
        if not res:
            break
    return res


def corners(i, j, vx, vy):
    return [(i + vy, j - vx), (i + vx + vy, j + vy - vx)]


def points(data: str):
    grid = data.splitlines()
    cornerSet = set()
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] == "#":
                cornerSet.add((i, j))
    return cornerSet


def part1(data: str) -> int:
    total = 0
    ps = points(data)
    for i, j in ps:
        for m, n in ps:
            if j == n and m > i and isSquare(i, j, m - i, 0, ps):
                total += 1
    return total


def part2(data: str) -> int:
    total = 0
    ps = points(data)
    segments = product(ps, ps)
    for (i, j), (m, n) in segments:
        vx, vy = m - i, n - j
        if vx > 0 and vy >= 0 and isSquare(i, j, vx, vy, ps):
            total += 1
    return total
