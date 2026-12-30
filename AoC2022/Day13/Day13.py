# Day 13: Distress Signal
#
# Each line is a list that can hold numbers or more lists, and they come in
# pairs. We have to say which pairs are already in the right order.
#
# Part 1: write one compare function that follows the puzzle's rules, calling
# itself for lists inside lists. Add up the positions of the good pairs.
# The lines look exactly like JSON, so json.loads turns them into lists for us.
#
# Part 2: we only care where the two divider packets end up, so there is no
# need to sort everything. Count how many packets are smaller than each one.

import json


def compare(left, right):
    # -1 means right order, 1 means wrong order, 0 means can't tell yet
    if isinstance(left, int) and isinstance(right, int):
        return (left > right) - (left < right)

    # a lone number next to a list gets wrapped up in a list of its own
    if isinstance(left, int):
        left = [left]
    if isinstance(right, int):
        right = [right]

    for a, b in zip(left, right):
        result = compare(a, b)
        if result != 0:
            return result

    # everything matched so far, so whoever runs out first is the smaller one
    return compare(len(left), len(right))


def parse(text):
    return [json.loads(line) for line in text.split()]


def good_pairs(packets):
    total = 0
    for i in range(0, len(packets), 2):
        if compare(packets[i], packets[i + 1]) == -1:
            # pairs are counted from 1
            total += i // 2 + 1
    return total


def decoder_key(packets):
    # +1 because counting starts at 1
    first = 1 + sum(compare(p, [[2]]) == -1 for p in packets)
    # +2 because the [[2]] divider sits in front of [[6]] as well
    second = 2 + sum(compare(p, [[6]]) == -1 for p in packets)
    return first * second


example = parse("""
[1,1,3,1,1]
[1,1,5,1,1]

[[1],[2,3,4]]
[[1],4]

[9]
[[8,7,6]]

[[4,4],4,4]
[[4,4],4,4,4]

[7,7,7,7]
[7,7,7]

[]
[3]

[[[]]]
[[]]

[1,[2,[3,[4,[5,6,7]]]],8,9]
[1,[2,[3,[4,[5,6,0]]]],8,9]
""")

assert good_pairs(example) == 13
assert decoder_key(example) == 140

with open("input.txt") as f:
    packets = parse(f.read())

print("Part 1:", good_pairs(packets))
print("Part 2:", decoder_key(packets))
