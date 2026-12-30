# Now the order of choices matters, so search game states. A priority queue keyed
# on mana spent (Dijkstra) means the first win popped is the cheapest.
# One loop iteration is my turn plus the boss turn, with effects ticking at the
# start of each.
# Part 2 takes 1 hp from me before each of my turns.

import re
from heapq import heappush, heappop

# name: cost, damage, heal
spells = {"missile": (53, 4, 0), "drain": (73, 2, 2), "shield": (113, 0, 0),
          "poison": (173, 0, 0), "recharge": (229, 0, 0)}

def tick(mana, boss, shield, poison, recharge):
    # effects that are still running act first
    if poison:
        boss -= 3
    if recharge:
        mana += 101
    armor = 7 if shield else 0
    return mana, boss, max(0, shield - 1), max(0, poison - 1), max(0, recharge - 1), armor

def least_mana(hp, mana, boss, attack, hard=0):
    queue = [(0, hp, mana, boss, 0, 0, 0)]
    seen = set()
    while queue:
        # always look at the cheapest situation next
        spent, *state = heappop(queue)
        if tuple(state) in seen:
            continue
        seen.add(tuple(state))
        hp, mana, boss, shield, poison, recharge = state

        # my turn
        if boss > 0:
            hp -= hard
            if hp <= 0:
                continue
        mana, boss, shield, poison, recharge, _ = tick(mana, boss, shield, poison, recharge)
        if boss <= 0:
            return spent
        # try casting each spell we can afford that is not already running
        for name, (cost, damage, heal) in spells.items():
            active = {"shield": shield, "poison": poison, "recharge": recharge}.get(name)
            if cost > mana or active:
                continue
            s = 6 if name == "shield" else shield
            p = 6 if name == "poison" else poison
            r = 5 if name == "recharge" else recharge

            # boss turn
            m, b, s, p, r, armor = tick(mana - cost, boss - damage, s, p, r)
            if b <= 0:
                heappush(queue, (spent + cost, hp, m, 0, 0, 0, 0))
                continue
            h = hp + heal - max(1, attack - armor)
            # only keep this future if we survive the boss's hit
            if h > 0:
                heappush(queue, (spent + cost, h, m, b, s, p, r))

assert least_mana(10, 250, 13, 8) == 226
assert least_mana(10, 250, 14, 8) == 641

with open("input.txt") as f:
    boss, attack = map(int, re.findall(r"\d+", f.read()))

print("Part 1:", least_mana(50, 500, boss, attack))
print("Part 2:", least_mana(50, 500, boss, attack, hard=1))
