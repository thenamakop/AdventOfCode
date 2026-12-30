# A room is real when its checksum matches the five most common letters, ties
# going alphabetically. Sum the sector ids of the real ones.
# Part 2 is a Caesar shift by the sector id; look for the north pole room.

import re
from collections import Counter

def parse(line):
    # split the line into the scrambled name, room number and checksum
    name, sector, check = re.match(r"(.+)-(\d+)\[(\w+)\]", line).groups()
    return name, int(sector), check

def real(name, check):
    count = Counter(name.replace("-", ""))
    # most used letters first, alphabetical when two are level
    top = sorted(count, key=lambda c: (-count[c], c))
    return "".join(top[:5]) == check

def total(rooms):
    return sum(sector for name, sector, check in rooms if real(name, check))

def decrypt(name, sector):
    # move every letter forward through the alphabet, wrapping after z
    return "".join(" " if c == "-" else chr((ord(c) - 97 + sector) % 26 + 97) for c in name)

assert decrypt("qzmt-zixmtkozy-ivhz", 343) == "very encrypted name"

example = ["aaaaa-bbb-z-y-x-123[abxyz]", "a-b-c-d-e-f-g-h-987[abcde]",
           "not-a-real-room-404[oarel]", "totally-real-room-200[decoy]"]
assert total(map(parse, example)) == 1514

with open("input.txt") as f:
    rooms = [parse(line) for line in f.read().split()]

print("Part 1:", total(rooms))

for name, sector, check in rooms:
    if real(name, check) and "northpole" in decrypt(name, sector):
        print("Part 2:", sector)
