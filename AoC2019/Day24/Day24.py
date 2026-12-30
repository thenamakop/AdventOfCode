# Bugs on a 5x5 grid live and die like a small game of life: a bug survives with
# exactly one neighbour and an empty tile fills with one or two. Keep the bugs as
# a set and count who neighbours what. Part 1 stops at the first repeated layout.
# Part 2 nests the grid inside itself: the middle tile holds a smaller grid, and
# the edges touch the tiles around the middle one level out. Each bug then also
# needs a level, and only the neighbour rule changes.

from collections import Counter

STEPS = [(1, 0), (-1, 0), (0, 1), (0, -1)]

def parse(text):
    return {(x, y, 0)
            for y, row in enumerate(text.split())
            for x, mark in enumerate(row) if mark == "#"}

def flat(x, y, level):
    for dx, dy in STEPS:
        if 0 <= x + dx < 5 and 0 <= y + dy < 5:
            yield x + dx, y + dy, level

def nested(x, y, level):
    for dx, dy in STEPS:
        nx, ny = x + dx, y + dy
        if not (0 <= nx < 5 and 0 <= ny < 5):
            yield 2 + dx, 2 + dy, level - 1
        elif (nx, ny) == (2, 2):
            # step into the inner grid and meet its whole near edge
            for i in range(5):
                if dx:
                    yield (0 if dx == 1 else 4), i, level + 1
                else:
                    yield i, (0 if dy == 1 else 4), level + 1
        else:
            yield nx, ny, level

def minute(bugs, neighbours):
    # count how many bugs touch each tile
    counts = Counter(tile for bug in bugs for tile in neighbours(*bug))
    # who is alive next minute
    return {tile for tile, count in counts.items()
            if count == 1 or (count == 2 and tile not in bugs)}

def biodiversity(bugs):
    seen = set()
    while (rating := sum(2 ** (5 * y + x) for x, y, _ in bugs)) not in seen:
        seen.add(rating)
        bugs = minute(bugs, flat)
    return rating

def after(bugs, minutes):
    for _ in range(minutes):
        bugs = minute(bugs, nested)
    return len(bugs)

example = parse("""
....#
#..#.
#..##
..#..
#....
""")
assert biodiversity(example) == 2129920
assert after(example, 10) == 99

with open("input.txt") as f:
    bugs = parse(f.read())

print("Part 1:", biodiversity(bugs))
print("Part 2:", after(bugs, 200))
