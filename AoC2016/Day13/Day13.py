# Walls come from a formula, so the maze is worked out as we go. Breadth first
# search grows one step at a time from 1,1.
# Part 1 is the step where the goal shows up, part 2 counts every square reached
# within 50 steps.

from itertools import islice

def is_open(x, y, fav):
    n = x * x + 3 * x + 2 * x * y + y + y * y + fav
    # an even number of 1s in binary means open space, odd means wall
    return bin(n).count("1") % 2 == 0

# yields the new squares reached after 0 steps, 1 step, 2 steps...
def rings(fav):
    seen = {(1, 1)}
    # start in the top left corner and spread outwards
    todo = [(1, 1)]
    while todo:
        yield todo
        nxt = []
        # step to each open neighbour we have not been to
        for x, y in todo:
            for a, b in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if a >= 0 and b >= 0 and (a, b) not in seen and is_open(a, b, fav):
                    seen.add((a, b))
                    nxt.append((a, b))
        todo = nxt

def steps_to(goal, fav):
    return next(steps for steps, ring in enumerate(rings(fav)) if goal in ring)

def reachable(limit, fav):
    return sum(map(len, islice(rings(fav), limit + 1)))

assert steps_to((7, 4), 10) == 11
assert reachable(0, 10) == 1
# from 1,1 in the example only 0,1 and 1,2 are open
assert reachable(1, 10) == 3

with open("input.txt") as f:
    fav = int(f.read())

print("Part 1:", steps_to((31, 39), fav))
print("Part 2:", reachable(50, fav))
