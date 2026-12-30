# Part 1 keeps the circle in a deque: pass over one elf, remove the next.
# Part 2 removes the elf straight across, so hold the circle as two halves; the
# victim is then always at the front of the second one.

from collections import deque

def next_one(elves):
    circle = deque(range(1, elves + 1))
    while len(circle) > 1:
        # skip the elf whose turn it is, then remove the one after
        circle.rotate(-1)
        circle.popleft()
    return circle[0]

# keep the circle as two halves, so the elf across is always right[0]
def across(elves):
    left = deque(range(1, elves // 2 + 1))
    right = deque(range(elves // 2 + 1, elves + 1))
    while len(left) + len(right) > 1:
        # the elf opposite is out of the game
        right.popleft()
        if left:
            right.append(left.popleft())
        # move elves across so the two halves stay balanced
        while len(left) < (len(left) + len(right)) // 2:
            left.append(right.popleft())
    return (left or right)[0]

assert next_one(5) == 3
assert across(5) == 2

with open("input.txt") as f:
    elves = int(f.read())

print("Part 1:", next_one(elves))
print("Part 2:", across(elves))
