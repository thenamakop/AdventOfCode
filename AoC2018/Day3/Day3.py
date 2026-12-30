# Elves claim rectangles on one big sheet of fabric and we want the number of
# square inches claimed more than once. The sheet is small enough to just count
# every square of every claim.
# Part 2 wants the one claim nobody else touches: the same counts again, looking
# for the claim whose squares were all counted once.

import re
from collections import Counter

def parse(text):
    return [tuple(map(int, re.findall(r"\d+", line))) for line in text.strip().split("\n")]

def squares(claim):
    _, left, top, wide, tall = claim
    return ((x, y) for x in range(left, left + wide) for y in range(top, top + tall))

def fabric(claims):
    # tally every little square each elf asks for
    return Counter(square for claim in claims for square in squares(claim))

def shared(claims):
    return sum(n > 1 for n in fabric(claims).values())

def untouched(claims):
    counts = fabric(claims)
    # the one claim where no square is shared
    return next(c[0] for c in claims if all(counts[s] == 1 for s in squares(c)))

example = parse("#1 @ 1,3: 4x4\n#2 @ 3,1: 4x4\n#3 @ 5,5: 2x2")
assert shared(example) == 4
assert untouched(example) == 3

with open("input.txt") as f:
    claims = parse(f.read())

print("Part 1:", shared(claims))
print("Part 2:", untouched(claims))
