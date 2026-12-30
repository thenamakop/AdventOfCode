# Keep the MFCSAM reading as a dict. An aunt matches if everything remembered
# about her agrees with it; things not remembered are ignored.
# Part 2 only changes what "agrees" means for four items, so pass the comparison
# in as a function.

import re

reading = {
    "children": 3, "cats": 7, "samoyeds": 2, "pomeranians": 3, "akitas": 0,
    "vizslas": 0, "goldfish": 5, "trees": 3, "cars": 2, "perfumes": 1,
}

sues = {}
with open("input.txt") as f:
    for line in f:
        num = int(re.match(r"Sue (\d+)", line).group(1))
        sues[num] = {k: int(v) for k, v in re.findall(r"(\w+): (\d+)", line)}

def find(match):
    # keep the aunts where nothing we know contradicts the reading
    hits = [n for n, has in sues.items() if all(match(k, v) for k, v in has.items())]
    assert len(hits) == 1
    return hits[0]

def ranged(k, v):
    # part 2: these readings only tell us "more than"
    if k in ("cats", "trees"):
        return v > reading[k]
    if k in ("pomeranians", "goldfish"):
        return v < reading[k]
    return v == reading[k]

print("Part 1:", find(lambda k, v: v == reading[k]))
print("Part 2:", find(ranged))
