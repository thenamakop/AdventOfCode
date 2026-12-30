# Elves and goblins fight it out in a cave, each unit moving toward the nearest
# enemy and then hitting the weakest one next to it. It is a straight simulation
# where all the care goes into ties: they are always broken in reading order,
# which sorting (row, column) pairs gives for free. The answer is the number of
# full rounds times the hit points left.
# Part 2 wants the weakest elf attack that wins without losing a single elf, so
# count upward from 4 and drop each fight as soon as an elf dies.

def around(spot):
    y, x = spot
    return (y - 1, x), (y, x - 1), (y, x + 1), (y + 1, x)

def next_step(start, goals, open_squares):
    # widen the search one step at a time, remembering for every square the
    # earliest (in reading order) first step that reaches it
    frontier = {start: None}
    seen = {start}
    while frontier:
        reached = {}
        for spot, first in frontier.items():
            for near in around(spot):
                if near in open_squares and near not in seen:
                    step = first or near
                    reached[near] = min(step, reached.get(near, step))
        found = goals & reached.keys()
        if found:
            return reached[min(found)]
        seen |= reached.keys()
        frontier = reached
    return None

def fight(text, elf_power=3, no_losses=False):
    floor, units = set(), {}
    for y, line in enumerate(text.split()):
        for x, c in enumerate(line):
            if c != "#":
                floor.add((y, x))
            if c in "EG":
                units[y, x] = {"kind": c, "hp": 200}

    rounds = 0
    while True:
        for spot, unit in sorted(units.items()):
            if units.get(spot) is not unit:  # died before its turn
                continue
            # nobody left to fight means the battle is over
            enemies = [p for p, other in units.items() if other["kind"] != unit["kind"]]
            if not enemies:
                return rounds * sum(u["hp"] for u in units.values())

            in_range = {near for p in enemies for near in around(p)}
            # not next to an enemy yet, so take one step closer
            if spot not in in_range:
                # find the first step towards the closest enemy
                step = next_step(spot, in_range, floor - units.keys())
                if step:
                    del units[spot]
                    units[step] = unit
                    spot = step

            targets = [p for p in around(spot) if p in units and units[p]["kind"] != unit["kind"]]
            # hit the weakest neighbour
            if targets:
                target = min(targets, key=lambda p: (units[p]["hp"], p))
                units[target]["hp"] -= elf_power if unit["kind"] == "E" else 3
                if units[target]["hp"] <= 0:
                    if no_losses and units[target]["kind"] == "E":
                        return None
                    del units[target]
        rounds += 1

def rescue(text):
    power = 4
    # give the elves more strength until none of them die
    while (outcome := fight(text, power, True)) is None:
        power += 1
    return outcome

assert rescue("""
####### #.G...# #...EG# #.#.#G# #..G#E# #.....# #######""") == 4988
assert rescue("""
####### #E..EG# #.#G.E# #E.##E# #G..#.# #..E#.# #######""") == 31284
assert rescue("""
####### #E.G#.# #.#G..# #G.#.G# #G..#.# #...E.# #######""") == 3478
assert rescue("""
####### #.E...# #.#..G# #.###.# #E#G#G# #...#G# #######""") == 6474
assert rescue("""
######### #G......# #.E.#...# #..##..G# #...##..# #...#...# #.G...G.# #.....G.# #########""") == 1140

assert fight("""
####### #.G...# #...EG# #.#.#G# #..G#E# #.....# #######""") == 27730
assert fight("""
####### #G..#E# #E#E.E# #G.##.# #...#E# #...E.# #######""") == 36334
assert fight("""
####### #E..EG# #.#G.E# #E.##E# #G..#.# #..E#.# #######""") == 39514
assert fight("""
####### #E.G#.# #.#G..# #G.#.G# #G..#.# #...E.# #######""") == 27755
assert fight("""
####### #.E...# #.#..G# #.###.# #E#G#G# #...#G# #######""") == 28944
assert fight("""
######### #G......# #.E.#...# #..##..G# #...##..# #...#...# #.G...G.# #.....G.# #########""") == 18740

with open("input.txt") as f:
    cave = f.read()

print("Part 1:", fight(cave))
print("Part 2:", rescue(cave))
