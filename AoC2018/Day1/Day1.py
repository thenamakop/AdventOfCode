# A list of frequency changes, starting from 0. Part 1 is where we end up after
# all of them, which is just the sum.

with open("input.txt") as f:
    changes = [int(x) for x in f.read().split()]

assert sum([1, -2, 3, 1]) == 3

print("Part 1:", sum(changes))
