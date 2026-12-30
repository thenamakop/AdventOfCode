# No need to simulate the distance second by second: count the full fly+rest
# cycles, then add whatever flying fits in the leftover time.
# Part 2 scores every second, so ask for everyone's distance at each second and
# give a point to whoever is ahead (ties all score).

import re

def parse(text):
    return [tuple(map(int, re.findall(r"\d+", line))) for line in text.strip().splitlines()]

def distance(deer, t):
    # each reindeer flies fast for a bit, then has to rest
    speed, fly, rest = deer
    # whole fly-and-rest rounds, then whatever time is left over
    full, left = divmod(t, fly + rest)
    return speed * (full * fly + min(left, fly))

def points(deer, t):
    score = [0] * len(deer)
    # after each second, whoever is in front gets a point
    for sec in range(1, t + 1):
        dist = [distance(d, sec) for d in deer]
        lead = max(dist)
        for i, x in enumerate(dist):
            if x == lead:
                score[i] += 1
    return score

assert distance((14, 10, 127), 1000) == 1120
assert distance((16, 11, 162), 1000) == 1056
assert points([(14, 10, 127), (16, 11, 162)], 1000) == [312, 689]

with open("input.txt") as f:
    deer = parse(f.read())

print("Part 1:", max(distance(d, 2503) for d in deer))
print("Part 2:", max(points(deer, 2503)))
