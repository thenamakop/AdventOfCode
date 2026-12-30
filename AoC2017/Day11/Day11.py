# Follow a path over a hex grid and ask how many steps away it ends up. Use
# cube coordinates (three axes that sum to zero): every step changes two, and
# the distance is the largest of the three.
# Part 2 is the furthest it ever got, so keep the distance after every step.

steps = {"n": (0, 1, -1), "s": (0, -1, 1), "ne": (1, 0, -1),
         "sw": (-1, 0, 1), "nw": (-1, 1, 0), "se": (1, -1, 0)}

def walk(path):
    x = y = z = 0
    away = []
    # take each step and note how far from home we are
    for move in path.split(","):
        dx, dy, dz = steps[move]
        x, y, z = x + dx, y + dy, z + dz
        # on a hex grid the distance is the biggest of the three numbers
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
