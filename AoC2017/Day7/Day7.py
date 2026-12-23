# The bottom program is the only one nobody else is holding.

import re

def parse(lines):
    weights, above = {}, {}
    for line in lines:
        name, weight, *held = re.findall(r"\w+", line)
        weights[name] = int(weight)
        above[name] = held
    return weights, above

def bottom(above):
    held = {name for names in above.values() for name in names}
    return next(name for name in above if name not in held)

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

with open("input.txt") as f:
    weights, above = parse(f.read().splitlines())

print("Part 1:", bottom(above))
