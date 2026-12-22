import re

def one_step(rules, mol):
    out = set()
    for a, b in rules:
        for m in re.finditer(a, mol):
            out.add(mol[:m.start()] + b + mol[m.end():])
    return out

example = [("H", "HO"), ("H", "OH"), ("O", "HH")]
assert len(one_step(example, "HOH")) == 4
assert len(one_step(example, "HOHOHO")) == 7

with open("input.txt") as f:
    top, mol = f.read().strip().split("\n\n")
rules = [line.split(" => ") for line in top.splitlines()]

print("Part 1:", len(one_step(rules, mol)))
