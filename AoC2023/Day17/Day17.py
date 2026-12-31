# Day 17: Clumsy Crucible
#
# Each digit is the heat lost by entering that block. Get from the top left to the
# bottom right losing as little as possible, never going more than three blocks
# in a straight line.
#
# Part 1: always look at the cheapest spot reached so far (Dijkstra). Each move is
# a whole straight run of 1 to 3 blocks, and the next run has to turn, so all we
# need to remember is where we are and whether we were going across or down.
#
# Part 2: ultra crucibles run 4 to 10 blocks. Same search, but a run is only
# allowed to end once it is long enough, which also covers stopping at the goal.

import heapq


def parse(text):
    return [[int(c) for c in line] for line in text.strip().split("\n")]


def least_loss(grid, shortest, longest):
    height, width = len(grid), len(grid[0])
    # heat so far, row, col, went down last (None at the very start)
    queue = [(0, 0, 0, None)]
    best = {}
    while queue:
        heat, row, col, was_down = heapq.heappop(queue)
        if (row, col) == (height - 1, width - 1):
            return heat
        if heat > best.get((row, col, was_down), heat):
            continue

        for down in (True, False):
            # carrying straight on is already covered by a longer run
            if down == was_down:
                continue
            for way in (1, -1):
                total, r, c = heat, row, col
                for step in range(1, longest + 1):
                    if down:
                        r += way
                    else:
                        c += way
                    if not (0 <= r < height and 0 <= c < width):
                        break
                    total += grid[r][c]
                    # too soon to turn or stop here, but the heat still counts
                    if step < shortest:
                        continue
                    if total < best.get((r, c, down), total + 1):
                        best[(r, c, down)] = total
                        heapq.heappush(queue, (total, r, c, down))


example = """
2413432311323
3215453535623
3255245654254
3446585845452
4546657867536
1438598798454
4457876987766
3637877979653
4654967986887
4564679986453
1224686865563
2546548887735
4322674655533
"""

narrow = """
111111111111
999999999991
999999999991
999999999991
999999999991
"""

assert least_loss(parse(example), 1, 3) == 102
assert least_loss(parse(example), 4, 10) == 94
assert least_loss(parse(narrow), 4, 10) == 71

with open("input.txt") as f:
    grid = parse(f.read())

print("Part 1:", least_loss(grid, 1, 3))
print("Part 2:", least_loss(grid, 4, 10))
