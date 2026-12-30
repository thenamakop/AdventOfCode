# A grid of open ground, trees and lumberyards where every acre changes each
# minute depending on its eight neighbours, like a game of life. Build the next
# grid from the old one, and after ten minutes multiply the number of wooded
# acres by the number of lumberyards.
# Part 2 asks for a billion minutes. The area ends up going round in a loop, so
# remember every grid seen and skip the whole laps once one comes back.

def step(grid):
    after = []
    for y, row in enumerate(grid):
        line = ""
        for x, acre in enumerate(row):
            around = "".join(r[max(x - 1, 0):x + 2] for r in grid[max(y - 1, 0):y + 2])
            # look at the little 3 by 3 patch around this spot
            trees = around.count("|")
            yards = around.count("#")
            if acre == ".":
                line += "|" if trees >= 3 else "."
            elif acre == "|":
                line += "#" if yards >= 3 else "|"
            else:  # the count includes this yard itself
                line += "#" if yards >= 2 and trees >= 1 else "."
        after.append(line)
    return after

def value(grid):
    whole = "".join(grid)
    return whole.count("|") * whole.count("#")

def after_minutes(grid, minutes):
    seen = {}
    history = []
    for minute in range(minutes):
        key = "".join(grid)
        # we have seen this exact map before, so it now repeats
        if key in seen:
            start = seen[key]
            return value(history[start + (minutes - start) % (minute - start)])
        seen[key] = minute
        history.append(grid)
        grid = step(grid)
    return value(grid)

example = """.#.#...|#.
.....#|##|
.|..|...#.
..|#.....#
#.#|||#|#|
...#.||...
.|....|...
||...#|.#|
|.||||..|.
...#.|..|.""".split()
assert after_minutes(example, 10) == 1147

with open("input.txt") as f:
    grid = f.read().split()

print("Part 1:", after_minutes(grid, 10))
print("Part 2:", after_minutes(grid, 1_000_000_000))
