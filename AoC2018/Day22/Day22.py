# A cave where every square is rocky, wet or narrow, decided by a number built
# from the squares above and to the left of it. Work the numbers out on demand
# with a cache, then add up the types over the rectangle from the mouth to the
# target.

from functools import lru_cache

def cave(depth, target):
    @lru_cache(maxsize=None)
    def erosion(x, y):
        if (x, y) in ((0, 0), target):
            index = 0
        elif y == 0:
            index = x * 16807
        elif x == 0:
            index = y * 48271
        else:
            index = erosion(x - 1, y) * erosion(x, y - 1)
        return (index + depth) % 20183

    return lambda x, y: erosion(x, y) % 3

def risk(depth, target):
    kind = cave(depth, target)
    tx, ty = target
    return sum(kind(x, y) for y in range(ty + 1) for x in range(tx + 1))

assert risk(510, (10, 10)) == 114

with open("input.txt") as f:
    lines = f.read().split("\n")

depth = int(lines[0].split()[1])
target = tuple(map(int, lines[1].split()[1].split(",")))

print("Part 1:", risk(depth, target))
