# Chain joltage adapters, each able to step up by one to three jolts. Part 1 uses
# all of them, so just sort and count the gaps of one and three. Part 2 counts
# every working chain: the ways to reach a rating are the ways to reach the three
# ratings below it, added together.

from collections import Counter

def gaps(adapters):
    # start at the wall socket and end 3 above the biggest adapter
    chain = [0] + sorted(adapters)
    chain.append(chain[-1] + 3)
    steps = Counter(b - a for a, b in zip(chain, chain[1:]))
    return steps[1] * steps[3]

def arrangements(adapters):
    ways = Counter({0: 1})
    for rating in sorted(adapters):
        # routes to this adapter = routes to the ones it can plug into
        ways[rating] = ways[rating - 1] + ways[rating - 2] + ways[rating - 3]
    return ways[max(adapters)]

small = [16, 10, 15, 5, 1, 11, 7, 19, 6, 12, 4]
large = [28, 33, 18, 42, 31, 14, 46, 20, 48, 47, 24, 23, 49, 45, 19, 38,
         39, 11, 1, 32, 25, 35, 8, 17, 7, 9, 4, 2, 34, 10, 3]
assert gaps(small) == 35
assert gaps(large) == 220
assert arrangements(small) == 8
assert arrangements(large) == 19208

with open("input.txt") as f:
    adapters = [int(line) for line in f]

print("Part 1:", gaps(adapters))
print("Part 2:", arrangements(adapters))
