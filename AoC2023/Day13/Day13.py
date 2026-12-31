# Day 13: Point of Incidence
#
# Patterns of ash and rock, each with one mirror line running either between two
# rows or between two columns. Rows above a line score 100 each, columns to the
# left of one score 1 each.
#
# Part 1: try every gap between rows and see whether the two sides match. For
# columns, turn the pattern on its side and do the same thing.
#
# Part 2: one tile is smudged. The line we want is the one where the two sides
# differ in exactly one tile, so count the differences rather than just matching.


def parse(text):
    return [block.split("\n") for block in text.strip().split("\n\n")]


def mirror(rows, smudges):
    for i in range(1, len(rows)):
        # pair the rows going outwards from the gap. zip stops at the shorter
        # side, so rows with nothing to reflect onto are ignored
        wrong = sum(a != b
                    for above, below in zip(rows[i - 1::-1], rows[i:])
                    for a, b in zip(above, below))
        if wrong == smudges:
            return i
    return 0


def total(patterns, smudges=0):
    # zip(*rows) hands back the columns
    return sum(100 * mirror(rows, smudges) + mirror(list(zip(*rows)), smudges)
               for rows in patterns)


example = """
#.##..##.
..#.##.#.
##......#
##......#
..#.##.#.
..##..##.
#.#.##.#.

#...##..#
#....#..#
..##..###
#####.##.
#####.##.
..##..###
#....#..#
"""

assert total(parse(example)) == 405
assert total(parse(example), smudges=1) == 400

with open("input.txt") as f:
    patterns = parse(f.read())

print("Part 1:", total(patterns))
print("Part 2:", total(patterns, smudges=1))
