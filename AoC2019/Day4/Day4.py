# Count the six digit passwords in a range whose digits never go down and that
# have the same digit twice in a row. Since the digits never fall, equal ones
# are always next to each other, so counting each digit is enough.
# Part 2 wants at least one digit that appears exactly twice.

from collections import Counter

def rising(number):
    digits = str(number)
    # digits never go down when reading left to right
    return list(digits) == sorted(digits)

def valid(number):
    return rising(number) and max(Counter(str(number)).values()) >= 2

def strict(number):
    # part 2: some digit must appear exactly twice, not three or more times
    return rising(number) and 2 in Counter(str(number)).values()

assert valid(111111) and not valid(223450) and not valid(123789)
assert strict(112233) and not strict(123444) and strict(111122)

with open("input.txt") as f:
    low, high = map(int, f.read().split("-"))

numbers = range(low, high + 1)
print("Part 1:", sum(map(valid, numbers)))
print("Part 2:", sum(map(strict, numbers)))
