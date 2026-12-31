# Day 2: Cube Conundrum
#
# Each game is a few handfuls of red, green and blue cubes pulled from a bag
# and put back again.
#
# Part 1: could the bag hold just 12 red, 13 green and 14 blue? Only the biggest
# handful of each colour matters, so find that for every game.
#
# Part 2: those biggest handfuls are also the fewest cubes the bag must have
# had. Multiply the three together for each game and add it all up.

import re

BAG = {"red": 12, "green": 13, "blue": 14}


def parse(text):
    games = []
    for line in text.strip().split("\n"):
        most = {"red": 0, "green": 0, "blue": 0}
        # every "3 blue" on the line, no matter which handful it was in
        for count, colour in re.findall(r"(\d+) (red|green|blue)", line):
            most[colour] = max(most[colour], int(count))
        games.append(most)
    return games


def possible(games):
    # games are numbered in order from 1
    return sum(number for number, most in enumerate(games, 1)
               if all(most[colour] <= BAG[colour] for colour in BAG))


def power(games):
    return sum(most["red"] * most["green"] * most["blue"] for most in games)


example = """
Game 1: 3 blue, 4 red; 1 red, 2 green, 6 blue; 2 green
Game 2: 1 blue, 2 green; 3 green, 4 blue, 1 red; 1 green, 1 blue
Game 3: 8 green, 6 blue, 20 red; 5 blue, 4 red, 13 green; 5 green, 1 red
Game 4: 1 green, 3 red, 6 blue; 3 green, 6 red; 3 green, 15 blue, 14 red
Game 5: 6 red, 1 blue, 3 green; 2 blue, 1 red, 2 green
"""

assert possible(parse(example)) == 8
assert power(parse(example)) == 2286

with open("input.txt") as f:
    games = parse(f.read())

print("Part 1:", possible(games))
print("Part 2:", power(games))
