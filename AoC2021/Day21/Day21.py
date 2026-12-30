# Two pawns go round a track of spaces 1 to 10. On each turn a player rolls
# three times, moves that far and scores the space landed on. The die just counts
# 1, 2, 3 up to 100 and starts again. First to 1000 wins. Answer is the loser's
# score times the number of rolls.
# Just play it out. Counting spaces from 0 makes wrapping round a plain % 10.
# Part 2 uses a three sided die that splits the world on every roll, and 21
# wins. Three rolls only add up to 3 to 9, so count how many ways give each sum,
# and remember each position so it is only worked out once.

import re
from collections import Counter
from functools import cache
from itertools import product

def play(one, two):
    spots = [one - 1, two - 1]
    scores = [0, 0]
    rolls = 0
    turn = 0
    # take turns until someone reaches 1000
    while max(scores) < 1000:
        move = sum((rolls + i) % 100 + 1 for i in range(3))
        rolls += 3
        spots[turn] = (spots[turn] + move) % 10
        scores[turn] += spots[turn] + 1
        turn = 1 - turn
    return min(scores) * rolls

SUMS = Counter(map(sum, product((1, 2, 3), repeat=3)))

@cache
def wins(spot, other, score=0, other_score=0):
    # (wins for whoever moves now, wins for the one waiting)
    mine = theirs = 0
    # try every possible total, counting how often each one happens
    for move, ways in SUMS.items():
        landed = (spot + move) % 10
        total = score + landed + 1
        if total >= 21:
            mine += ways
        else:
            # now it is the other player's turn
            lose, win = wins(other, landed, other_score, total)
            mine += ways * win
            theirs += ways * lose
    return mine, theirs

assert play(4, 8) == 739785
assert wins(3, 7) == (444356092776315, 341960390180808)

with open("input.txt") as f:
    one, two = [int(n) for n in re.findall(r"position: (\d+)", f.read())]

print("Part 1:", play(one, two))
print("Part 2:", max(wins(one - 1, two - 1)))
