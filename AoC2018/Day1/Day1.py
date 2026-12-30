# A list of frequency changes, starting from 0. Part 1 is where we end up after
# all of them, which is just the sum.
# Part 2 loops the list over and over until some total comes up a second time,
# so keep a set of the totals seen so far.

from itertools import accumulate, cycle

def first_repeat(changes):
    seen = {0}
    # go round the list again and again, keeping a running total
    for total in accumulate(cycle(changes)):
        # we have landed on this total before
        if total in seen:
            return total
        seen.add(total)

with open("input.txt") as f:
    changes = [int(x) for x in f.read().split()]

assert sum([1, -2, 3, 1]) == 3
assert first_repeat([1, -2, 3, 1]) == 2
assert first_repeat([1, -1]) == 0
assert first_repeat([3, 3, 4, -2, -4]) == 10
assert first_repeat([-6, 3, 8, 5, -6]) == 5
assert first_repeat([7, 7, -2, -7, -4]) == 14

print("Part 1:", sum(changes))
print("Part 2:", first_repeat(changes))
