# A square map where each spot has a risk number. Walk from the top left to the
# bottom right, up, down, left or right, adding up the risk of every spot you
# enter, and keep that total as small as possible.
# This is a shortest path search (Dijkstra): always carry on from the cheapest
# spot reached so far, so the first time the corner comes out, it is the answer.
# Part 2 tiles the map five times across and down. Each step to the next tile
# adds 1 to every risk, going back round to 1 after 9.

import heapq

def lowest_risk(grid):
    size = len(grid)
    goal = (size - 1, size - 1)
    best = {(0, 0): 0}
    queue = [(0, 0, 0)]
    while queue:
        # carry on from the cheapest spot found so far
        risk, x, y = heapq.heappop(queue)
        if (x, y) == goal:
            return risk
        for a, b in (x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1):
            if 0 <= a < size and 0 <= b < size:
                total = risk + grid[b][a]
                # found a cheaper way to reach this neighbour
                if total < best.get((a, b), total + 1):
                    best[a, b] = total
                    heapq.heappush(queue, (total, a, b))

def parse(rows):
    return [[int(c) for c in row] for row in rows]

def widen(grid):
    size = len(grid)
    # copy the map 5 by 5, getting riskier the further away the copy is
    return [[(grid[y % size][x % size] + x // size + y // size - 1) % 9 + 1
             for x in range(size * 5)] for y in range(size * 5)]

example = parse("""1163751742 1381373672 2136511328 3694931569 7463417111
1319128137 1359912421 3125421639 1293138521 2311944581""".split())
assert lowest_risk(example) == 40
assert lowest_risk(widen(example)) == 315

with open("input.txt") as f:
    grid = parse(f.read().split())

print("Part 1:", lowest_risk(grid))
print("Part 2:", lowest_risk(widen(grid)))
