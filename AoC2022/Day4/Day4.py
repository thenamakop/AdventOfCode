# Each line gives two elves' cleaning ranges, like 2-8,3-7. Part 1 counts the
# pairs where one range sits completely inside the other. Part 2 counts the
# pairs that share even one section. Both only need the four end numbers, so
# there's no need to list the sections out.

import re

def parse(text):
    # pull the four numbers out of every line
    return [tuple(map(int, re.findall(r"\d+", line))) for line in text.split()]

def contained(pairs):
    # first holds second, or second holds first
    return sum((a <= c and d <= b) or (c <= a and b <= d) for a, b, c, d in pairs)

def overlapping(pairs):
    # they touch as long as each one starts before the other ends
    return sum(a <= d and c <= b for a, b, c, d in pairs)

example = parse("2-4,6-8\n2-3,4-5\n5-7,7-9\n2-8,3-7\n6-6,4-6\n2-6,4-8")
assert contained(example) == 2
assert overlapping(example) == 4

with open("input.txt") as f:
    pairs = parse(f.read())

print("Part 1:", contained(pairs))
print("Part 2:", overlapping(pairs))
