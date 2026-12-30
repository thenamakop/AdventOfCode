# Day 14: Regolith Reservoir
#
# The input draws walls of rock in a side view of a cave. Sand drops from
# (500, 0) one grain at a time: straight down if it can, else down-left, else
# down-right, else it stays put. y gets bigger as we go down.
#
# Part 1: keep every filled square in a set, then drop grains until one falls
# below the lowest rock, because nothing can ever catch it after that.
#
# Part 2: there is a floor two rows under the lowest rock. A grain that gets
# that far just settles on it, and we stop once the source itself is blocked.


def parse(text):
    rock = set()
    for line in text.strip().split("\n"):
        points = [tuple(map(int, p.split(","))) for p in line.split(" -> ")]

        # each pair of neighbouring points is one straight wall
        for (x1, y1), (x2, y2) in zip(points, points[1:]):
            for x in range(min(x1, x2), max(x1, x2) + 1):
                for y in range(min(y1, y2), max(y1, y2) + 1):
                    rock.add((x, y))
    return rock


def pour(rock, floor=False):
    filled = set(rock)
    bottom = max(y for x, y in rock)
    resting = 0

    # in part 2, stop once a grain is sitting on the source
    while (500, 0) not in filled:
        x, y = 500, 0

        # y == bottom + 1 is the row just above the floor
        while y <= bottom:
            for nx in x, x - 1, x + 1:
                if (nx, y + 1) not in filled:
                    x, y = nx, y + 1
                    break
            else:
                # all three squares below are taken, so the grain stops here
                break

        # without a floor, going past the lowest rock means lost forever
        if not floor and y >= bottom:
            break

        filled.add((x, y))
        resting += 1

    return resting


example = parse("""
498,4 -> 498,6 -> 496,6
503,4 -> 502,4 -> 502,9 -> 494,9
""")

assert pour(example) == 24
assert pour(example, floor=True) == 93

with open("input.txt") as f:
    rock = parse(f.read())

print("Part 1:", pour(rock))
print("Part 2:", pour(rock, floor=True))
