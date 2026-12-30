# A memory game: after the starting numbers, each turn says how long ago the last
# number was said before that, or 0 if it was new. Only the latest turn of each
# number matters, so keep that and play forward. No number can reach the turn
# count, so a flat list is enough, and it is much quicker than a dict for part 2.

def spoken(start, turns):
    # for each number, the last turn it was said
    seen = [0] * max(turns, max(start) + 1)
    for turn, number in enumerate(start[:-1], 1):
        seen[number] = turn
    last = start[-1]
    for turn in range(len(start), turns):
        before = seen[last]
        seen[last] = turn
        # how long since it was last said, or 0 if it is new
        last = turn - before if before else 0
    return last

assert spoken([0, 3, 6], 2020) == 436
assert spoken([1, 3, 2], 2020) == 1
assert spoken([3, 1, 2], 2020) == 1836
assert spoken([0, 3, 6], 30000000) == 175594

with open("input.txt") as f:
    start = [int(n) for n in f.read().split(",")]

print("Part 1:", spoken(start, 2020))
print("Part 2:", spoken(start, 30000000))
