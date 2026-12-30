# Shortest route visiting every place once is the travelling salesman problem.
# There are only a handful of places, so try every ordering.
# Store each distance in both directions. Part 2 is the max of the same totals.

from itertools import permutations

dist = {}
with open("input.txt") as f:
    for line in f:
        # each line reads "A to B = distance"
        a, _, b, _, d = line.split()
        dist[a, b] = dist[b, a] = int(d)

# collect every town name once
places = {p for pair in dist for p in pair}
# length of every possible route
totals = [
    sum(dist[a, b] for a, b in zip(route, route[1:]))
    for route in permutations(places)
]

print("Part 1:", min(totals))
print("Part 2:", max(totals))
