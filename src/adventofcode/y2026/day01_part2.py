with open("input.txt", "r") as f:
    lines = f.readlines()

i1 = -1
i2 = -1
i3 = -1

ids = {}
ids[-1] = len(lines)

for line in lines:
    nb = int(line)
    if nb in ids:
        ids[nb] += 1
    else:
        ids[nb] = 1

for i in ids:
    if ids[i1] > ids[i]:
        i3 = i2
        i2 = i1
        i1 = i
    elif ids[i2] > ids[i]:
        i3 = i2
        i2 = i
    elif ids[i3] > ids[i]:
        i3 = i

print(i1 * i2 * i3)
