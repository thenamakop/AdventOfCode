# Day 11: Cosmic Expansion
#
# A picture of galaxies. Every row and column with no galaxy in it is really
# twice as wide as drawn, and we want the steps between every pair added up.
#
# Part 1: no need to redraw the picture. Just shift each galaxy along by the
# number of empty lines before it, then count steps as on a street grid.
#
# Part 2: each empty line is now a million lines. Same sum, bigger factor.

from itertools import combinations


def parse(text):
    return [(row, col)
            for row, line in enumerate(text.strip().split("\n"))
            for col, char in enumerate(line) if char == "#"]


def stretch(positions, factor):
    used = sorted(set(positions))
    # p lines come before position p, and used.index(p) of those have a galaxy,
    # so the rest are empty and grow
    return [p + (factor - 1) * (p - used.index(p)) for p in positions]


def total_distance(galaxies, factor=2):
    rows, cols = zip(*galaxies)
    # down and across never affect each other, so add up each one on its own
    return sum(abs(a - b)
               for line in (stretch(rows, factor), stretch(cols, factor))
               for a, b in combinations(line, 2))


example = """
...#......
.......#..
#.........
..........
......#...
.#........
.........#
..........
.......#..
#...#.....
"""

assert total_distance(parse(example)) == 374
assert total_distance(parse(example), 10) == 1030
assert total_distance(parse(example), 100) == 8410

with open("input.txt") as f:
    galaxies = parse(f.read())

print("Part 1:", total_distance(galaxies))
print("Part 2:", total_distance(galaxies, 1000000))
