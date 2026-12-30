# A long polymer where the same letter in opposite cases, side by side, destroys
# both. Read it once and keep a stack: a unit either cancels the top of the stack
# or goes on it, so chain reactions take care of themselves.
# Part 2 removes one letter entirely first: try all 26, starting from the already
# reacted polymer since that gives the same result and is much shorter.

def react(polymer):
    kept = []
    for unit in polymer:
        # same letter in the other case: the two destroy each other
        if kept and kept[-1] == unit.swapcase():
            kept.pop()
        else:
            kept.append(unit)
    return "".join(kept)

def shortest(polymer):
    polymer = react(polymer)
    # remove one letter type at a time and see which gives the shortest result
    return min(len(react(c for c in polymer if c.lower() != letter))
               for letter in set(polymer.lower()))

assert react("aA") == ""
assert react("abBA") == ""
assert react("abAB") == "abAB"
assert react("aabAAB") == "aabAAB"
assert react("dabAcCaCBAcCcaDA") == "dabCBAcaDA"
assert shortest("dabAcCaCBAcCcaDA") == 4

with open("input.txt") as f:
    polymer = f.read().strip()

print("Part 1:", len(react(polymer)))
print("Part 2:", shortest(polymer))
