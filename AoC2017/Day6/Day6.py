# Repeatedly take the fullest memory bank and deal its blocks out one by one.
# It must loop eventually, so remember every layout with the cycle it first
# showed up on.
# Part 2 is the gap between the repeat and that first sighting.

def reallocate(banks):
    banks = list(banks)
    seen = {}
    # carry on until we see an arrangement we have had before
    while tuple(banks) not in seen:
        seen[tuple(banks)] = len(seen)
        i = banks.index(max(banks))
        # empty the fullest bank and deal its blocks round one at a time
        blocks, banks[i] = banks[i], 0
        for k in range(1, blocks + 1):
            banks[(i + k) % len(banks)] += 1
    return len(seen), seen[tuple(banks)]

assert reallocate([0, 2, 7, 0]) == (5, 1)

with open("input.txt") as f:
    banks = list(map(int, f.read().split()))

cycles, first = reallocate(banks)
print("Part 1:", cycles)
print("Part 2:", cycles - first)
