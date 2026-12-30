# Every group must weigh total / groups. Try first groups from the smallest size
# up, lowest product first, and take the first one whose leftovers can still be
# split into equal groups. Nothing after it can be better.
# Part 2 is the same with four groups.

from itertools import combinations
from math import prod

def can_split(weights, target, groups):
    # the last group is whatever is left, so it just has to weigh the right amount
    if groups == 1:
        return sum(weights) == target
    for n in range(1, len(weights)):
        for c in combinations(weights, n):
            if sum(c) == target:
                rest = [w for w in weights if w not in c]
                if can_split(rest, target, groups - 1):
                    return True
    return False

# weights are all different, so filtering by value is fine
def best_qe(weights, groups):
    target = sum(weights) // groups
    for n in range(1, len(weights)):
        firsts = [c for c in combinations(weights, n) if sum(c) == target]
        # smallest group first, best product first
        for c in sorted(firsts, key=prod):
            rest = [w for w in weights if w not in c]
            if can_split(rest, target, groups - 1):
                return prod(c)

assert best_qe([1, 2, 3, 4, 5, 7, 8, 9, 10, 11], 3) == 99
assert best_qe([1, 2, 3, 4, 5, 7, 8, 9, 10, 11], 4) == 44

with open("input.txt") as f:
    weights = [int(x) for x in f.read().split()]

print("Part 1:", best_qe(weights, 3))
print("Part 2:", best_qe(weights, 4))
