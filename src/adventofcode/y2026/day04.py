def size_pattern(code: str) -> int:
    for k in range(1, len(code)):
        if is_pattern(code, k):
            return k
    return len(code)


def is_pattern(code, k) -> bool:
    for i in range(k):
        colors = set(code[i::k])
        colors.discard("?")
        if len(colors) > 1:
            return False
    return True


def part1(data: str) -> int:
    return sum([size_pattern(code) for code in data.splitlines()])


def part2(data: str) -> int:
    return size_pattern("".join(data.splitlines()))
