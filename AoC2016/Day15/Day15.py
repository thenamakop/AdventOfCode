import re
from itertools import count

def parse(lines):
    discs = []
    for line in lines:
        _, size, _, start = map(int, re.findall(r"\d+", line))
        discs.append((size, start))
    return discs

def first_time(discs):
    for t in count():
        if all((start + t + i) % size == 0 for i, (size, start) in enumerate(discs, 1)):
            return t

example = ["Disc #1 has 5 positions; at time=0, it is at position 4.",
           "Disc #2 has 2 positions; at time=0, it is at position 1."]
assert first_time(parse(example)) == 5

with open("input.txt") as f:
    discs = parse(f.read().splitlines())

print("Part 1:", first_time(discs))
