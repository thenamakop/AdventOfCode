# Day 21: Step Counter
#
# A garden map with rocks (#) and a starting plot (S). Which plots can the Elf be
# standing on after taking exactly so many steps?
#
# Part 1: walk outwards from the start one step at a time. Stepping back and
# forth wastes two steps, so a plot counts if it was first reached on an even
# step when the target is even, or on an odd step when it is odd.
#
# Part 2: the map now repeats for ever and the target is 26501365, too far to
# walk. In the real input S sits in the middle with a clear run to every edge, so
# each time the walk grows by one whole map width the shape just scales up, and
# the count grows like a square: the difference between differences is constant.
# Measure the first few sizes and carry that pattern on.


def parse(text):
    return text.strip().split("\n")


def find_start(grid):
    for r, row in enumerate(grid):
        if "S" in row:
            return r, row.index("S")


def walk(grid, targets):
    # how many plots are reachable in exactly each of these step counts
    height, width = len(grid), len(grid[0])
    start = find_start(grid)
    seen = {start}
    edge = [start]
    # plots first reached on an even step, and on an odd step
    counts = [1, 0]
    found = {}
    for step in range(1, max(targets) + 1):
        new_edge = []
        for r, c in edge:
            for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                # the % wraps us round onto the next copy of the map
                if (nr, nc) not in seen and grid[nr % height][nc % width] != "#":
                    seen.add((nr, nc))
                    new_edge.append((nr, nc))
        edge = new_edge
        counts[step % 2] += len(edge)
        if step in targets:
            found[step] = counts[step % 2]
    return found


def far_walk(grid, steps):
    width = len(grid)
    # the steps are a leftover bit plus a whole number of map widths
    maps, leftover = divmod(steps, width)
    sizes = [leftover + width * i for i in range(4)]
    found = walk(grid, sizes)
    a, b, c, d = (found[size] for size in sizes)

    first = b - a
    second = c - 2 * b + a
    # shortcut: relies on the clear lanes in the real input (the example has
    # none), so check the pattern holds for one more size before trusting it
    assert d - 2 * c + b == second
    return a + first * maps + second * maps * (maps - 1) // 2


example = """
...........
.....###.#.
.###.##..#.
..#.#...#..
....#.#....
.##..S####.
.##..#...#.
.......##..
.##.#.####.
.##..##.##.
...........
"""

# the puzzle's endless-map examples
results = {6: 16, 10: 50, 50: 1594, 100: 6536, 500: 167004}
assert walk(parse(example), results) == results

with open("input.txt") as f:
    grid = parse(f.read())

print("Part 1:", walk(grid, [64])[64])
print("Part 2:", far_walk(grid, 26501365))
