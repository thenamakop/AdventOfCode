from collections import deque

def next_one(elves):
    circle = deque(range(1, elves + 1))
    while len(circle) > 1:
        circle.rotate(-1)
        circle.popleft()
    return circle[0]

# keep the circle as two halves, so the elf across is always right[0]
def across(elves):
    left = deque(range(1, elves // 2 + 1))
    right = deque(range(elves // 2 + 1, elves + 1))
    while len(left) + len(right) > 1:
        right.popleft()
        if left:
            right.append(left.popleft())
        while len(left) < (len(left) + len(right)) // 2:
            left.append(right.popleft())
    return (left or right)[0]

assert next_one(5) == 3
assert across(5) == 2

with open("input.txt") as f:
    elves = int(f.read())

print("Part 1:", next_one(elves))
print("Part 2:", across(elves))
