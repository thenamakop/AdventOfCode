# Day 22: Sand Slabs
#
# Straight bricks are falling into a pile. Once they have all landed, which ones
# could be taken away without anything else dropping?
#
# Part 1: let them fall one at a time, lowest first, remembering how high the pile
# is over each ground square and which brick is on top there. That also tells us
# what each brick is resting on. A brick is only needed if something above rests
# on it and nothing else.
#
# Part 2: pull out one brick, then go up the pile. A brick falls if everything it
# was resting on has gone. Do that for every brick and add up how many fell.


def parse(text):
    bricks = []
    for line in text.strip().split("\n"):
        start, end = line.split("~")
        # x1, y1, z1, x2, y2, z2, the lower end comes first
        bricks.append([int(n) for n in (start + "," + end).split(",")])
    # lowest bricks land first
    return sorted(bricks, key=lambda brick: brick[2])


def settle(bricks):
    # for every ground square: how high the pile is and which brick is on top
    top = {}
    resting_on = []
    for i, (x1, y1, z1, x2, y2, z2) in enumerate(bricks):
        squares = [(x, y) for x in range(x1, x2 + 1) for y in range(y1, y2 + 1)]
        # it stops at the tallest thing anywhere underneath
        floor = max(top[s][0] if s in top else 0 for s in squares)
        resting_on.append({top[s][1] for s in squares
                           if s in top and top[s][0] == floor})
        for s in squares:
            top[s] = (floor + z2 - z1 + 1, i)
    return resting_on


def safe_to_remove(resting_on):
    # bricks that are the only support of something
    needed = {min(below) for below in resting_on if len(below) == 1}
    return len(resting_on) - len(needed)


def chain_reaction(resting_on):
    total = 0
    for first in range(len(resting_on)):
        gone = {first}
        # bricks are in landing order, so supports always get looked at first
        for i in range(first + 1, len(resting_on)):
            below = resting_on[i]
            # nothing below means it sits on the ground and stays put
            if below and below <= gone:
                gone.add(i)
        # the one we pulled out does not count as falling
        total += len(gone) - 1
    return total


example = """
1,0,1~1,2,1
0,0,2~2,0,2
0,2,3~2,2,3
0,0,4~0,2,4
2,0,5~2,2,5
0,1,6~2,1,6
1,1,8~1,1,9
"""

assert safe_to_remove(settle(parse(example))) == 5
assert chain_reaction(settle(parse(example))) == 7

with open("input.txt") as f:
    resting_on = settle(parse(f.read()))

print("Part 1:", safe_to_remove(resting_on))
print("Part 2:", chain_reaction(resting_on))
