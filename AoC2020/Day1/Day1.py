# Find the entries in an expense report that add up to 2020 and multiply them:
# two entries for Part 1, three for Part 2. The list is short, so just try every
# combination of the right size.

from itertools import combinations
from math import prod

def fix(entries, size):
    # try every pair, or every three
    for group in combinations(entries, size):
        # the winning group adds up to exactly 2020
        if sum(group) == 2020:
            return prod(group)

example = [1721, 979, 366, 299, 675, 1456]
assert fix(example, 2) == 514579
assert fix(example, 3) == 241861950

with open("input.txt") as f:
    entries = [int(line) for line in f]

print("Part 1:", fix(entries, 2))
print("Part 2:", fix(entries, 3))
