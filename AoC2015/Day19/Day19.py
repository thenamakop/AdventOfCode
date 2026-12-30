# Part 1: apply every rule at every place it matches, and let a set remove the
# duplicates.
# Part 2: building up from "e" branches far too much. Work backwards instead,
# shrinking the molecule with reversed rules. If that gets stuck, shuffle the
# rule order and try again. It is a heuristic, not a proof of the minimum.

import random
import re

def one_step(rules, mol):
    out = set()
    for a, b in rules:
        # make one swap at each place it fits
        for m in re.finditer(a, mol):
            out.add(mol[:m.start()] + b + mol[m.end():])
    return out

example = [("H", "HO"), ("H", "OH"), ("O", "HH")]
assert len(one_step(example, "HOH")) == 4
assert len(one_step(example, "HOHOHO")) == 7

# searching forwards blows up, so undo replacements and reshuffle when stuck
def fewest(rules, mol):
    rules = list(rules)
    while True:
        cur, steps = mol, 0
        stuck = False
        while cur != "e" and not stuck:
            stuck = True
            for a, b in rules:
                if b in cur and (a != "e" or cur == b):
                    # undo one swap, taking us a step closer to the single "e"
                    cur = cur.replace(b, a, 1)
                    steps += 1
                    stuck = False
                    break
        if cur == "e":
            return steps
        random.shuffle(rules)

assert fewest([("e", "H"), ("e", "O")] + example, "HOH") == 3
assert fewest([("e", "H"), ("e", "O")] + example, "HOHOHO") == 6

with open("input.txt") as f:
    # the swap rules come first, then the long molecule
    top, mol = f.read().strip().split("\n\n")
rules = [line.split(" => ") for line in top.splitlines()]

print("Part 1:", len(one_step(rules, mol)))
print("Part 2:", fewest(rules, mol))
