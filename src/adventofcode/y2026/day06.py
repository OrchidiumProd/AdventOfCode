from collections import defaultdict, deque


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
    A = first_corner(graph)
    distsA = bfs(graph, {A})
    n = (max(distsA.values()) + 2) / 2
    B = [v for v in graph if len(graph[v]) == 2 and distsA[v] == n - 1][0]
    coords[A] = (0, 0)
    coords[B] = (n - 1, 0)
    distsB = bfs(graph, {B})
    for u in graph:
        y = (distsB[u] + distsA[u] - n + 1) / 2
        x = distsA[u] - y
        coords[u] = (int(x), int(y))
    return coords


def bfs(graph, sources):
    queue = deque(sources)
    dists = {u: 0 for u in sources}
    while queue:
        u = queue.popleft()
        for v in graph[u]:
            if v not in dists:
                queue.append(v)
                dists[v] = dists[u] + 1
    return dists


def part1(data: str) -> int:
    graph = read_graph(data.split("\n\n")[0])
    border = {u for u in graph if len(graph[u]) < 4}
    dists = bfs(graph, border)
    mx = max(dists.values())
    return [k for k in dists if dists[k] == mx][0]


def part2(data: str) -> str:
    [data, obj] = data.split("\n\n")
    infos = read_info(obj)
    graph = read_graph(data)
    coords = blueprint(graph)
    print(coords)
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
