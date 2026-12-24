# A warehouse of box IDs. The checksum is how many IDs have some letter exactly
# twice, times how many have some letter exactly three times. Counting the
# letters of each ID gives both at once.

from collections import Counter

def checksum(ids):
    counts = [set(Counter(box).values()) for box in ids]
    return sum(2 in c for c in counts) * sum(3 in c for c in counts)

example = ["abcdef", "bababc", "abbcde", "abcccd", "aabcdd", "abcdee", "ababab"]
assert checksum(example) == 12

with open("input.txt") as f:
    ids = f.read().split()

print("Part 1:", checksum(ids))
