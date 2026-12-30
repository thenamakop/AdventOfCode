# Bags must hold other bags by colour. Read the rules into a dict of what each
# colour contains. Part 1 counts the colours that can end up holding a shiny gold
# bag, by asking each one recursively. Part 2 counts how many bags one shiny gold
# bag needs inside it, again recursively.

import re
from functools import cache

def parse(text):
    rules = {}
    for line in text.strip().split("\n"):
        # the bag named first, then the list of what goes inside it
        outer = line.split(" bags ")[0]
        rules[outer] = [(int(n), colour)
                        for n, colour in re.findall(r"(\d+) (\w+ \w+) bag", line)]
    return rules

def outside(rules):
    @cache
    def holds_gold(colour):
        # holds gold directly, or holds a bag that does
        return any(inner == "shiny gold" or holds_gold(inner)
                   for _, inner in rules[colour])

    return sum(map(holds_gold, rules))

def inside(rules, colour="shiny gold"):
    # count each bag inside, plus everything packed within it
    return sum(n * (1 + inside(rules, inner)) for n, inner in rules[colour])

example = parse("""
light red bags contain 1 bright white bag, 2 muted yellow bags.
dark orange bags contain 3 bright white bags, 4 muted yellow bags.
bright white bags contain 1 shiny gold bag.
muted yellow bags contain 2 shiny gold bags, 9 faded blue bags.
shiny gold bags contain 1 dark olive bag, 2 vibrant plum bags.
dark olive bags contain 3 faded blue bags, 4 dotted black bags.
vibrant plum bags contain 5 faded blue bags, 6 dotted black bags.
faded blue bags contain no other bags.
dotted black bags contain no other bags.
""")
assert outside(example) == 4
assert inside(example) == 32

nested = parse("""
shiny gold bags contain 2 dark red bags.
dark red bags contain 2 dark orange bags.
dark orange bags contain 2 dark yellow bags.
dark yellow bags contain 2 dark green bags.
dark green bags contain 2 dark blue bags.
dark blue bags contain 2 dark violet bags.
dark violet bags contain no other bags.
""")
assert inside(nested) == 126

with open("input.txt") as f:
    rules = parse(f.read())

print("Part 1:", outside(rules))
print("Part 2:", inside(rules))
