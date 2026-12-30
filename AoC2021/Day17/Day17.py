# Fire a probe from 0,0 with a chosen speed. Each step it moves, the sideways
# speed drops by one until it stops, and the upward speed drops by one (gravity).
# It must be inside the target box after some step. Part 1 asks for the greatest
# height any successful shot reaches.
# The speeds worth trying are limited (any faster skips past the box in one
# step), so just fire them all and keep the peak of each one that hits.
# Part 2 counts how many of those speeds hit, which is the length of that list.

import re

def peak(vx, vy, box):
    left, right, bottom, top = box
    x = y = highest = 0
    # keep flying until the probe has gone past the box
    while x <= right and y >= bottom:
        x += vx
        y += vy
        vx -= (vx > 0)
        vy -= 1
        highest = max(highest, y)
        if left <= x <= right and bottom <= y <= top:
            return highest
    return None

def hits(box):
    left, right, bottom, top = box
    found = []
    # try every speed that could possibly work
    for vx in range(1, right + 1):
        for vy in range(bottom, -bottom + 1):
            height = peak(vx, vy, box)
            if height is not None:
                found.append(height)
    return found

def parse(text):
    return [int(n) for n in re.findall(r"-?\d+", text)]

assert max(hits(parse("target area: x=20..30, y=-10..-5"))) == 45
assert len(hits(parse("target area: x=20..30, y=-10..-5"))) == 112

with open("input.txt") as f:
    box = parse(f.read())

found = hits(box)
print("Part 1:", max(found))
print("Part 2:", len(found))
