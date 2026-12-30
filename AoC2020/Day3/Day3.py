# Count the trees hit while sliding down a map that repeats sideways forever.
# On each visited row, the column is the number of steps taken times the sideways
# step, wrapped around the row's width. Part 1 checks one slope. Part 2 checks
# five and multiplies the counts.

from math import prod

def trees(rows, right, down):
    # the % wraps us round, since the map repeats sideways
    return sum(row[step * right % len(row)] == "#"
               for step, row in enumerate(rows[::down]))

def all_slopes(rows):
    slopes = [(1, 1), (3, 1), (5, 1), (7, 1), (1, 2)]
    # count the trees on each slope and multiply the counts
    return prod(trees(rows, right, down) for right, down in slopes)

example = """
..##.......
#...#...#..
.#....#..#.
..#.#...#.#
.#...##..#.
..#.##.....
.#.#.#....#
.#........#
#.##...#...
#...##....#
.#..#...#.#
""".split()
assert trees(example, 3, 1) == 7
assert all_slopes(example) == 336

with open("input.txt") as f:
    rows = f.read().split()

print("Part 1:", trees(rows, 3, 1))
print("Part 2:", all_slopes(rows))
