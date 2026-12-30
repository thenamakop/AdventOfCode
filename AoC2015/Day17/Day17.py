# Every container is either used or not, and there are only about twenty, so try
# all combinations and keep the ones adding to 150.
# Part 2: among those, count the ones using the fewest containers.

from itertools import combinations

def fits(sizes, total):
    # every group of containers that adds up exactly
    return [c for n in range(1, len(sizes) + 1) for c in combinations(sizes, n) if sum(c) == total]

def fewest(ways):
    # the smallest number of containers that works
    low = min(map(len, ways))
    return sum(len(w) == low for w in ways)

assert len(fits([20, 15, 10, 5, 5], 25)) == 4
assert fewest(fits([20, 15, 10, 5, 5], 25)) == 3

with open("input.txt") as f:
    sizes = [int(x) for x in f.read().split()]

ways = fits(sizes, 150)
print("Part 1:", len(ways))
print("Part 2:", fewest(ways))
