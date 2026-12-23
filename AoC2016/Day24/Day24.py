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
            if grid[r][c].isdigit():
                found[grid[r][c]] = steps
            for spot in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if spot not in seen and grid[spot[0]][spot[1]] != "#":
                    seen.add(spot)
                    nxt.append(spot)
        todo = nxt
        steps += 1
    return found

def shortest(grid):
    gaps = {ch: distances(grid, (r, c))
            for r, row in enumerate(grid)
            for c, ch in enumerate(row) if ch.isdigit()}
    others = [ch for ch in gaps if ch != "0"]
    best = []
    for order in permutations(others):
        route = ("0", *order)
        best.append(sum(gaps[a][b] for a, b in zip(route, route[1:])))
    return min(best)

example = """###########
#0.1.....2#
#.#######.#
#4.......3#
###########"""
assert shortest(example.splitlines()) == 14

with open("input.txt") as f:
    grid = f.read().splitlines()

print("Part 1:", shortest(grid))
