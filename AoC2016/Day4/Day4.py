import re
from collections import Counter

def parse(line):
    name, sector, check = re.match(r"(.+)-(\d+)\[(\w+)\]", line).groups()
    return name, int(sector), check

def real(name, check):
    count = Counter(name.replace("-", ""))
    top = sorted(count, key=lambda c: (-count[c], c))
    return "".join(top[:5]) == check

def total(rooms):
    return sum(sector for name, sector, check in rooms if real(name, check))

example = ["aaaaa-bbb-z-y-x-123[abxyz]", "a-b-c-d-e-f-g-h-987[abcde]",
           "not-a-real-room-404[oarel]", "totally-real-room-200[decoy]"]
assert total(map(parse, example)) == 1514

with open("input.txt") as f:
    rooms = [parse(line) for line in f.read().split()]

print("Part 1:", total(rooms))
