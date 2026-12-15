def cost(code: str) -> int:
    for k in range(1, len(code)):
        if lmotif(code, k):
            return k
    return len(code)


def lmotif(code, k) -> bool:
    for i in range(k):
        q = i
        c = code[q]
        while q < len(code):
            if c == "?" and code[q] != "?":
                c = code[q]
            if code[q] != c and code[q] != "?":
                return False
            q += k
    return True


def part1(data: str) -> int:
    total = 0
    for code in data.splitlines():
        total += cost(code)
    return total


def part2(data: str) -> int:
    return cost("".join(data.splitlines()))
