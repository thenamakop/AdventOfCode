# Square image tiles arrive shuffled, turned and flipped; neighbours share an
# edge. Part 1 wants the corner tiles: an edge read either way counts as the same
# edge, and a corner is a tile with two edges that no other tile has. Part 2 lays
# the tiles out from one corner, row by row, cuts off their borders, turns the
# picture until sea monsters show up and counts the # they don't cover.

from collections import Counter
from math import isqrt, prod

MONSTER = ["                  # ",
           "#    ##    ##    ###",
           " #  #  #  #  #  #   "]

def parse(text):
    tiles = {}
    for block in text.strip().split("\n\n"):
        title, *rows = block.split()[1:]
        tiles[int(title[:-1])] = rows
    return tiles

def column(rows, x):
    return "".join(r[x] for r in rows)

def edges(rows):
    sides = [rows[0], rows[-1], column(rows, 0), column(rows, -1)]
    # read each edge in one fixed direction, so flipped tiles still match
    return [min(side, side[::-1]) for side in sides]

def edge_counts(tiles):
    return Counter(edge for rows in tiles.values() for edge in edges(rows))

def corners(tiles):
    seen = edge_counts(tiles)
    return [number for number, rows in tiles.items()
            if sum(seen[edge] == 1 for edge in edges(rows)) == 2]

def turns(rows):
    for _ in range(4):
        rows = ["".join(r) for r in zip(*rows[::-1])]
        yield rows
        yield [r[::-1] for r in rows]

def assemble(tiles):
    seen = edge_counts(tiles)
    size = isqrt(len(tiles))
    first = corners(tiles)[0]
    left = dict(tiles)
    start = next(rows for rows in turns(left.pop(first))
                 if seen[edges(rows)[0]] == 1 and seen[edges(rows)[2]] == 1)
    grid = [[start]]
    while left:
        # row is full, start the next one
        if len(grid[-1]) == size:
            grid.append([])
        row = grid[-1]
        # find the tile, turned the right way, that matches its neighbour
        number, fit = next(
            (number, turned) for number, rows in left.items() for turned in turns(rows)
            if (column(turned, 0) == column(row[-1], -1) if row else turned[0] == grid[-2][0][-1]))
        del left[number]
        row.append(fit)
    return [("".join(tile[y][1:-1] for tile in row))
            for row in grid for y in range(1, len(row[0]) - 1)]

def roughness(tiles):
    monster = [(x, y) for y, line in enumerate(MONSTER) for x, mark in enumerate(line) if mark == "#"]
    for picture in turns(assemble(tiles)):
        water = {(x, y) for y, line in enumerate(picture) for x, mark in enumerate(line) if mark == "#"}
        covered = set()
        # every monster has a # at its head, 18 across in the top line
        for x, y in water:
            body = {(x - 18 + dx, y + dy) for dx, dy in monster}
            # the whole monster shape is there
            if body <= water:
                covered |= body
        if covered:
            return len(water - covered)

def load(name):
    with open(name) as f:
        return parse(f.read())

example = load("example.txt")
assert prod(corners(example)) == 20899048083289
assert roughness(example) == 273

tiles = load("input.txt")
print("Part 1:", prod(corners(tiles)))
print("Part 2:", roughness(tiles))
