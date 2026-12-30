# A 300x300 grid of fuel cells, each with a power level worked out from its
# position, and we want the square with the most total power. A summed-area
# table (the total of everything above and left of each cell) gives the sum of
# any square from just its four corners. Part 1 only looks at 3x3 squares.
# Part 2 allows any size, so try all 300 and keep the best one.

def power(x, y, serial):
    rack = x + 10
    # the recipe from the puzzle: keep the hundreds digit, take away 5
    return (rack * y + serial) * rack // 100 % 10 - 5

def table(serial):
    sums = [[0] * 301 for _ in range(301)]
    for y in range(1, 301):
        row = 0
        for x in range(1, 301):
            row += power(x, y, serial)
            # running totals, so any square can be added up in one go
            sums[y][x] = sums[y - 1][x] + row
    return sums

def best(sums, size):
    found = None
    for y in range(size, 301):
        low, high = sums[y], sums[y - size]
        for x in range(size, 301):
            # big block, minus the strips we don't want
            total = low[x] - low[x - size] - high[x] + high[x - size]
            if found is None or total > found[0]:
                found = total, x - size + 1, y - size + 1
    return found

def best_any(sums):
    # try every square size
    return max(best(sums, size) + (size,) for size in range(1, 301))

assert power(3, 5, 8) == 4
assert power(122, 79, 57) == -5
assert power(217, 196, 39) == 0
assert power(101, 153, 71) == 4
assert best(table(18), 3) == (29, 33, 45)
assert best(table(42), 3) == (30, 21, 61)
assert best_any(table(18)) == (113, 90, 269, 16)
assert best_any(table(42)) == (119, 232, 251, 12)

with open("input.txt") as f:
    sums = table(int(f.read()))

_, x, y = best(sums, 3)
print(f"Part 1: {x},{y}")
_, x, y, size = best_any(sums)
print(f"Part 2: {x},{y},{size}")
