# An Intcode program says whether a drone at x, y is caught by a tractor beam.
# Part 1 counts the caught points in a 50 by 50 area. Part 2 looks for the
# closest place a 100 by 100 ship fits wholly inside the beam. The beam is a
# wedge, so walk down its left edge and treat that point as the ship's bottom
# left corner. It fits once the top right corner is inside too.

from collections import defaultdict

def run(program, inputs):
    mem = defaultdict(int, enumerate(program))
    inputs = iter(inputs)
    at = base = 0
    # the mini computer: the last two digits of each instruction say what to do
    while (op := mem[at] % 100) != 99:
        # work out which memory slot a value lives in
        def where(n):
            mode = mem[at] // 10 ** (n + 1) % 10
            if mode == 1:
                return at + n
            return mem[at + n] + (base if mode == 2 else 0)

        def read(n):
            return mem[where(n)]

        if op == 3:
            mem[where(1)] = next(inputs)
            at += 2
        elif op == 4:
            value = read(1)
            at += 2
            yield value
        elif op in (5, 6):
            at = read(2) if (read(1) != 0) == (op == 5) else at + 3
        elif op == 9:
            base += read(1)
            at += 2
        else:
            # everything else takes two values: add, multiply or compare
            a, b = read(1), read(2)
            if op == 1:
                result = a + b
            elif op == 2:
                result = a * b
            elif op == 7:
                result = int(a < b)
            else:
                assert op == 8
                result = int(a == b)
            mem[where(3)] = result
            at += 4

def affected(pulled, size):
    # count the spots where the drone gets pulled
    return sum(pulled(x, y) for x in range(size) for y in range(size))

def fit(pulled, size):
    x, y = 0, size - 1
    while True:
        # slide right until we are inside the beam
        while not pulled(x, y):
            x += 1
        if pulled(x + size - 1, y - size + 1):
            return x, y - size + 1
        y += 1

small = ["#.........",
         ".#........",
         "..##......",
         "...###....",
         "....###...",
         ".....####.",
         "......####",
         "......####",
         ".......###",
         "........##"]
assert affected(lambda x, y: small[y][x] == "#", 10) == 27

large = """
#.......................................
.#......................................
..##....................................
...###..................................
....###.................................
.....####...............................
......#####.............................
......######............................
.......#######..........................
........########........................
.........#########......................
..........#########.....................
...........##########...................
...........############.................
............############................
.............#############..............
..............##############............
...............###############..........
................###############.........
................#################.......
.................##################.....
..................#################.....
...................###################..
....................####################
.....................###################
.....................###################
......................##################
.......................#################
........................################
.........................###############
..........................##############
..........................##############
...........................#############
............................############
.............................###########
""".split()
assert fit(lambda x, y: large[y][x] == "#", 10) == (25, 20)

with open("input.txt") as f:
    program = [int(x) for x in f.read().split(",")]

def drone(x, y):
    return next(run(program, [x, y]))

print("Part 1:", affected(drone, 50))
x, y = fit(drone, 100)
print("Part 2:", x * 10000 + y)
