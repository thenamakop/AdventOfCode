# Each number after a preamble should be the sum of two different numbers among
# the few before it. Part 1 finds the first that isn't. Part 2 finds a run of
# neighbours adding up to that number, with a sliding window since everything is
# positive, and adds the run's smallest and largest.

from itertools import combinations

def first_invalid(numbers, size):
    for i in range(size, len(numbers)):
        # is this number the sum of two recent ones?
        if numbers[i] not in {a + b for a, b in combinations(numbers[i - size:i], 2) if a != b}:
            return numbers[i]

def weakness(numbers, target):
    start = total = 0
    for end, number in enumerate(numbers):
        total += number
        # too big: drop numbers from the front of the run
        while total > target:
            total -= numbers[start]
            start += 1
        if total == target and end > start:
            run = numbers[start:end + 1]
            return min(run) + max(run)

example = [35, 20, 15, 25, 47, 40, 62, 55, 65, 95,
           102, 117, 150, 182, 127, 219, 299, 277, 309, 576]
assert first_invalid(example, 5) == 127
assert weakness(example, 127) == 62

with open("input.txt") as f:
    numbers = [int(line) for line in f]

invalid = first_invalid(numbers, 25)
print("Part 1:", invalid)
print("Part 2:", weakness(numbers, invalid))
