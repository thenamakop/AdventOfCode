# Day 18: Lavaduct Lagoon
#
# A dig plan of "go this way for so many metres" draws one big closed loop. How
# many 1 metre cubes does it hold, trench included?
#
# Part 1: no need to draw it. The shoelace formula gives the area of the shape
# traced through the middle of the trench cubes, and that misses the outer half
# of the trench, so add half the trench length, plus 1 for the corners.
#
# Part 2: the real moves are hidden in the colour codes. The sides are now huge,
# but the formula does not care how long they are, so only the reading changes.

# how one metre in each direction changes x and y
STEPS = {"R": (1, 0), "D": (0, 1), "L": (-1, 0), "U": (0, -1)}


def parse(text):
    moves = []
    for line in text.strip().split("\n"):
        way, metres, _ = line.split()
        moves.append((way, int(metres)))
    return moves


def parse_colours(text):
    moves = []
    for line in text.strip().split("\n"):
        # strip the (# and ), five hex digits of distance then one of direction
        code = line.split()[2].strip("(#)")
        moves.append(("RDLU"[int(code[5])], int(code[:5], 16)))
    return moves


def volume(moves):
    x, y = 0, 0
    twice_area = 0
    trench = 0
    for way, metres in moves:
        dx, dy = STEPS[way]
        next_x = x + dx * metres
        next_y = y + dy * metres
        # one term of the shoelace formula per straight side
        twice_area += x * next_y - next_x * y
        trench += metres
        x, y = next_x, next_y
    return abs(twice_area) // 2 + trench // 2 + 1


example = """
R 6 (#70c710)
D 5 (#0dc571)
L 2 (#5713f0)
D 2 (#d2c081)
R 2 (#59c680)
D 2 (#411b91)
L 5 (#8ceee2)
U 2 (#caa173)
L 1 (#1b58a2)
U 2 (#caa171)
R 2 (#7807d2)
U 3 (#a77fa3)
L 2 (#015232)
U 2 (#7a21e3)
"""

assert volume(parse(example)) == 62
assert volume(parse_colours(example)) == 952408144115

with open("input.txt") as f:
    text = f.read()

print("Part 1:", volume(parse(text)))
print("Part 2:", volume(parse_colours(text)))
