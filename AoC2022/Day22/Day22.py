# Day 22: Monkey Map
#
# We walk around a strange flat map following "go 10, turn right, go 5..." and
# stop early whenever a wall is in the way.
#
# Part 1: walking off the map brings you back in on the opposite side.
#
# Part 2: the map is really a folded-up cube. Instead of hard coding which edge
# joins which, fold it: give every face a spot in 3D, along with which way its
# "right" and "down" point. Then we walk on the cube itself, and going over an
# edge is the same little sum every time.

import re


# small helpers for points and directions
def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def times(a, k):
    return tuple(x * k for x in a)


def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def parse(text):
    board, path = text.rstrip().split("\n\n")
    tiles = {}
    for y, line in enumerate(board.split("\n")):
        for x, char in enumerate(line):
            if char != " ":
                tiles[x, y] = char
    return tiles, re.findall(r"\d+|[LR]", path)


def flat_walk(tiles, path):
    # start on the first open tile of the top row, looking right
    x, y = min(x for x, y in tiles if y == 0 and tiles[x, y] == "."), 0
    dx, dy = 1, 0

    for move in path:
        # turning just swaps the two parts of the direction, flipping one
        if move == "R":
            dx, dy = -dy, dx
        elif move == "L":
            dx, dy = dy, -dx
        else:
            for _ in range(int(move)):
                nx, ny = x + dx, y + dy
                if (nx, ny) not in tiles:
                    # go backwards until the map runs out, that is the other side
                    nx, ny = x, y
                    while (nx - dx, ny - dy) in tiles:
                        nx, ny = nx - dx, ny - dy
                if tiles[nx, ny] == "#":
                    break
                x, y = nx, ny

    facing = [(1, 0), (0, 1), (-1, 0), (0, -1)].index((dx, dy))
    return 1000 * (y + 1) + 4 * (x + 1) + facing


def fold(tiles):
    size = round((len(tiles) // 6) ** 0.5)
    squares = {(x // size, y // size) for x, y in tiles}

    # a face is (its direction out from the middle, its right, its down)
    first = min(squares, key=lambda s: (s[1], s[0]))
    faces = {first: ((0, 0, -1), (1, 0, 0), (0, 1, 0))}

    todo = [first]
    while todo:
        fx, fy = todo.pop()
        out, right, down = faces[fx, fy]
        # the neighbour on the flat map bends 90 degrees away from us
        neighbours = {
            (fx + 1, fy): (right, times(out, -1), down),
            (fx - 1, fy): (times(right, -1), out, down),
            (fx, fy + 1): (down, right, times(out, -1)),
            (fx, fy - 1): (times(down, -1), right, out),
        }
        for square, face in neighbours.items():
            if square in squares and square not in faces:
                faces[square] = face
                todo.append(square)

    # where every tile sits on the cube. everything is doubled so that the
    # middles of tiles stay whole numbers
    spots = {}
    for x, y in tiles:
        out, right, down = faces[x // size, y // size]
        across = times(right, 2 * (x % size) + 1 - size)
        below = times(down, 2 * (y % size) + 1 - size)
        spots[add(times(out, size), add(across, below))] = (x, y)

    frames = {out: (right, down) for out, right, down in faces.values()}
    return spots, frames


def cube_walk(tiles, path):
    spots, frames = fold(tiles)
    back = {where: spot for spot, where in spots.items()}

    start = min(x for x, y in tiles if y == 0 and tiles[x, y] == "."), 0
    pos = back[start]
    out, heading = (0, 0, -1), (1, 0, 0)

    for move in path:
        # turning spins our heading around the face we are standing on
        if move == "R":
            heading = cross(heading, out)
        elif move == "L":
            heading = cross(out, heading)
        else:
            for _ in range(int(move)):
                ahead = add(pos, times(heading, 2))
                new_out, new_heading = out, heading
                if ahead not in spots:
                    # over the edge: half a step on, half a step down the side
                    ahead = add(add(pos, heading), times(out, -1))
                    new_out, new_heading = heading, times(out, -1)
                if tiles[spots[ahead]] == "#":
                    break
                pos, out, heading = ahead, new_out, new_heading

    # turn the answer back into what it looks like on the flat map
    x, y = spots[pos]
    right, down = frames[out]
    facing = [right, down, times(right, -1), times(down, -1)].index(heading)
    return 1000 * (y + 1) + 4 * (x + 1) + facing


example = """        ...#
        .#..
        #...
        ....
...#.......#
........#...
..#....#....
..........#.
        ...#....
        .....#..
        .#......
        ......#.

10R5L5R10L4R5L5
"""

assert flat_walk(*parse(example)) == 6032
assert cube_walk(*parse(example)) == 5031

with open("input.txt") as f:
    tiles, path = parse(f.read())

print("Part 1:", flat_walk(tiles, path))
print("Part 2:", cube_walk(tiles, path))
