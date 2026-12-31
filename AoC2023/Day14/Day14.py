# Day 14: Parabolic Reflector Dish
#
# A platform with round rocks (O) that roll when it is tilted and square ones (#)
# that stay put. A round rock weighs more the further it is from the south edge.
#
# Part 1: tilt north. In each column, between two square rocks the round ones
# simply all end up at the top, so sort each of those stretches.
#
# Part 2: a spin cycle tilts north, west, south then east, a billion times over.
# The rocks soon fall into a layout we have seen before, and from then on it
# just goes round in a loop, so we can jump to the end.


def parse(text):
    return text.strip().split("\n")


def tilt_north(grid):
    columns = []
    for column in zip(*grid):
        stretches = "".join(column).split("#")
        # "O" sorts after ".", so reversed puts the rocks first
        columns.append("#".join("".join(sorted(s, reverse=True))
                                for s in stretches))
    # turn the columns back into rows
    return ["".join(row) for row in zip(*columns)]


def load(grid):
    # the top row counts the most, the bottom row counts 1
    return sum(row.count("O") * (len(grid) - i) for i, row in enumerate(grid))


def spin(grid):
    for _ in range(4):
        grid = tilt_north(grid)
        # turn it clockwise, so the next side to tilt towards is now on top
        grid = ["".join(row) for row in zip(*grid[::-1])]
    return grid


def load_after(grid, cycles):
    # history[n] is the platform after n cycles, seen looks n up again
    history = []
    seen = {}
    while tuple(grid) not in seen:
        seen[tuple(grid)] = len(history)
        history.append(grid)
        grid = spin(grid)

    # the loop starts where we have just landed back
    first = seen[tuple(grid)]
    length = len(history) - first
    return load(history[first + (cycles - first) % length])


example = """
O....#....
O.OO#....#
.....##...
OO.#O....O
.O.....O#.
O.#..O.#.#
..O..#O..O
.......O..
#....###..
#OO..#....
"""

assert load(tilt_north(parse(example))) == 136
assert load_after(parse(example), 1000000000) == 64

with open("input.txt") as f:
    grid = parse(f.read())

print("Part 1:", load(tilt_north(grid)))
print("Part 2:", load_after(grid, 1000000000))
