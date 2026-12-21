import re

def parse(text):
    return [tuple(map(int, re.findall(r"\d+", line))) for line in text.strip().splitlines()]

def distance(deer, t):
    speed, fly, rest = deer
    full, left = divmod(t, fly + rest)
    return speed * (full * fly + min(left, fly))

assert distance((14, 10, 127), 1000) == 1120
assert distance((16, 11, 162), 1000) == 1056

with open("input.txt") as f:
    deer = parse(f.read())

print("Part 1:", max(distance(d, 2503) for d in deer))
