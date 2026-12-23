# Follow the jumps one at a time, bumping each offset after using it, until the
# position falls outside the list.
# Part 2 only changes the bump: big offsets go down instead of up.

def steps(offsets, strange=False):
    jumps = list(offsets)
    i = count = 0
    while 0 <= i < len(jumps):
        jump = jumps[i]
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
