# Part 1 just checks every pair of nodes.
# Part 2 looks hard but only the single empty node can really move data, and the
# huge nodes act as walls. So search over (empty node, goal data) positions.

import re
from itertools import permutations

def parse(lines):
    nodes = {}
    for line in lines:
        if line.startswith("/dev"):
            # each node: where it is, how big, how full
            x, y, size, used, avail = map(int, re.findall(r"\d+", line)[:5])
            nodes[x, y] = (size, used, avail)
    return nodes

def viable(nodes):
    # pairs where the first one's data would fit in the second one's spare room
    return sum(0 < a[1] <= b[2] for a, b in permutations(nodes.values(), 2))

# only the empty node matters: slide it around until the goal data reaches 0,0
def fewest(nodes):
    hole = next(pos for pos, (size, used, avail) in nodes.items() if used == 0)
    # data bigger than the empty node can never move, so those nodes are walls
    free = {pos for pos, (size, used, avail) in nodes.items() if used <= nodes[hole][0]}
    goal = max(x for x, y in nodes if y == 0), 0
    seen = {(hole, goal)}
    todo = [(hole, goal)]
    steps = 0
    while todo:
        nxt = []
        for hole, goal in todo:
            if goal == (0, 0):
                return steps
            x, y = hole
            for new in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if new not in free:
                    continue
                # if we move onto the data we want, the data hops into the old gap
                state = (new, hole if new == goal else goal)
                if state not in seen:
                    seen.add(state)
                    nxt.append(state)
        todo = nxt
        steps += 1

# part 1 comes without an example
assert viable({(0, 0): (10, 6, 4), (0, 1): (10, 0, 10)}) == 1

example = """/dev/grid/node-x0-y0   10T    8T     2T   80%
/dev/grid/node-x0-y1   11T    6T     5T   54%
/dev/grid/node-x0-y2   32T   28T     4T   87%
/dev/grid/node-x1-y0    9T    7T     2T   77%
/dev/grid/node-x1-y1    8T    0T     8T    0%
/dev/grid/node-x1-y2   11T    7T     4T   63%
/dev/grid/node-x2-y0   10T    6T     4T   60%
/dev/grid/node-x2-y1    9T    8T     1T   88%
/dev/grid/node-x2-y2    9T    6T     3T   66%"""
assert fewest(parse(example.splitlines())) == 7

with open("input.txt") as f:
    nodes = parse(f.read().splitlines())

print("Part 1:", viable(nodes))
print("Part 2:", fewest(nodes))
