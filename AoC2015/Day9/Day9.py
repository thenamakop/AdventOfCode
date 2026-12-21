from itertools import permutations

dist = {}
with open("input.txt") as f:
    for line in f:
        a, _, b, _, d = line.split()
        dist[a, b] = dist[b, a] = int(d)

places = {p for pair in dist for p in pair}
totals = [
    sum(dist[a, b] for a, b in zip(route, route[1:]))
    for route in permutations(places)
]

print("Part 1:", min(totals))
print("Part 2:", max(totals))
