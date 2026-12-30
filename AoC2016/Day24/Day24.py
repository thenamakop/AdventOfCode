# First find the walking distance between every pair of numbered spots with a
# breadth first search. Then there are few enough visiting orders to try them all.
# Part 2 also adds the walk back to 0.

from itertools import permutations

# steps from one numbered spot to all the others
def distances(grid, start):
    seen = {start}
    todo = [start]
    found = {}
    steps = 0
    while todo:
        nxt = []
        for r, c in todo:
            # found a numbered spot, note how far it was
            if grid[r][c].isdigit():
                found[grid[r][c]] = steps
            for spot in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if spot not in seen and grid[spot[0]][spot[1]] != "#":
                    seen.add(spot)
                    nxt.append(spot)
        todo = nxt
        steps += 1
    return found

def shortest(grid, home=False):
    gaps = {ch: distances(grid, (r, c))
            for r, row in enumerate(grid)
            for c, ch in enumerate(row) if ch.isdigit()}
    others = [ch for ch in gaps if ch != "0"]
    best = []
    # add up the walk for every visiting order
    for order in permutations(others):
        route = ("0", *order, "0") if home else ("0", *order)
        best.append(sum(gaps[a][b] for a, b in zip(route, route[1:])))
    return min(best)

example = """###########
#0.1.....2#
#.#######.#
#4.......3#
###########"""
assert shortest(example.splitlines()) == 14
# going home in the example is one lap of the corridor
assert shortest(example.splitlines(), home=True) == 20

with open("input.txt") as f:
    grid = f.read().splitlines()

print("Part 1:", shortest(grid))
print("Part 2:", shortest(grid, home=True))
