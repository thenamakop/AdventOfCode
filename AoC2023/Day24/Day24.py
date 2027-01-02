# Day 24: Never Tell Me The Odds
#
# Hailstones fly in straight lines, each with a position and a velocity.
#
# Part 1: ignore height. For every pair of stones, work out where their two lines
# cross, and count it if neither stone has to go back in time to get there and
# the spot is inside the test area.
#
# Part 2: one thrown rock must hit every stone. A hit means the gap between rock
# and stone points along the difference of their velocities, so their cross
# product is zero. That has one awkward term (rock position x rock velocity) which
# is the same for every stone, so taking one stone's equation from another's
# cancels it. Two such pairs give six ordinary equations for the six unknowns.

from fractions import Fraction
from itertools import combinations


def parse(text):
    stones = []
    for line in text.strip().split("\n"):
        numbers = [int(n) for n in line.replace("@", ",").split(",")]
        stones.append((numbers[:3], numbers[3:]))
    return stones


def crossings(stones, low, high):
    count = 0
    for a, b in combinations(stones, 2):
        # height does not matter here
        (ax, ay, _), (avx, avy, _) = a
        (bx, by, _), (bvx, bvy, _) = b
        det = avx * bvy - avy * bvx
        # parallel lines never meet
        if det == 0:
            continue
        # how long each stone takes to reach the crossing point
        time_a = ((bx - ax) * bvy - (by - ay) * bvx) / det
        time_b = ((bx - ax) * avy - (by - ay) * avx) / det
        if time_a < 0 or time_b < 0:
            continue
        x = ax + time_a * avx
        y = ay + time_a * avy
        if low <= x <= high and low <= y <= high:
            count += 1
    return count


def minus(a, b):
    return [n - m for n, m in zip(a, b)]


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1],
            a[2] * b[0] - a[0] * b[2],
            a[0] * b[1] - a[1] * b[0]]


def solve(rows):
    # plain Gaussian elimination, with fractions so nothing gets rounded
    rows = [[Fraction(n) for n in row] for row in rows]
    for col in range(len(rows)):
        pivot = next(r for r in range(col, len(rows)) if rows[r][col])
        rows[col], rows[pivot] = rows[pivot], rows[col]
        rows[col] = [n / rows[col][col] for n in rows[col]]
        for r in range(len(rows)):
            if r != col:
                factor = rows[r][col]
                rows[r] = [n - factor * m for n, m in zip(rows[r], rows[col])]
    return [row[-1] for row in rows]


def find_rock(stones):
    rows = []
    p0, v0 = stones[0]
    for p, v in stones[1:3]:
        ex, ey, ez = minus(p0, p)
        dx, dy, dz = minus(v0, v)
        rx, ry, rz = minus(cross(p0, v0), cross(p, v))
        # unknowns in order: rock x, y, z, then its speed in x, y, z
        rows.append([0, dz, -dy, 0, -ez, ey, rx])
        rows.append([-dz, 0, dx, ez, 0, -ex, ry])
        rows.append([dy, -dx, 0, -ey, ex, 0, rz])
    answer = solve(rows)
    rock, speed = answer[:3], answer[3:]

    # only two pairs were used, so make sure the rock really hits them all
    for p, v in stones:
        assert cross(minus(rock, p), minus(speed, v)) == [0, 0, 0]
    return rock


example = """
19, 13, 30 @ -2,  1, -2
18, 19, 22 @ -1, -1, -2
20, 25, 34 @ -2, -2, -4
12, 31, 28 @ -1, -2, -1
20, 19, 15 @  1, -5, -3
"""

assert crossings(parse(example), 7, 27) == 2
assert find_rock(parse(example)) == [24, 13, 10]

with open("input.txt") as f:
    stones = parse(f.read())

print("Part 1:", crossings(stones, 200000000000000, 400000000000000))
print("Part 2:", sum(find_rock(stones)))
