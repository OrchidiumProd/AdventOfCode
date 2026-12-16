def default(state: int, args: list) -> int:
    return int(str(state) + str(args[0]))


def multiply(state: int, args: list) -> int:
    return state * args[0]


def divide(state: int, args: list) -> int:
    return state // args[0]


def replace(state: int, args: list) -> int:
    return int(str(state).replace(str(args[0]), str(args[1])))


def octal(state: int, args: list) -> int:
    return int(oct(state)[2:])


def bksp(state: int, args: list) -> int:
    res = str(state)[:-1]
    if res == "":
        return 0
    return int(res)


def nothing(state: int, args: list) -> int:
    return state


def read_buttons(data: str) -> list:
    buttons = []
    inputs = data.split()
    for button in inputs:
        button = button.strip("[]")
        if button.startswith("*"):
            buttons.append((multiply, [int(button[1:])]))
        elif button.startswith("/"):
            buttons.append((divide, [int(button[1:])]))
        elif "->" in button:
            buttons.append((replace, [int(c) for c in button.split("->")]))
        elif button == "oct":
            buttons.append((octal, []))
        elif button == "bksp":
            buttons.append((bksp, []))
        else:
            buttons.append((default, [int(button)]))
    return buttons


def part1(data: str) -> int:
    buttons = read_buttons(data)
    seen = set()
    prox = {0}
    for i in range(4):
        curr = prox
        prox = set()
        for nb in curr:
            seen.add(nb)
            if i < 3:
                for button, args in buttons:
                    k = button(nb, args)
                    if k not in seen:
                        prox.add((k))
    return sum(seen)


def part2(data: str) -> int:
    buttons = read_buttons(data)
    seen = set()
    basket = {0}
    while basket:
        nb = basket.pop()
        seen.add(nb)
        for button, args in buttons:
            k = button(nb, args)
            if k <= 9999 and k not in seen:
                basket.add(k)
    return sum(seen)
