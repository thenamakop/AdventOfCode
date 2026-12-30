# A warehouse of box IDs. The checksum is how many IDs have some letter exactly
# twice, times how many have some letter exactly three times. Counting the
# letters of each ID gives both at once.
# Part 2 wants the two IDs that differ in one place only. Knock out one position
# at a time: the first leftover that shows up twice is the answer.

from collections import Counter

def checksum(ids):
    counts = [set(Counter(box).values()) for box in ids]
    # count boxes with a doubled letter and with a tripled one, then multiply
    return sum(2 in c for c in counts) * sum(3 in c for c in counts)

def common_letters(ids):
    # try ignoring each letter position in turn
    for i in range(len(ids[0])):
        seen = set()
        for box in ids:
            # hide one letter and see if another box now looks the same
            rest = box[:i] + box[i + 1:]
            if rest in seen:
                return rest
            seen.add(rest)

example = ["abcdef", "bababc", "abbcde", "abcccd", "aabcdd", "abcdee", "ababab"]
assert checksum(example) == 12
example = ["abcde", "fghij", "klmno", "pqrst", "fguij", "axcye", "wvxyz"]
assert common_letters(example) == "fgij"

with open("input.txt") as f:
    ids = f.read().split()

assert len(ids) == len(set(ids))

print("Part 1:", checksum(ids))
print("Part 2:", common_letters(ids))
