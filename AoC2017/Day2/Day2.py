# Each row stands on its own: take largest minus smallest and add those up.

def checksum(rows):
    return sum(max(row) - min(row) for row in rows)

assert checksum([[5, 1, 9, 5], [7, 5, 3], [2, 4, 6, 8]]) == 18

with open("input.txt") as f:
    rows = [list(map(int, line.split())) for line in f]

print("Part 1:", checksum(rows))
