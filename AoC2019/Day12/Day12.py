# Four moons pull on each other: each step every velocity nudges by one towards
# each other moon, then the moons move. Part 1 adds up the energy after 1000
# steps. The three axes never affect each other, so simulate them one at a time.
# Part 2 asks when everything repeats. Each step can be undone, so the first
# repeat is the start itself. Find how long each axis takes to get back there
# and take the lowest common multiple of the three.

import re
from math import lcm

def parse(text):
    moons = [list(map(int, re.findall(r"-?\d+", line))) for line in text.strip().split("\n")]
    return [list(axis) for axis in zip(*moons)]

def step(places, speeds):
    # each moon is pulled one notch towards every other moon
    speeds = [v + sum((other > p) - (other < p) for other in places)
              for p, v in zip(places, speeds)]
    return [p + v for p, v in zip(places, speeds)], speeds

def energy(axes, steps):
    moved = []
    for places in axes:
        speeds = [0] * len(places)
        for _ in range(steps):
            places, speeds = step(places, speeds)
        moved.append((places, speeds))
    total = 0
    for moon in range(len(axes[0])):
        # energy is how far out a moon is times how fast it moves
        potential = sum(abs(places[moon]) for places, _ in moved)
        kinetic = sum(abs(speeds[moon]) for _, speeds in moved)
        total += potential * kinetic
    return total

def period(start):
    still = [0] * len(start)
    places, speeds = step(start, still)
    count = 1
    # keep stepping until this direction is back where it began
    while places != start or speeds != still:
        places, speeds = step(places, speeds)
        count += 1
    return count

def repeats(axes):
    # the first moment all three directions are back to the start together
    return lcm(*(period(axis) for axis in axes))

first = parse("<x=-1, y=0, z=2>\n<x=2, y=-10, z=-7>\n<x=4, y=-8, z=8>\n<x=3, y=5, z=-1>")
second = parse("<x=-8, y=-10, z=0>\n<x=5, y=5, z=10>\n<x=2, y=-7, z=3>\n<x=9, y=-8, z=-3>")
assert energy(first, 10) == 179
assert energy(second, 100) == 1940
assert repeats(first) == 2772
assert repeats(second) == 4686774924

with open("input.txt") as f:
    axes = parse(f.read())

print("Part 1:", energy(axes, 1000))
print("Part 2:", repeats(axes))
