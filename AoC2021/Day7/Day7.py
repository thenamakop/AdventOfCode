# Crabs sit along a line and all have to move to the same spot. Find the spot
# that costs the least fuel in total.
# The line is short enough to try every position and keep the cheapest. In
# Part 1 each step costs one fuel. In Part 2 every step costs one more than the
# last, so n steps cost 1 + 2 + ... + n = n(n + 1) / 2.

def cheapest(crabs, cost):
    spots = range(min(crabs), max(crabs) + 1)
    # add up the fuel for every possible meeting spot and keep the cheapest
    return min(sum(cost(abs(c - spot)) for c in crabs) for spot in spots)

def flat(steps):
    return steps

def rising(steps):
    return steps * (steps + 1) // 2

example = [16, 1, 2, 0, 4, 2, 7, 1, 2, 14]
assert cheapest(example, flat) == 37
assert cheapest(example, rising) == 168

with open("input.txt") as f:
    crabs = [int(n) for n in f.read().split(",")]

print("Part 1:", cheapest(crabs, flat))
print("Part 2:", cheapest(crabs, rising))
