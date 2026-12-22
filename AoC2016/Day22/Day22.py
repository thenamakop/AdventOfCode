import re
from itertools import permutations

def parse(lines):
    nodes = {}
    for line in lines:
        if line.startswith("/dev"):
            x, y, size, used, avail = map(int, re.findall(r"\d+", line)[:5])
            nodes[x, y] = (size, used, avail)
    return nodes

def viable(nodes):
    return sum(0 < a[1] <= b[2] for a, b in permutations(nodes.values(), 2))

# part 1 comes without an example
assert viable({(0, 0): (10, 6, 4), (0, 1): (10, 0, 10)}) == 1

with open("input.txt") as f:
    nodes = parse(f.read().splitlines())

print("Part 1:", viable(nodes))
