# A map of asteroids, and we want the one that can see the most others. Two sit on
# the same line of sight when the step between them reduces to the same smallest
# step, so for each asteroid count the different reduced steps.
# Part 2 spins a laser clockwise from straight up, taking out the nearest
# asteroid in each direction once per turn. Sort by (turn, angle) and take the
# 200th, written as x * 100 + y.

from math import atan2, gcd, tau

def parse(text):
    return [(x, y) for y, line in enumerate(text.split())
            for x, c in enumerate(line) if c == "#"]

def directions(rocks, home):
    seen = {}
    for x, y in rocks:
        dx, dy = x - home[0], y - home[1]
        if dx or dy:
            # shrink the gap to its simplest form, so rocks in a straight line look the same
            step = gcd(dx, dy)
            seen.setdefault((dx // step, dy // step), []).append((step, x, y))
    return seen

def station(rocks):
    # the best spot is the one that sees the most different directions
    best = max(rocks, key=lambda r: len(directions(rocks, r)))
    return best, len(directions(rocks, best))

def vaporised(rocks, home):
    order = []
    for (dx, dy), line in directions(rocks, home).items():
        # which way the laser points to hit this rock
        angle = atan2(dx, -dy) % tau  # zero is up, growing clockwise
        # nearer rocks get zapped first; hidden ones wait for the next spin
        for turn, (_, x, y) in enumerate(sorted(line)):
            order.append((turn, angle, x, y))
    return [(x, y) for *_, x, y in sorted(order)]

assert station(parse(".#..# ..... ##### ....# ...##")) == ((3, 4), 8)

big = parse("""
.#..##.###...####### ##.############..##. .#.######.########.# .###.#######.####.#.
#####.##.#.##.###.## ..#####..#.######### #################### #.####....###.#.#.##
##.################# #####.##.###..####.. ..######..##.####### ####.##.####...##..#
.#####..#.######.### ##...#.##########... #.##########.####### .####.#.###.###.#.##
....##.##.###..##### .#.#.###########.### #.#.#.#####.####.### ###.##.####.##.#..##
""")
assert station(big) == ((11, 13), 210)
order = vaporised(big, (11, 13))
assert [order[n - 1] for n in (1, 2, 3, 10, 20, 50)] == [(11, 12), (12, 1), (12, 2), (12, 8),
                                                       (16, 0), (16, 9)]
assert [order[n - 1] for n in (100, 199, 200, 201, 299)] == [(10, 16), (9, 6), (8, 2),
                                                           (10, 9), (11, 1)]
assert len(order) == 299

with open("input.txt") as f:
    rocks = parse(f.read())

home, visible = station(rocks)
x, y = vaporised(rocks, home)[199]
print("Part 1:", visible)
print("Part 2:", x * 100 + y)
