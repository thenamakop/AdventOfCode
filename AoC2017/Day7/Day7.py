# Programs stand on each other in one big tower. The bottom one is the only
# name that nobody else is holding.
# Part 2: one disc has the wrong weight. Total each tower, children before
# parents; the first uneven disc found that way only has balanced towers on it,
# so its odd child is the culprit.

import re
from collections import Counter

def parse(lines):
    weights, above = {}, {}
    for line in lines:
        name, weight, *held = re.findall(r"\w+", line)
        # note each program's weight and who it is holding up
        weights[name] = int(weight)
        above[name] = held
    return weights, above

def bottom(above):
    # everyone who is standing on someone else
    held = {name for names in above.values() for name in names}
    return next(name for name in above if name not in held)

def fixed_weight(weights, above):
    fix = None

    def total(name):
        nonlocal fix
        below = [total(child) for child in above[name]]
        # one of the towers here weighs something different from the rest
        if fix is None and len(set(below)) > 1:
            (usual, _), (odd, _) = Counter(below).most_common()
            child = above[name][below.index(odd)]
            fix = weights[child] + usual - odd
        return weights[name] + sum(below)

    total(bottom(above))
    return fix

example = """pbga (66)
xhth (57)
ebii (61)
havc (66)
ktlj (57)
fwft (72) -> ktlj, cntj, xhth
qoyq (66)
padx (45) -> pbga, havc, qoyq
tknk (41) -> ugml, padx, fwft
jptl (61)
ugml (68) -> gyxo, ebii, jptl
gyxo (61)
cntj (57)"""
weights, above = parse(example.splitlines())
assert bottom(above) == "tknk"
assert fixed_weight(weights, above) == 60

with open("input.txt") as f:
    weights, above = parse(f.read().splitlines())

print("Part 1:", bottom(above))
print("Part 2:", fixed_weight(weights, above))
