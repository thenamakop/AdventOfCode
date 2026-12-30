# Points of light drift at fixed speeds and for one moment they line up into
# letters; read the message. The letters show up when the points are bunched
# together most tightly, so step through time until the picture stops getting
# shorter, then print it and read it by eye.
# Part 2 asks how many seconds that took, which is the step we stopped on.

import re

def parse(text):
    return [tuple(map(int, re.findall(r"-?\d+", line))) for line in text.strip().splitlines()]

def at(points, t):
    # where every point is after t seconds
    return {(x + dx * t, y + dy * t) for x, y, dx, dy in points}

def height(dots):
    ys = [y for _, y in dots]
    return max(ys) - min(ys)

def align(points):
    t = 0
    # keep going while the letters are still squeezing together
    while height(at(points, t + 1)) < height(at(points, t)):
        t += 1
    return t

def draw(dots):
    xs = [x for x, _ in dots]
    ys = [y for _, y in dots]
    return "\n".join(
        "".join("#" if (x, y) in dots else "." for x in range(min(xs), max(xs) + 1))
        for y in range(min(ys), max(ys) + 1)
    )

# x y dx dy, the example from the puzzle
example = parse("""
9 1 0 2
7 0 -1 0
3 -2 -1 1
6 10 -2 -1
2 -4 2 2
-6 10 2 -2
1 8 1 -1
1 7 1 0
-3 11 1 -2
7 6 -1 -1
-2 3 1 0
-4 3 2 0
10 -3 -1 1
5 11 1 -2
4 7 0 -1
8 -2 0 1
15 0 -2 0
1 6 1 0
8 9 0 -1
3 3 -1 1
0 5 0 -1
-2 2 2 0
5 -2 1 2
1 4 2 1
-2 7 2 -2
3 6 -1 -1
5 0 1 0
-6 0 2 0
5 9 1 -2
14 7 -2 0
-3 6 2 -1
""")
assert align(example) == 3
assert draw(at(example, 3)) == """\
#...#..###
#...#...#.
#...#...#.
#####...#.
#...#...#.
#...#...#.
#...#...#.
#...#..###"""

with open("input.txt") as f:
    points = parse(f.read())

t = align(points)
print("Part 1:")
print(draw(at(points, t)))
print("Part 2:", t)
