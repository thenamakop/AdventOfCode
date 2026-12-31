# Day 9: Mirage Maintenance
#
# Each line is the history of one reading, and we have to guess what comes next.
#
# Part 1: take the differences between neighbours, then the differences of
# those, until they are all zero. The next value is the last number of every one
# of those rows added together.
#
# Part 2: guess the value before the first one instead. Read a history backwards
# and that is just part 1 again.


def next_value(row):
    if not any(row):
        return 0
    steps = [b - a for a, b in zip(row, row[1:])]
    # this row grows by whatever comes next in the row underneath
    return row[-1] + next_value(steps)


def parse(text):
    return [[int(n) for n in line.split()] for line in text.strip().split("\n")]


def total(rows):
    return sum(next_value(row) for row in rows)


def total_before(rows):
    # flip every row, then ask what comes next
    return total(row[::-1] for row in rows)


example = """
0 3 6 9 12 15
1 3 6 10 15 21
10 13 16 21 30 45
"""

assert total(parse(example)) == 114
assert total_before(parse(example)) == 2

with open("input.txt") as f:
    rows = parse(f.read())

print("Part 1:", total(rows))
print("Part 2:", total_before(rows))
