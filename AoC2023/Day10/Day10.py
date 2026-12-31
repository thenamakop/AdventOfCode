# Day 10: Pipe Maze
#
# A grid of pipe pieces, and one of them, S, has its shape hidden. The pipe
# through S is one big closed loop, everything else is just clutter.
#
# Part 1: walk the loop from S until we are back. The farthest tile is halfway.
#
# Part 2: count the tiles shut inside the loop. Treat the middle of each loop
# tile as a corner of a big polygon. The shoelace formula gives its area, and
# Pick's theorem turns that area into a count of the points inside it.


# steps as (row, column)
NORTH, SOUTH, WEST, EAST = (-1, 0), (1, 0), (0, -1), (0, 1)

# the two sides each piece is open on
PIPES = {
    "|": {NORTH, SOUTH},
    "-": {WEST, EAST},
    "L": {NORTH, EAST},
    "J": {NORTH, WEST},
    "7": {SOUTH, WEST},
    "F": {SOUTH, EAST},
}


def parse(text):
    return text.strip().split("\n")


def tile(grid, row, col):
    # anywhere off the sketch counts as plain ground
    if 0 <= row < len(grid) and 0 <= col < len(grid[row]):
        return grid[row][col]
    return "."


def find_loop(grid):
    start = next((r, line.index("S")) for r, line in enumerate(grid) if "S" in line)

    # S could be any piece, so look for a neighbour that is open towards it
    for step in (NORTH, SOUTH, WEST, EAST):
        row, col = start[0] + step[0], start[1] + step[1]
        came_from = (-step[0], -step[1])
        if came_from in PIPES.get(tile(grid, row, col), ()):
            break

    loop = [start]
    while (row, col) != start:
        loop.append((row, col))
        came_from = (-step[0], -step[1])
        # leave by the other opening
        (step,) = PIPES[grid[row][col]] - {came_from}
        row, col = row + step[0], col + step[1]
    return loop


def farthest(grid):
    return len(find_loop(grid)) // 2


def enclosed(grid):
    loop = find_loop(grid)
    # shoelace: go round the corners two at a time, the last one with the first
    twice_area = 0
    for (r1, c1), (r2, c2) in zip(loop, loop[1:] + loop[:1]):
        twice_area += r1 * c2 - r2 * c1
    # the sign only says which way round we walked
    area = abs(twice_area) // 2
    # Pick: area = inside + edge / 2 - 1, and every loop tile is on the edge
    return area - len(loop) // 2 + 1


square = """
-L|F7
7S-7|
L|7||
-L-J|
L|-JF
"""

twisty = """
7-F7-
.FJ|7
SJLL7
|F--J
LJ.LJ
"""

larger = """
.F----7F7F7F7F-7....
.|F--7||||||||FJ....
.||.FJ||||||||L7....
FJL7L7LJLJ||LJ.L-7..
L--J.L7...LJS7F-7L7.
....F-J..F7FJ|L7L7L7
....L7.F7||L7|.L7L7|
.....|FJLJ|FJ|F7|.LJ
....FJL-7.||.||||...
....L---J.LJ.LJLJ...
"""

junk = """
FF7FSF7F7F7F7F7F---7
L|LJ||||||||||||F--J
FL-7LJLJ||||||LJL-77
F--JF--7||LJLJ7F7FJ-
L---JF-JLJ.||-FJLJJ7
|F|F-JF---7F7-L7L|7|
|FFJF7L7F-JF7|JL---7
7-L-JL7||F7|L7F-7F7|
L.L7LFJ|||||FJL7||LJ
L7JLJL-JLJLJL--JLJ.L
"""

assert farthest(parse(square)) == 4
assert farthest(parse(twisty)) == 8
assert enclosed(parse(square)) == 1
assert enclosed(parse(larger)) == 8
assert enclosed(parse(junk)) == 10

with open("input.txt") as f:
    grid = parse(f.read())

print("Part 1:", farthest(grid))
print("Part 2:", enclosed(grid))
