def read_graph(data: str) -> dict:
    graph = {}
    lines = data.splitlines()
    for line in lines:
        u = int(line.split("-")[0])
        vs = set([int(x) for x in line.split("-")[1].split(",")])
        if u in graph:
            graph[u] = graph[u] | vs
        else:
            graph[u] = vs
        for v in vs:
            if v in graph:
                graph[v].add(u)
            else:
                graph[v] = {u}
    return graph


def read_info(obj: str) -> list:
    lines = obj.splitlines()
    x1, y1 = (int(x) for x in lines[0].split(","))
    x2, y2 = (int(x) for x in lines[1].split(","))
    x3, y3 = (int(x) for x in lines[2].split(","))
    i = int(lines[3])
    return [x1, y1, x2, y2, x3, y3, i]


def remove(graph: dict, u: int) -> None:
    graph.pop(u)
    for v in graph.keys():
        if u in graph[v]:
            graph[v].remove(u)


def part1(data: str) -> int:
    graph = read_graph(data)
    while len(graph) > 1:
        toDel = set()
        for u in graph.keys():
            if len(graph[u]) < 4:
                toDel.add(u)
        for d in toDel:
            remove(graph, d)
    return [x for x in graph.keys()][0]


def neighboors(graph, placed):
    neigh = set()
    for p in placed:
        for v in graph[p]:
            if v not in placed:
                neigh.add(v)
    return neigh


def blueprint(graph):
    coords = {}
    originId = first_corner(graph)
    placed = set()
    coords[originId] = [0, 0]
    i = 0
    for v in graph[originId]:
        coords[v] = [i, (i + 1) % 2]
        i += 1
    while len(placed) != len(graph.keys()):
        prox = neighboors(graph, placed)
        for p in prox:
            placed.add(p)
            if len(graph[p] & placed) == 2:
                p1, p2 = graph[p] & placed
                coords[p] = [
                    max(coords[p1][0], coords[p2][0]),
                    max(coords[p1][1], coords[p2][1]),
                ]
            else:
                for p1 in graph[p] & placed:
                    if coords[p1][0] == 0:
                        coords[p] = [0, coords[p1][1] + 1]
                    else:
                        coords[p] = [coords[p1][0] + 1, 0]

    return coords


def first_corner(graph):
    for u in graph:
        if len(graph[u]) == 2:
            return u


def offset(coords, offx, offy):
    for u in coords:
        coords[u][0] += offx
        coords[u][1] += offy


def flip(coords, xm, ym):
    for u in coords:
        x, y = coords[u]
        coords[u] = [2 * xm - x, 2 * ym - y]


def turn(coords, xm, ym):
    for u in coords:
        x, y = coords[u]
        coords[u] = [(y - ym) + xm, (xm - x) + ym]


def part2(data: str, obj: str) -> str:
    infos = read_info(obj)
    graph = read_graph(data)
    coords = blueprint(graph)
    [xm, ym] = coords[part1(data)]
    for i in range(0, 3, 2):
        offset(coords, coords[1][0] - infos[i], coords[1][1] - infos[i + 1])
        for _ in range(2):
            for _ in range(4):
                if (
                    coords[1] == infos[:2]
                    and coords[2] == infos[2:4]
                    and coords[3] == infos[4:7]
                ):
                    return f"{coords[infos[7]][0]},{coords[infos[7]][1]}"
                turn(coords, xm, ym)
            flip(coords, xm, ym)
    return "fail"
