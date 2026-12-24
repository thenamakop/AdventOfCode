# A long polymer where the same letter in opposite cases, side by side, destroys
# both. Read it once and keep a stack: a unit either cancels the top of the stack
# or goes on it, so chain reactions take care of themselves.

def react(polymer):
    kept = []
    for unit in polymer:
        if kept and kept[-1] == unit.swapcase():
            kept.pop()
        else:
            kept.append(unit)
    return "".join(kept)

assert react("aA") == ""
assert react("abBA") == ""
assert react("abAB") == "abAB"
assert react("aabAAB") == "aabAAB"
assert react("dabAcCaCBAcCcaDA") == "dabCBAcaDA"

with open("input.txt") as f:
    polymer = f.read().strip()

print("Part 1:", len(react(polymer)))
