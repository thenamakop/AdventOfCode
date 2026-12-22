from collections import deque

def next_one(elves):
    circle = deque(range(1, elves + 1))
    while len(circle) > 1:
        circle.rotate(-1)
        circle.popleft()
    return circle[0]

assert next_one(5) == 3

with open("input.txt") as f:
    elves = int(f.read())

print("Part 1:", next_one(elves))
