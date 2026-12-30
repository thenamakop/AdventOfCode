# A marble game played in a circle, and we want the winning score. A deque works
# as the circle: rotate it so the current marble is always at the right end, and
# every move is then just a rotate plus an append or pop.
# Part 2 is the same game with a hundred times more marbles, which is why the
# moves need to be that cheap.

from collections import deque

def high_score(players, last):
    circle = deque([0])
    scores = [0] * players
    for marble in range(1, last + 1):
        # every 23rd marble scores instead of being placed
        if marble % 23 == 0:
            # go back seven marbles and take that one
            circle.rotate(7)
            scores[marble % players] += marble + circle.pop()
            circle.rotate(-1)
        else:
            circle.rotate(-1)
            circle.append(marble)
    return max(scores)

assert high_score(9, 25) == 32
assert high_score(10, 1618) == 8317
assert high_score(13, 7999) == 146373
assert high_score(17, 1104) == 2764
assert high_score(21, 6111) == 54718
assert high_score(30, 5807) == 37305

with open("input.txt") as f:
    words = f.read().split()
players, last = int(words[0]), int(words[6])

print("Part 1:", high_score(players, last))
print("Part 2:", high_score(players, last * 100))
