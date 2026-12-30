# A spreadsheet checksum, one row at a time: largest minus smallest, added over
# all rows.
# Part 2 wants the one pair in each row that divides cleanly. Rows are short,
# so try every ordered pair.

from itertools import permutations

def quotients(rows):
    # in each row, find the two numbers that divide exactly
    return sum(a // b for row in rows for a, b in permutations(row, 2) if a % b == 0)

def checksum(rows):
    # biggest minus smallest, row by row
    return sum(max(row) - min(row) for row in rows)

assert checksum([[5, 1, 9, 5], [7, 5, 3], [2, 4, 6, 8]]) == 18
assert quotients([[5, 9, 2, 8], [9, 4, 7, 3], [3, 8, 6, 5]]) == 9

with open("input.txt") as f:
    rows = [list(map(int, line.split())) for line in f]

print("Part 1:", checksum(rows))
print("Part 2:", quotients(rows))
