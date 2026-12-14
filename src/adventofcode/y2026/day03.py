def isSquare(i: int, j: int, di: int, dj: int, grid) -> bool:
    res = True
    for r, c in corners(i, j, di, dj):
        res = res and inGrid(r, c, grid) and grid[r][c] == "#"
        if not res:
            break
    return res


def corners(i: int, j: int, di: int, dj: int):
    return [(i + di, j + dj), (i + dj, j - di), (i + di + dj, j + dj - di)]


def inGrid(i, j, grid):
    return 0 <= i and i < len(grid) and 0 <= j and j < len(grid[0])


def part1(data: str) -> int:
    total = 0
    grid = data.splitlines()
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] != "#":
                continue
            for k in range(1, min(len(grid[i]) - j, len(grid) - i)):
                if isSquare(i, j, 0, k, grid):
                    total += 1
    return total


def part2(data: str) -> int:
    total = 0
    grid = data.splitlines()
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] != "#":
                continue
            for di in range(1, len(grid)):
                for dj in range(len(grid[i])):
                    if isSquare(i, j, di, dj, grid):
                        total += 1
    return total
