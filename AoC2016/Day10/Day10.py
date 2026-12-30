# Keep a list of bots holding two chips and process them until none are left,
# noting who compared which pair. A bot that receives its second chip joins the
# list. Part 2 multiplies what ended up in outputs 0, 1 and 2.

from collections import defaultdict
from math import prod

def run(lines):
    chips = defaultdict(list)
    rules = {}
    for line in lines:
        w = line.split()
        # a chip handed to a bot at the start
        if w[0] == "value":
            chips["bot", int(w[5])].append(int(w[1]))
        else:
            rules["bot", int(w[1])] = (w[5], int(w[6])), (w[10], int(w[11]))

    seen = {}
    ready = [bot for bot in rules if len(chips[bot]) == 2]
    while ready:
        bot = ready.pop()
        # this bot compares its two chips and passes them on
        low, high = sorted(chips[bot])
        seen[low, high] = bot[1]
        chips[bot] = []
        # hand the low chip one way and the high chip the other
        for target, chip in zip(rules[bot], (low, high)):
            chips[target].append(chip)
            if target[0] == "bot" and len(chips[target]) == 2:
                ready.append(target)
    return seen, chips

example = """value 5 goes to bot 2
bot 2 gives low to bot 1 and high to bot 0
value 3 goes to bot 1
bot 1 gives low to output 1 and high to bot 0
bot 0 gives low to output 2 and high to output 0
value 2 goes to bot 2"""
seen, chips = run(example.splitlines())
assert seen[2, 5] == 2
assert [chips["output", i] for i in range(3)] == [[5], [2], [3]]

with open("input.txt") as f:
    seen, chips = run(f.read().splitlines())

print("Part 1:", seen[17, 61])
print("Part 2:", prod(chips["output", i][0] for i in range(3)))
