# Day 16: The Floor Will Be Lava
#
# A beam of light crosses a grid of mirrors (/ and \) and splitters (| and -).
# We count the tiles it passes through.
#
# Part 1: follow the beam tile by tile, keeping a to-do list for the extra beams
# the splitters make. Beams can go round in circles, so drop one as soon as it
# does something another has already done.
#
# Part 2: the beam may come in from any edge tile, pointing inwards. The grid is
# small enough to simply try every one and keep the best.


def parse(text):
    return text.strip().split("\n")


def energized(grid, start):
    seen = set()
    # each beam is where it is and which way it moves: row, col, down, right
    beams = [start]
    while beams:
        row, col, down, right = beams.pop()
        if not (0 <= row < len(grid) and 0 <= col < len(grid[0])):
            continue
        if (row, col, down, right) in seen:
            continue
        seen.add((row, col, down, right))

        tile = grid[row][col]
        if tile == "/":
            # right turns into up, down into left, and so on
            ways = [(-right, -down)]
        elif tile == "\\":
            # right turns into down, up into left
            ways = [(right, down)]
        elif tile == "|" and right:
            # hit on the flat side, so it goes both ways
            ways = [(-1, 0), (1, 0)]
        elif tile == "-" and down:
            ways = [(0, -1), (0, 1)]
        else:
            ways = [(down, right)]

        for down, right in ways:
            beams.append((row + down, col + right, down, right))
    # the same tile may have been crossed in several directions
    return len({(row, col) for row, col, _, _ in seen})


def best_start(grid):
    height, width = len(grid), len(grid[0])
    starts = []
    for col in range(width):
        # down from the top, up from the bottom
        starts.append((0, col, 1, 0))
        starts.append((height - 1, col, -1, 0))
    for row in range(height):
        # right from the left side, left from the right side
        starts.append((row, 0, 0, 1))
        starts.append((row, width - 1, 0, -1))
    return max(energized(grid, start) for start in starts)


# r in front, so the backslashes are left alone
example = r"""
.|...\....
|.-.\.....
.....|-...
........|.
..........
.........\
..../.\\..
.-.-/..|..
.|....-|.\
..//.|....
"""

# start in the top left corner, heading right
CORNER = (0, 0, 0, 1)

assert energized(parse(example), CORNER) == 46
assert best_start(parse(example)) == 51

with open("input.txt") as f:
    grid = parse(f.read())

print("Part 1:", energized(grid, CORNER))
print("Part 2:", best_start(grid))
