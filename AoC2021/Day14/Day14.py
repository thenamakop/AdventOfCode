# A string of letters grows: every step, each neighbouring pair gets a new letter
# pushed in between, chosen by a rule. After some steps, take the count of the
# most common letter minus the count of the rarest.
# The string gets huge, but the order doesn't matter, only how many of each pair
# there are. A rule AB -> C turns every AB into an AC and a CB, and adds one C.
# Part 1 does 10 steps and Part 2 does 40, which this handles just as quickly.

from collections import Counter

def parse(text):
    start, lines = text.strip().split("\n\n")
    rules = dict(line.split(" -> ") for line in lines.split("\n"))
    return start, rules

def spread(start, rules, steps):
    # count the neighbouring pairs instead of building the long string
    pairs = Counter(a + b for a, b in zip(start, start[1:]))
    letters = Counter(start)
    for _ in range(steps):
        grown = Counter()
        for pair, count in pairs.items():
            # one pair becomes two, with the new letter in the middle
            new = rules[pair]
            grown[pair[0] + new] += count
            grown[new + pair[1]] += count
            letters[new] += count
        pairs = grown
    return max(letters.values()) - min(letters.values())

example = """NNCB

CH -> B
HH -> N
CB -> H
NH -> C
HB -> C
HC -> B
HN -> C
NN -> C
BH -> H
NC -> B
NB -> B
BN -> B
BB -> N
BC -> B
CC -> N
CN -> C"""
assert spread(*parse(example), 10) == 1588
assert spread(*parse(example), 40) == 2188189693529

with open("input.txt") as f:
    start, rules = parse(f.read())

print("Part 1:", spread(start, rules, 10))
print("Part 2:", spread(start, rules, 40))
