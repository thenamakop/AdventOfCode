# Each lanternfish counts down the days until it spawns. At zero it goes back to
# 6 and a new fish starts at 8. Count the fish after some number of days.
# There are far too many to keep one by one, but they only come in nine timer
# values, so keep a count for each. A day shifts the counts down one place, and
# the fish at zero go to both 6 and 8. Part 1 runs 80 days and Part 2 runs 256.

def fish(timers, days):
    # counts[3] means: how many fish have 3 days left
    counts = [timers.count(i) for i in range(9)]
    for _ in range(days):
        # every timer drops by one, and the fish at 0 wrap round to 8 (the babies)
        counts = counts[1:] + counts[:1]
        # their parents start again at 6
        counts[6] += counts[8]
    return sum(counts)

example = [3, 4, 3, 1, 2]
assert fish(example, 18) == 26
assert fish(example, 80) == 5934
assert fish(example, 256) == 26984457539

with open("input.txt") as f:
    timers = [int(n) for n in f.read().split(",")]

print("Part 1:", fish(timers, 80))
print("Part 2:", fish(timers, 256))
