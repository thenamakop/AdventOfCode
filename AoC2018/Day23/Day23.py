# Nanobots floating in a cave, each reaching every point within some Manhattan
# distance. Take the one with the biggest reach and count how many bots it can
# reach.

import re

def parse(text):
    return [tuple(map(int, re.findall(r"-?\d+", line))) for line in text.strip().split("\n")]

def strongest_reaches(bots):
    x, y, z, r = max(bots, key=lambda b: b[3])
    return sum(abs(a - x) + abs(b - y) + abs(c - z) <= r for a, b, c, _ in bots)

assert strongest_reaches(parse("""pos=<0,0,0>, r=4
pos=<1,0,0>, r=1
pos=<4,0,0>, r=3
pos=<0,2,0>, r=1
pos=<0,5,0>, r=3
pos=<0,0,3>, r=1
pos=<1,1,1>, r=1
pos=<1,1,2>, r=1
pos=<1,3,1>, r=1""")) == 7

with open("input.txt") as f:
    bots = parse(f.read())

print("Part 1:", strongest_reaches(bots))
