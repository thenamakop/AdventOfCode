# Squares are numbered in a spiral and we want the walking distance from one
# back to the centre. Just walk the spiral: the side length goes 1, 1, 2, 2, 3,
# 3... turning left after each side.
# Part 2 follows the same path, writing the sum of the filled neighbours into
# each square until a sum beats the input.

from itertools import count, islice

def spiral():
    x = y = 0
    dx, dy = 1, 0
    yield x, y
    for side in count(1):
        # two sides share each length before the spiral grows
        for _ in range(2):
            for _ in range(side):
                x, y = x + dx, y + dy
                yield x, y
            dx, dy = -dy, dx

def steps(square):
    # walk the spiral until we reach that square
    x, y = next(islice(spiral(), square - 1, None))
    return abs(x) + abs(y)

def first_above(limit):
    grid = {(0, 0): 1}
    for x, y in islice(spiral(), 1, None):
        # add up the squares touching this one that are already filled
        total = sum(grid.get((x + a, y + b), 0) for a in (-1, 0, 1) for b in (-1, 0, 1))
        if total > limit:
            return total
        grid[x, y] = total

assert [first_above(n) for n in (1, 5, 59, 747)] == [2, 10, 122, 806]
assert [steps(n) for n in (1, 12, 23, 1024)] == [0, 3, 2, 31]

with open("input.txt") as f:
    target = int(f.read())

print("Part 1:", steps(target))
print("Part 2:", first_above(target))
