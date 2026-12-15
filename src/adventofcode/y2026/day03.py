from itertools import product


def isSquare(i, j, vx, vy, ps) -> bool:
    res = True
    for x, y in corners(i, j, vx, vy):
        res = res and (x, y) in ps
        if not res:
            break
    return res


def corners(i, j, vx, vy):
    (wx, wy) = perp(vx, vy)
    return [(i + wx, j + wy), (i + vx + wx, j + vy + wy)]


def perp(vx, vy):
    return (vy, -vx)


def points(data: str):
    grid = data.splitlines()
    cornerSet = set()
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] == "#":
                cornerSet.add((i, j))
    return cornerSet


def goodVrot(vx, vy):
    return vx > 0 and vy >= 0


def goodV(vx, vy):
    return vx > 0 and vy == 0


def part1(data: str) -> int:
    total = 0
    ps = points(data)
    segments = product(ps, ps)
    for (i, j), (m, n) in segments:
        if goodV(m - i, n - j) and isSquare(i, j, m - i, n - j, ps):
            total += 1
    return total


def part2(data: str) -> int:
    total = 0
    ps = points(data)
    segments = product(ps, ps)
    for (i, j), (m, n) in segments:
        if goodVrot(m - i, n - j) and isSquare(i, j, m - i, n - j, ps):
            total += 1
    return total
