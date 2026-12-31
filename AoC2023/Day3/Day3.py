# Day 3: Gear Ratios
#
# The engine diagram is a grid of numbers, symbols and dots.
#
# Part 1: add up every number that touches a symbol, corners included. Rather
# than checking around every digit, note where the symbols are first, then look
# at the box surrounding each number for one of them.
#
# Part 2: a gear is a * touching exactly two numbers. For every number, jot it
# down against each * it touches, then multiply the pairs.

import re


def parse(text):
    rows = text.split()
    symbols = {(x, y): c for y, row in enumerate(rows)
               for x, c in enumerate(row) if c != "." and not c.isdigit()}
    return rows, symbols


def next_to(rows, symbols):
    # every number, together with the symbols around it
    for y, row in enumerate(rows):
        for found in re.finditer(r"\d+", row):
            # one square bigger than the number on every side
            touching = [(x, above)
                        for above in (y - 1, y, y + 1)
                        for x in range(found.start() - 1, found.end() + 1)
                        if (x, above) in symbols]
            yield int(found.group()), touching


def part_numbers(rows, symbols):
    return sum(number for number, touching in next_to(rows, symbols) if touching)


def gear_ratios(rows, symbols):
    # which numbers sit around each star
    around = {}
    for number, touching in next_to(rows, symbols):
        for spot in touching:
            if symbols[spot] == "*":
                around.setdefault(spot, []).append(number)
    return sum(found[0] * found[1] for found in around.values() if len(found) == 2)


example = """
467..114..
...*......
..35..633.
......#...
617*......
.....+.58.
..592.....
......755.
...$.*....
.664.598..
"""

assert part_numbers(*parse(example)) == 4361
assert gear_ratios(*parse(example)) == 467835

with open("input.txt") as f:
    engine = parse(f.read())

print("Part 1:", part_numbers(*engine))
print("Part 2:", gear_ratios(*engine))
