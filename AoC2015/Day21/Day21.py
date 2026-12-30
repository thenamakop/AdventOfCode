# The shop is tiny, so try every legal loadout: one weapon, maybe one armor, up
# to two rings.
# The fight has no randomness, so don't simulate it. Compare how many turns each
# side needs to kill the other.
# Part 1 is the cheapest win, part 2 the priciest loss.

import re
from itertools import combinations, product

weapons = [(8, 4, 0), (10, 5, 0), (25, 6, 0), (40, 7, 0), (74, 8, 0)]
armors = [(0, 0, 0), (13, 0, 1), (31, 0, 2), (53, 0, 3), (75, 0, 4), (102, 0, 5)]
rings = [(25, 1, 0), (50, 2, 0), (100, 3, 0), (20, 0, 1), (40, 0, 2), (80, 0, 3)]

def wins(me, boss):
    hp, dmg, arm = me
    bhp, bdmg, barm = boss
    # every blow does at least 1 damage
    hit = max(1, dmg - barm)
    taken = max(1, bdmg - arm)
    # -(-a // b) rounds up; going first means a tie is mine
    # we win if the boss falls in no more turns than we would
    return -(-bhp // hit) <= -(-hp // taken)

def loadouts():
    ringsets = [c for n in range(3) for c in combinations(rings, n)]
    # every possible shopping basket: its cost, damage and armour
    for weapon, armor, rs in product(weapons, armors, ringsets):
        yield tuple(map(sum, zip(weapon, armor, *rs)))

assert wins((8, 5, 5), (12, 7, 2))

with open("input.txt") as f:
    boss = tuple(map(int, re.findall(r"\d+", f.read())))

print("Part 1:", min(c for c, d, a in loadouts() if wins((100, d, a), boss)))
print("Part 2:", max(c for c, d, a in loadouts() if not wins((100, d, a), boss)))
