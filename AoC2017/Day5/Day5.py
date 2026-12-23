# Follow the jumps one at a time, bumping each offset after using it, until the
# position falls outside the list.

def steps(offsets):
    jumps = list(offsets)
    i = count = 0
    while 0 <= i < len(jumps):
        jump = jumps[i]
        jumps[i] += 1
        i += jump
        count += 1
    return count

assert steps([0, 3, 0, 1, -3]) == 5

with open("input.txt") as f:
    offsets = list(map(int, f.read().split()))

print("Part 1:", steps(offsets))
