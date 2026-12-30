# A game of life in an endless grid of cubes, run for six cycles from a flat
# starting slice, first in three dimensions and then in four. Keep only the
# active cubes, count how often each neighbouring spot is touched, and keep
# those with three, or two if already active.

from collections import Counter
from itertools import product

def boot(rows, size):
    active = {(x, y) + (0,) * (size - 2)
              for y, row in enumerate(rows) for x, mark in enumerate(row) if mark == "#"}
    steps = [step for step in product((-1, 0, 1), repeat=size) if any(step)]
    for _ in range(6):
        # every active cube gives a tap to each neighbour; count the taps
        touched = Counter(tuple(map(sum, zip(cube, step))) for cube in active for step in steps)
        # who is switched on next round
        active = {cube for cube, n in touched.items() if n == 3 or n == 2 and cube in active}
    return len(active)

example = [".#.", "..#", "###"]
assert boot(example, 3) == 112
assert boot(example, 4) == 848

with open("input.txt") as f:
    rows = f.read().split()

print("Part 1:", boot(rows, 3))
print("Part 2:", boot(rows, 4))
