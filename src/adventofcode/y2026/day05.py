from itertools import product


def default(state: int, args) -> int:
    if state == 0:
        return args[0]
    return int(str(state) + str(args[0]))


def multiply(state: int, args) -> int:
    return state * args[0]


def divide(state: int, args) -> int:
    return state // args[0]


def replace(state: int, args) -> int:
    return int(str(state).replace(str(args[0]), str(args[1])))


def octal(state: int, args) -> int:
    return int(oct(int(state))[2:])


def bksp(state: int, args) -> int:
    res = str(state)[: len(str(state)) - 1]
    if res == "":
        return 0
    return int(res)


def nothing(state: int, args) -> int:
    return state


def read_buttons(data: str):
    buttons = [(nothing, [])]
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
    poss = product(buttons, repeat=3)
    res = []
    for p in poss:
        state = 0
        for button, args in p:
            state = button(state, args)
        res.append(state)
    return sum(set(res))


def part2(data: str) -> int:
    buttons = read_buttons(data)
    buttons.remove((nothing, []))
    seen = set()
    basket = {0}
    while len(basket) > 0:
        nb = basket.pop()
        if nb not in seen and len(str(nb)) <= 4:
            seen.add(nb)
            for button, args in buttons:
                basket.add(button(nb, args))
    return sum(seen)
