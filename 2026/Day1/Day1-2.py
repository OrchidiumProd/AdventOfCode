with open("input.txt", "r") as f:
    lines = f.readlines()

i1 = 0
i2 = 0
i3 = 0

dict = {}
dict[0]=len(lines)
for line in lines:
    line = int(line)
    if line in dict:
        dict[line] += 1
    else:
        dict[line] = 1

for id in dict:
    if dict[i1]>dict[id]:
        i3=i2
        i2=i1
        i1=id
    elif dict[i2]>dict[id]:
        i3=i2
        i2=id
    elif dict[i3]>dict[id]:
        i3=id

print(i1*i2*i3)