from collections import defaultdict
from collections import deque


def read_graph(data: str) -> dict:
    graph = defaultdict(set)
    lines = data.splitlines()
    for line in lines:
        origin, targets = line.split("-")
        u = int(origin)
        vs = {int(x) for x in targets.split(",")}
        graph[u] = graph[u] | vs
        for v in vs:
            graph[v].add(u)
    return graph


def read_info(obj: str) -> list:
    lines = obj.splitlines()
    res = []
    for i in range(3):
        res.append(tuple(int(x) for x in lines[i].split(",")))
    return res + [int(lines[3])]


def remove(graph: dict, u: int) -> None:
    graph.pop(u)
    for v in graph.keys():
        if u in graph[v]:
            graph[v].remove(u)


def neighboors(graph, placed):
    neigh = set()
    for p in placed:
        for v in graph[p]:
            if v not in placed:
                neigh.add(v)
    return neigh


def first_corner(graph):
    for u in graph:
        if len(graph[u]) == 2:
            return u


def offset(coords, off):
    for u in coords:
        x, y = coords[u]
        coords[u] = (x + off[0], y + off[1])


def flip(coords, ym):
    for u in coords:
        x, y = coords[u]
        coords[u] = (x, 2 * ym - y)


def turn(coords, p):
    xm, ym = p
    for u in coords:
        x, y = coords[u]
        coords[u] = ((y - ym) + xm, (xm - x) + ym)


def blueprint(graph):
    coords = {}
    originId = first_corner(graph)
    placed = {originId}
    coords[originId] = (0, 0)
    i = 0
    for v in graph[originId]:
        coords[v] = (i, (i + 1) % 2)
        placed.add(v)
        i += 1
    while len(placed) != len(graph.keys()):
        prox = neighboors(graph, placed)
        for p in prox:
            placed.add(p)
            if len(graph[p] & placed) == 2:
                p1, p2 = graph[p] & placed
                coords[p] = (
                    max(coords[p1][0], coords[p2][0]),
                    max(coords[p1][1], coords[p2][1]),
                )
            else:
                for p1 in graph[p] & placed:
                    if coords[p1][0] == 0:
                        coords[p] = (0, coords[p1][1] + 1)
                    else:
                        coords[p] = (coords[p1][0] + 1, 0)

    return coords


def part1(data: str) -> int:
    graph = read_graph(data.split("\n\n")[0])
    dists = {}
    queue = deque()
    for u in graph.keys():
        if len(graph[u]) < 4:
            queue.append(u)
            dists[u] = 0
    while queue:
        u = queue.popleft()
        for v in graph[u]:
            if v not in dists:
                queue.append(v)
                dists[v] = dists[u] + 1
    return [k for k in dists if dists[k] == max(dists.values())][0]


def part2(data: str) -> str:
    [data, obj] = data.split("\n\n")
    infos = read_info(obj)
    graph = read_graph(data)
    coords = blueprint(graph)
    offset(coords, (infos[0][0] - coords[1][0], infos[0][1] - coords[1][1]))
    for _ in range(2):
        for _ in range(4):
            if (
                coords[1] == infos[0]
                and coords[2] == infos[1]
                and coords[3] == infos[2]

            ):
                return f"{coords[infos[3]][0]},{coords[infos[3]][1]}"
            turn(coords, tuple(infos[0]))
        flip(coords, infos[0][1])
    return "fail"
