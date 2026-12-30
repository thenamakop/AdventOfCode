# Lines of undersea vents are given by their two ends. Count the grid points
# that two or more lines pass through.
# Walk each line one step at a time and tally every point it touches. A step is
# -1, 0 or 1 in each direction. Part 1 skips the slanted lines,
# and Part 2 counts them too. They are all at 45 degrees, so the same walk works.

from collections import Counter
import re

def overlaps(text, slanted):
    points = Counter()
    for line in text.strip().split("\n"):
        x1, y1, x2, y2 = map(int, re.findall(r"\d+", line))
        # neither flat nor upright, so it is a slanted line
        if x1 != x2 and y1 != y2 and not slanted:
            continue
        # which way to step: 1, 0 or -1
        dx = (x2 > x1) - (x2 < x1)
        dy = (y2 > y1) - (y2 < y1)
        for i in range(max(abs(x2 - x1), abs(y2 - y1)) + 1):
            points[x1 + i * dx, y1 + i * dy] += 1
    # how many points were crossed more than once
    return sum(count > 1 for count in points.values())

example = """0,9 -> 5,9
8,0 -> 0,8
9,4 -> 3,4
2,2 -> 2,1
7,0 -> 7,4
6,4 -> 2,0
0,9 -> 2,9
3,4 -> 1,4
0,0 -> 8,8
5,5 -> 8,2
"""
assert overlaps(example, False) == 5
assert overlaps(example, True) == 12

with open("input.txt") as f:
    vents = f.read()

print("Part 1:", overlaps(vents, False))
print("Part 2:", overlaps(vents, True))
