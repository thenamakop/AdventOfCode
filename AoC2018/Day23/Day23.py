# Nanobots floating in a cave, each reaching every point within some Manhattan
# distance. Take the one with the biggest reach and count how many bots it can
# reach.
# Part 2 wants the point most bots reach. Split a huge cube into eight again and
# again, always opening the one that touches the most bots, ties going to the
# one nearest the origin. The first single point that comes out is the answer.

import re
from heapq import heappop, heappush

def parse(text):
    return [tuple(map(int, re.findall(r"-?\d+", line))) for line in text.strip().split("\n")]

def strongest_reaches(bots):
    x, y, z, r = max(bots, key=lambda b: b[3])
    return sum(abs(a - x) + abs(b - y) + abs(c - z) <= r for a, b, c, _ in bots)

# distance from a point to the nearest point of the cube
def gap(point, corner, size):
    return sum(max(low - p, 0, p - (low + size - 1)) for p, low in zip(point, corner))

def best_point(bots):
    size = 1 << 30
    corner = (-size // 2,) * 3
    queue = [(-len(bots), 0, size, corner)]
    while queue:
        _, dist, size, (x, y, z) = heappop(queue)
        # the box has shrunk to a single point, which is our answer
        if size == 1:
            return dist
        half = size // 2
        # cut the box into eight smaller ones and see how many bots touch each
        for cube in [(a, b, c) for a in (x, x + half) for b in (y, y + half) for c in (z, z + half)]:
            touching = sum(gap(bot[:3], cube, half) <= bot[3] for bot in bots)
            heappush(queue, (-touching, gap((0, 0, 0), cube, half), half, cube))

assert best_point(parse("""pos=<10,12,12>, r=2
pos=<12,14,12>, r=2
pos=<16,12,12>, r=4
pos=<14,14,14>, r=6
pos=<50,50,50>, r=200
pos=<10,10,10>, r=5""")) == 36

assert strongest_reaches(parse("""pos=<0,0,0>, r=4
pos=<1,0,0>, r=1
pos=<4,0,0>, r=3
pos=<0,2,0>, r=1
pos=<0,5,0>, r=3
pos=<0,0,3>, r=1
pos=<1,1,1>, r=1
pos=<1,1,2>, r=1
pos=<1,3,1>, r=1""")) == 7

with open("input.txt") as f:
    bots = parse(f.read())

print("Part 1:", strongest_reaches(bots))
print("Part 2:", best_point(bots))
