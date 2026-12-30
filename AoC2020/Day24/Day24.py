# Each line walks from the middle of a hex floor to a tile and flips it. Give the
# tiles (x, y) spots where east is two across and a diagonal is one across and
# one up or down, then keep the set of black ones. Part 1 counts them. Part 2 is
# a game of life: count the black neighbours of every spot, then a tile ends up
# black with exactly two, or with one if it was already black.

import re
from collections import Counter

STEPS = {"e": (2, 0), "w": (-2, 0), "ne": (1, 1), "nw": (-1, 1), "se": (1, -1), "sw": (-1, -1)}

def flipped(lines):
    black = set()
    for line in lines:
        x = y = 0
        # break the line into single moves like "e" or "nw"
        for step in re.findall("[ns]?[ew]", line):
            dx, dy = STEPS[step]
            x, y = x + dx, y + dy
        # flip the tile we ended on
        black ^= {(x, y)}
    return black

def after(black, days):
    for _ in range(days):
        near = Counter((x + dx, y + dy) for x, y in black for dx, dy in STEPS.values())
        black = {tile for tile, n in near.items() if n == 2 or n == 1 and tile in black}
    return black

example = """sesenwnenenewseeswwswswwnenewsewsw
neeenesenwnwwswnenewnwwsewnenwseswesw
seswneswswsenwwnwse
nwnwneseeswswnenewneswwnewseswneseene
swweswneswnenwsewnwneneseenw
eesenwseswswnenwswnwnwsewwnwsene
sewnenenenesenwsewnenwwwse
wenwwweseeeweswwwnwwe
wsweesenenewnwwnwsenewsenwwsesesenwne
neeswseenwwswnwswswnw
nenwswwsewswnenenewsenwsenwnesesenew
enewnwewneswsewnwswenweswnenwsenwsw
sweneswneswneneenwnewenewwneswswnese
swwesenesewenwneswnwwneseswwne
enesenwswwswneneswsenwnewswseenwsese
wnwnesenesenenwwnenwsewesewsesesew
nenewswnwewswnenesenwnesewesw
eneswnwswnwsenenwnwnwwseeswneewsenese
neswnwewnwnwseenwseesewsenwsweewe
wseweeenwnesenwwwswnew""".split()
assert len(flipped(["esew"])) == 1
assert len(flipped(example)) == 10
assert len(after(flipped(example), 1)) == 15
assert len(after(flipped(example), 100)) == 2208

with open("input.txt") as f:
    lines = f.read().split()

print("Part 1:", len(flipped(lines)))
print("Part 2:", len(after(flipped(lines), 100)))
