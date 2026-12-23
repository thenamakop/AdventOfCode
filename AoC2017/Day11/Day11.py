# Put the hexes on cube coordinates (three axes that always sum to zero). Every
# step changes two of them, and the distance home is the largest of the three.
# Part 2 is the furthest that distance ever got, so keep it after every step.

steps = {"n": (0, 1, -1), "s": (0, -1, 1), "ne": (1, 0, -1),
         "sw": (-1, 0, 1), "nw": (-1, 1, 0), "se": (1, -1, 0)}

def walk(path):
    x = y = z = 0
    away = []
    for move in path.split(","):
        dx, dy, dz = steps[move]
        x, y, z = x + dx, y + dy, z + dz
        away.append(max(abs(x), abs(y), abs(z)))
    return away

assert walk("ne,ne,ne")[-1] == 3
assert walk("ne,ne,sw,sw")[-1] == 0
assert walk("ne,ne,s,s")[-1] == 2
assert walk("se,sw,se,sw,sw")[-1] == 3

with open("input.txt") as f:
    away = walk(f.read().strip())

print("Part 1:", away[-1])
print("Part 2:", max(away))
