# Simulate the reallocation and remember every layout with the cycle it first
# showed up on, until one repeats.
# Part 2 is the gap between that repeat and the first sighting.

def reallocate(banks):
    banks = list(banks)
    seen = {}
    while tuple(banks) not in seen:
        seen[tuple(banks)] = len(seen)
        i = banks.index(max(banks))
        blocks, banks[i] = banks[i], 0
        for k in range(1, blocks + 1):
            banks[(i + k) % len(banks)] += 1
    return len(seen), seen[tuple(banks)]

assert reallocate([0, 2, 7, 0])[0] == 5
assert reallocate([0, 2, 7, 0]) == (5, 1)

with open("input.txt") as f:
    banks = list(map(int, f.read().split()))

cycles, first = reallocate(banks)
print("Part 1:", cycles)
print("Part 2:", cycles - first)
