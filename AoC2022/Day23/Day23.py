# Day 23: Unstable Diffusion
#
# A crowd of elves wants to spread out. Each round everyone who has a neighbour
# picks a direction to step, and only steps if nobody else picked the same spot.
#
# Part 1: play 10 rounds, then count the empty squares in the smallest box that
# holds all the elves. We only remember where the elves are, so the ground can
# go on forever.
#
# Part 2: keep playing until a whole round goes by with nobody moving, and say
# which round that was.


def parse(text):
    return {
        (x, y)
        for y, line in enumerate(text.strip().split("\n"))
        for x, char in enumerate(line)
        if char == "#"
    }


# the step, then the two diagonals that also have to be free
NORTH = ((0, -1), (-1, -1), (1, -1))
SOUTH = ((0, 1), (-1, 1), (1, 1))
WEST = ((-1, 0), (-1, -1), (-1, 1))
EAST = ((1, 0), (1, -1), (1, 1))

AROUND = [(dx, dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1) if dx or dy]


def one_round(elves, directions):
    # who wants to go where
    wanted = {}
    for x, y in elves:
        if not any((x + dx, y + dy) in elves for dx, dy in AROUND):
            continue  # plenty of room already, stay put
        for looks in directions:
            if not any((x + dx, y + dy) in elves for dx, dy in looks):
                dx, dy = looks[0]
                wanted.setdefault((x + dx, y + dy), []).append((x, y))
                break

    moved = set(elves)
    for spot, who in wanted.items():
        # two or more after the same square means none of them move
        if len(who) == 1:
            moved.remove(who[0])
            moved.add(spot)
    return moved


def empty_ground(elves):
    order = [NORTH, SOUTH, WEST, EAST]
    for _ in range(10):
        elves = one_round(elves, order)
        order = order[1:] + order[:1]  # first choice goes to the back

    xs = [x for x, y in elves]
    ys = [y for x, y in elves]
    box = (max(xs) - min(xs) + 1) * (max(ys) - min(ys) + 1)
    return box - len(elves)


def first_quiet_round(elves):
    order = [NORTH, SOUTH, WEST, EAST]
    number = 0
    while True:
        number += 1
        moved = one_round(elves, order)
        if moved == elves:
            return number
        elves = moved
        order = order[1:] + order[:1]


example = parse("""
....#..
..###.#
#...#.#
.#...##
#.###..
##.#.##
.#..#..
""")

assert empty_ground(example) == 110
assert first_quiet_round(example) == 20

with open("input.txt") as f:
    elves = parse(f.read())

print("Part 1:", empty_ground(elves))
print("Part 2:", first_quiet_round(elves))
