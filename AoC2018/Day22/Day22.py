# A cave where every square is rocky, wet or narrow, decided by a number built
# from the squares above and to the left of it. Work the numbers out on demand
# with a cache, then add up the types over the rectangle from the mouth to the
# target.
# Part 2 is the fastest walk there while swapping tools, so Dijkstra over
# (square, tool). Numbering the tools neither=0, torch=1, gear=2 means a tool is
# only banned in the region type with the same number.

from functools import lru_cache
from heapq import heappop, heappush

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
            # most squares depend on the ones to the left and above
            index = erosion(x - 1, y) * erosion(x, y - 1)
        return (index + depth) % 20183

    return lambda x, y: erosion(x, y) % 3

def risk(depth, target):
    kind = cave(depth, target)
    tx, ty = target
    return sum(kind(x, y) for y in range(ty + 1) for x in range(tx + 1))

def rescue(depth, target):
    kind = cave(depth, target)
    goal = (*target, 1)
    best = {(0, 0, 1): 0}
    queue = [(0, (0, 0, 1))]
    while queue:
        time, state = heappop(queue)
        if state == goal:
            return time
        # we already found a quicker way here
        if time > best[state]:
            continue
        x, y, tool = state
        # either swap tools (7 minutes) or walk one square (1 minute)
        steps = [(time + 7, (x, y, other)) for other in range(3) if other not in (tool, kind(x, y))]
        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if nx >= 0 and ny >= 0 and kind(nx, ny) != tool:
                steps.append((time + 1, (nx, ny, tool)))
        for t, after in steps:
            if t < best.get(after, t + 1):
                best[after] = t
                heappush(queue, (t, after))

assert risk(510, (10, 10)) == 114
assert rescue(510, (10, 10)) == 45

with open("input.txt") as f:
    lines = f.read().split("\n")

depth = int(lines[0].split()[1])
target = tuple(map(int, lines[1].split()[1].split(",")))

print("Part 1:", risk(depth, target))
print("Part 2:", rescue(depth, target))
