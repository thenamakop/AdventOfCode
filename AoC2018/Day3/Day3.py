# Elves claim rectangles on one big sheet of fabric and we want the number of
# square inches claimed more than once. The sheet is small enough to just count
# every square of every claim.

import re
from collections import Counter

def parse(text):
    return [tuple(map(int, re.findall(r"\d+", line))) for line in text.strip().split("\n")]

def squares(claim):
    _, left, top, wide, tall = claim
    return ((x, y) for x in range(left, left + wide) for y in range(top, top + tall))

def fabric(claims):
    return Counter(square for claim in claims for square in squares(claim))

def shared(claims):
    return sum(n > 1 for n in fabric(claims).values())

example = parse("#1 @ 1,3: 4x4\n#2 @ 3,1: 4x4\n#3 @ 5,5: 2x2")
assert shared(example) == 4

with open("input.txt") as f:
    claims = parse(f.read())

print("Part 1:", shared(claims))
