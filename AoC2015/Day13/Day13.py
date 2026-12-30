# Seating is a ring, so rotations are the same arrangement. Pin one person and
# permute the others.
# Each pair of neighbours counts in both directions.
# Part 2: add yourself. Missing pairs default to 0, so one dummy entry is enough.

import re
from itertools import permutations

def parse(text):
    gains = {}
    for line in text.strip().splitlines():
        a, sign, n, b = re.match(r"(\w+) would (gain|lose) (\d+) .* next to (\w+)\.", line).groups()
        # a "lose" is just a negative gain
        gains[a, b] = int(n) if sign == "gain" else -int(n)
    return gains

def best(gains):
    people = sorted({a for a, _ in gains})
    first, rest = people[0], people[1:]
    top = None
    # try every seating order and keep the happiest
    for order in permutations(rest):
        seat = (first,) + order
        score = 0
        for i in range(len(seat)):
            # each person next to their neighbour, wrapping round the table
            a, b = seat[i], seat[(i + 1) % len(seat)]
            score += gains.get((a, b), 0) + gains.get((b, a), 0)
        if top is None or score > top:
            top = score
    return top

example = """Alice would gain 54 happiness units by sitting next to Bob.
Alice would lose 79 happiness units by sitting next to Carol.
Alice would lose 2 happiness units by sitting next to David.
Bob would gain 83 happiness units by sitting next to Alice.
Bob would lose 7 happiness units by sitting next to Carol.
Bob would lose 63 happiness units by sitting next to David.
Carol would lose 62 happiness units by sitting next to Alice.
Carol would gain 60 happiness units by sitting next to Bob.
Carol would gain 55 happiness units by sitting next to David.
David would gain 46 happiness units by sitting next to Alice.
David would lose 7 happiness units by sitting next to Bob.
David would gain 41 happiness units by sitting next to Carol."""
assert best(parse(example)) == 330

with open("input.txt") as f:
    gains = parse(f.read())

print("Part 1:", best(gains))

gains["Me", "Alice"] = 0
print("Part 2:", best(gains))
