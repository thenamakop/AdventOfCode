# Exactly 100 teaspoons split between the ingredients is few enough to try every
# split. For each, sum every property, clamp negatives to 0 and multiply.
# Part 2 only adds a filter: calories must be exactly 500.

import re
from math import prod

def parse(text):
    return [list(map(int, re.findall(r"-?\d+", line))) for line in text.strip().splitlines()]

def splits(n, total):
    if n == 1:
        yield (total,)
        return
    # give the first ingredient some spoons and share the rest among the others
    for i in range(total + 1):
        for rest in splits(n - 1, total - i):
            yield (i,) + rest

def best(items, calories=None):
    top = 0
    # try every way of sharing out the 100 spoons
    for amounts in splits(len(items), 100):
        totals = [max(0, sum(a * p for a, p in zip(amounts, column))) for column in zip(*items)]
        # part 2 throws out any recipe with the wrong calories
        if calories and totals[4] != calories:
            continue
        top = max(top, prod(totals[:4]))
    return top

example = """Butterscotch: capacity -1, durability -2, flavor 6, texture 3, calories 8
Cinnamon: capacity 2, durability 3, flavor -2, texture -1, calories 3"""
assert best(parse(example)) == 62842880
assert best(parse(example), 500) == 57600000

with open("input.txt") as f:
    items = parse(f.read())

print("Part 1:", best(items))
print("Part 2:", best(items, 500))
