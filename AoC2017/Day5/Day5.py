# Each number says how far to jump, and it goes up by one after being used.
# Simulate it until the position falls off the list.
# Part 2 only changes the update: offsets of three or more go down instead.

def steps(offsets, strange=False):
    jumps = list(offsets)
    i = count = 0
    # keep hopping until we jump outside the list
    while 0 <= i < len(jumps):
        jump = jumps[i]
        # change the number we just used before moving
        jumps[i] += -1 if strange and jump >= 3 else 1
        i += jump
        count += 1
    return count

assert steps([0, 3, 0, 1, -3]) == 5
assert steps([0, 3, 0, 1, -3], True) == 10

with open("input.txt") as f:
    offsets = list(map(int, f.read().split()))

print("Part 1:", steps(offsets))
print("Part 2:", steps(offsets, True))
