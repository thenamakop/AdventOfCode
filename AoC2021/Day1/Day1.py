# A submarine sweeps the sea floor and lists one depth per line. Part 1 counts
# how often a reading is deeper than the one before it.
# Part 2 compares sums of three readings in a row. Neighbouring sums share two
# readings, so it is enough to compare each reading with the one three back.

def deeper(depths, gap):
    # line each reading up with the one `gap` places later and count the rises
    return sum(b > a for a, b in zip(depths, depths[gap:]))

example = [199, 200, 208, 210, 200, 207, 240, 269, 260, 263]
assert deeper(example, 1) == 7
assert deeper(example, 3) == 5

with open("input.txt") as f:
    depths = [int(line) for line in f]

print("Part 1:", deeper(depths, 1))
print("Part 2:", deeper(depths, 3))
