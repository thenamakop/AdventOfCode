# Each line is a rucksack, one letter per item, split into two equal halves.
# One letter shows up in both halves, so turn them into sets and see what they
# share. a to z are worth 1 to 26 and A to Z are worth 27 to 52.
# Part 2 is the same trick across three lines at a time, to find each group's
# badge.

from string import ascii_letters

def priority(*bags):
    # the one letter found in every bag
    common, = set.intersection(*map(set, bags))
    # its place in "abc...XYZ", counting from 1
    return ascii_letters.index(common) + 1

def halves(sacks):
    return sum(priority(s[:len(s) // 2], s[len(s) // 2:]) for s in sacks)

def badges(sacks):
    # step through the list three elves at a time
    return sum(priority(*sacks[i:i + 3]) for i in range(0, len(sacks), 3))

example = """vJrwpWtwJgWrhcsFMMfFFhFp
jqHRNqRjqzjGDLGLrsFMfFZSrLrFZsSL
PmmdzqPrVvPwwTWBwg
wMqvLMZHhHMvwLHjbvcjnnSBnvTQFn
ttgJtRGJQctTZtZT
CrZsJsPPZsGzwwsLwLmpwMDw""".split()
assert halves(example) == 157
assert badges(example) == 70

with open("input.txt") as f:
    sacks = f.read().split()

print("Part 1:", halves(sacks))
print("Part 2:", badges(sacks))
