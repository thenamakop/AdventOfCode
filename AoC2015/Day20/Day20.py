# Don't factorise each house. Go elf by elf and hand presents to every multiple,
# like a prime sieve.
# The array only needs to reach the point where one elf alone is enough.
# Part 2 is the same loop with each elf stopping after 50 houses.

with open("input.txt") as f:
    target = int(f.read())

def presents(limit, per=10, visits=None):
    houses = [0] * limit
    for elf in range(1, limit):
        stop = limit if visits is None else min(limit, elf * visits + 1)
        # each elf only visits houses that are multiples of their number
        for h in range(elf, stop, elf):
            # the elf drops off presents here
            houses[h] += elf * per
    return houses

def lowest(houses):
    return next(h for h, n in enumerate(houses) if n >= target)

assert presents(10)[1:] == [10, 30, 40, 70, 60, 120, 80, 150, 130]

# house n always gets at least 10n from elf n, so this is far enough
print("Part 1:", lowest(presents(target // 10 + 1)))
print("Part 2:", lowest(presents(target // 11 + 1, per=11, visits=50)))
