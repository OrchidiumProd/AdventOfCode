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
                print(v, " : ", graph[v])
            else:
                graph[v] = {u}
    return graph


def read_info(obj: str) -> list:
    lines = obj.splitlines()
    x1,y1 = (int(x) for x in lines[0].split(","))
    x2,y2 = (int(x) for x in lines[1].split(","))
    x3,y3 = (int(x) for x in lines[2].split(","))
    i = int(lines[3])
    return([x1,y1,x2,y2,x3,y3,i])


def remove(graph: dict, u: int) -> None:
    graph.pop(u)
    for v in graph.keys():
        if u in graph[v]:
            graph[v].remove(u)


def part1(data: str) -> int:
    graph = read_graph(data)
    print(graph)
    while len(graph) > 1:
        toDel = set()
        for u in graph.keys():
            if len(graph[u]) < 4:
                toDel.add(u)
        for d in toDel:
            remove(graph, d)
    return [x for x in graph.keys()][0]

def blueprint(graph):
    coords = {}
    
    return coords
    
def offset(coords, offx, offy):
    for u in coords:
        coords[u][0] += offx
        coords[u][1] += offy
        
def flip(coords, xm, ym):
    for u in coords:
        x,y = coords[u]
        coords[u] = [xm-x,ym-y]

def turn(coords, xm, ym):
    for u in coords:
        x,y = coords[u]
        coords[u] = [(y-ym)+xm,(xm-x)+ym]
    

def part2(data: str, obj: str) -> int:

    return 0
