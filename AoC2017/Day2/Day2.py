# Each row stands on its own: take largest minus smallest and add those up.
# Part 2: check every ordered pair in the row for the one that divides cleanly.

from itertools import permutations

def quotients(rows):
    return sum(a // b for row in rows for a, b in permutations(row, 2) if a % b == 0)

def checksum(rows):
    return sum(max(row) - min(row) for row in rows)

assert checksum([[5, 1, 9, 5], [7, 5, 3], [2, 4, 6, 8]]) == 18
assert quotients([[5, 9, 2, 8], [9, 4, 7, 3], [3, 8, 6, 5]]) == 9

with open("input.txt") as f:
    rows = [list(map(int, line.split())) for line in f]

print("Part 1:", checksum(rows))
print("Part 2:", quotients(rows))
