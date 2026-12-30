# Count the passwords that obey their own rule. Each line is two numbers, a
# letter and a password. Part 1 reads the numbers as how often the letter may
# appear. Part 2 reads them as two positions, counted from one, and exactly one
# of those must hold the letter.

import re

def parse(line):
    # pull the two numbers, the letter and the password apart
    low, high, letter, password = re.match(r"(\d+)-(\d+) (\w): (\w+)", line).groups()
    return int(low), int(high), letter, password

def by_count(low, high, letter, password):
    return low <= password.count(letter) <= high

def by_position(first, second, letter, password):
    # one spot or the other has the letter, but not both
    return (password[first - 1] == letter) != (password[second - 1] == letter)

example = [parse(line) for line in ["1-3 a: abcde", "1-3 b: cdefg", "2-9 c: ccccccccc"]]
assert sum(by_count(*p) for p in example) == 2
assert sum(by_position(*p) for p in example) == 1

with open("input.txt") as f:
    policies = [parse(line) for line in f]

print("Part 1:", sum(by_count(*p) for p in policies))
print("Part 2:", sum(by_position(*p) for p in policies))
