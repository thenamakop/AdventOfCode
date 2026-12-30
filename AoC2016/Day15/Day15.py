# Disc number i is reached i seconds after the button press, so the capsule gets
# through when (start + t + i) is a multiple of every disc size. Try t = 0, 1, 2...
# Part 2 adds one disc to the list.

import re
from itertools import count

def parse(lines):
    discs = []
    for line in lines:
        # pull the disc's size and starting position out of the sentence
        _, size, _, start = map(int, re.findall(r"\d+", line))
        discs.append((size, start))
    return discs

def first_time(discs):
    for t in count():
        # every disc must be lined up at the moment the ball reaches it
        if all((start + t + i) % size == 0 for i, (size, start) in enumerate(discs, 1)):
            return t

example = ["Disc #1 has 5 positions; at time=0, it is at position 4.",
           "Disc #2 has 2 positions; at time=0, it is at position 1."]
assert first_time(parse(example)) == 5

with open("input.txt") as f:
    discs = parse(f.read().splitlines())

print("Part 1:", first_time(discs))
# part 2 adds one more disc underneath, 11 positions starting at 0
print("Part 2:", first_time(discs + [(11, 0)]))
