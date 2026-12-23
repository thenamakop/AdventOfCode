# Just walk the spiral: the side length goes 1, 1, 2, 2, 3, 3... turning left
# after each side.

from itertools import count, islice

def spiral():
    x = y = 0
    dx, dy = 1, 0
    yield x, y
    for side in count(1):
        for _ in range(2):
            for _ in range(side):
                x, y = x + dx, y + dy
                yield x, y
            dx, dy = -dy, dx

def steps(square):
    x, y = next(islice(spiral(), square - 1, None))
    return abs(x) + abs(y)

assert [steps(n) for n in (1, 12, 23, 1024)] == [0, 3, 2, 31]

with open("input.txt") as f:
    target = int(f.read())

print("Part 1:", steps(target))
