# Day 8: Haunted Wasteland
#
# A list of left/right turns, and a network where every node has a left and a
# right neighbour. Keep following the turns, starting over when they run out.
#
# Part 1: walk from AAA and count the steps to ZZZ.
#
# Part 2: one ghost starts on every node ending in A, and they all have to stand
# on a Z at the same moment. Walking them together would take trillions of steps,
# so time each one alone and take the lowest common multiple.

import re
from itertools import cycle
from math import lcm


def parse(text):
    turns, block = text.strip().split("\n\n")
    network = {}
    for line in block.split("\n"):
        # the three names on the line, without the brackets and commas
        node, left, right = re.findall(r"\w+", line)
        network[node] = {"L": left, "R": right}
    return turns, network


def steps_to(node, turns, network, ending):
    # cycle() hands out the turns again and again forever
    for steps, turn in enumerate(cycle(turns), 1):
        node = network[node][turn]
        if node.endswith(ending):
            return steps


def ghost_steps(turns, network):
    # shortcut: this assumes a ghost that needs n steps to reach its Z is back on
    # it every n steps after that. The puzzle inputs are built that way, a map
    # drawn by hand might not be
    return lcm(*(steps_to(node, turns, network, "Z")
                 for node in network if node.endswith("A")))


example = """
RL

AAA = (BBB, CCC)
BBB = (DDD, EEE)
CCC = (ZZZ, GGG)
DDD = (DDD, DDD)
EEE = (EEE, EEE)
GGG = (GGG, GGG)
ZZZ = (ZZZ, ZZZ)
"""

looping = """
LLR

AAA = (BBB, BBB)
BBB = (AAA, ZZZ)
ZZZ = (ZZZ, ZZZ)
"""

ghosts = """
LR

11A = (11B, XXX)
11B = (XXX, 11Z)
11Z = (11B, XXX)
22A = (22B, XXX)
22B = (22C, 22C)
22C = (22Z, 22Z)
22Z = (22B, 22B)
XXX = (XXX, XXX)
"""

assert steps_to("AAA", *parse(example), "ZZZ") == 2
assert steps_to("AAA", *parse(looping), "ZZZ") == 6
assert ghost_steps(*parse(ghosts)) == 6

with open("input.txt") as f:
    turns, network = parse(f.read())

print("Part 1:", steps_to("AAA", turns, network, "ZZZ"))
print("Part 2:", ghost_steps(turns, network))
