# Two armies of unit groups take turns picking targets and hitting each other
# until one side is gone. Just play out the rules as written and count the
# units the winner has left.
# Part 2 boosts the immune system's attack. More boost does not always mean a
# better result, so try 1, 2, 3 and so on until it wins. A fight where nobody
# can lose another unit is a draw, not a win.

import re

LINE = r"(\d+) units each with (\d+) hit points (?:\((.*)\) )?with an attack that does (\d+) (\w+) damage at initiative (\d+)"

def parse(text):
    groups = []
    for side, block in enumerate(text.strip().split("\n\n")):
        for line in block.split("\n")[1:]:
            units, hp, traits, attack, kind, initiative = re.match(LINE, line).groups()
            group = {"side": side, "units": int(units), "hp": int(hp), "attack": int(attack),
                     "kind": kind, "initiative": int(initiative), "weak": [], "immune": []}
            for part in (traits or "").split("; "):
                if part:
                    what, _, names = part.partition(" to ")
                    group[what] = names.split(", ")
            groups.append(group)
    return groups

def power(g):
    return g["units"] * g["attack"]

def damage(attacker, defender):
    if attacker["kind"] in defender["immune"]:
        return 0
    return power(attacker) * (2 if attacker["kind"] in defender["weak"] else 1)

# returns the winning side (None for a draw) and the units still standing
def fight(groups, boost=0):
    groups = [dict(g, attack=g["attack"] + (boost if g["side"] == 0 else 0)) for g in groups]
    while len({g["side"] for g in groups}) == 2:
        # first everyone picks who to attack
        targets = {}
        taken = set()
        for i in sorted(range(len(groups)), key=lambda i: (-power(groups[i]), -groups[i]["initiative"])):
            me = groups[i]
            options = [(damage(me, g), power(g), g["initiative"], j) for j, g in enumerate(groups)
                       if g["side"] != me["side"] and j not in taken and damage(me, g)]
            if options:
                targets[i] = max(options)[3]
                taken.add(targets[i])

        # then they all attack in turn
        killed = 0
        for i in sorted(targets, key=lambda i: -groups[i]["initiative"]):
            attacker, defender = groups[i], groups[targets[i]]
            if attacker["units"] > 0:
                # only whole units die
                lost = min(defender["units"], damage(attacker, defender) // defender["hp"])
                defender["units"] -= lost
                killed += lost
        if not killed:  # nobody can hurt anybody any more
            break
        groups = [g for g in groups if g["units"] > 0]

    sides = {g["side"] for g in groups}
    winner = sides.pop() if len(sides) == 1 else None
    return winner, sum(g["units"] for g in groups)

def smallest_boost(groups):
    boost = 1
    while True:
        winner, left = fight(groups, boost)
        # the immune system finally won
        if winner == 0:
            return left
        boost += 1

example = parse("""Immune System:
17 units each with 5390 hit points (weak to radiation, bludgeoning) with an attack that does 4507 fire damage at initiative 2
989 units each with 1274 hit points (immune to fire; weak to bludgeoning, slashing) with an attack that does 25 slashing damage at initiative 3

Infection:
801 units each with 4706 hit points (weak to radiation) with an attack that does 116 bludgeoning damage at initiative 1
4485 units each with 2961 hit points (immune to radiation; weak to fire, cold) with an attack that does 12 slashing damage at initiative 4""")
assert fight(example) == (1, 5216)
assert fight(example, 1570) == (0, 51)

with open("input.txt") as f:
    army = parse(f.read())

print("Part 1:", fight(army)[1])
print("Part 2:", smallest_boost(army))
