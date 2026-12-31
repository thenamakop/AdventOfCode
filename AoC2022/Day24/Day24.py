# Day 24: Blizzard Basin
#
# We cross a valley full of moving snow storms, one step (or one wait) a minute.
#
# Part 1: don't follow one walker around. Keep the set of every square we could
# be standing on after this minute, spread it one step, and throw away the
# squares a blizzard has just moved onto. Stop when the exit is in the set.
#
# Part 2: there, back for the snacks, and there again. Same walk three times,
# each one starting at the minute the last one ended.


def parse(text):
    rows = text.strip().split("\n")
    # drop the walls, so the top left square inside the valley is (0, 0)
    inside = [row[1:-1] for row in rows[1:-1]]
    return inside, len(inside[0]), len(inside)


def stormy(valley, x, y, minute):
    inside, width, height = valley
    # no need to move the blizzards. look backwards instead: is there a
    # right-moving one that started "minute" squares to the left, and so on
    return (
        inside[y][(x - minute) % width] == ">"
        or inside[y][(x + minute) % width] == "<"
        or inside[(y - minute) % height][x] == "v"
        or inside[(y + minute) % height][x] == "^"
    )


def walk(valley, start, goal, minute):
    _, width, height = valley
    here = {start}
    while goal not in here:
        minute += 1
        next_up = set()
        for x, y in here:
            for spot in ((x, y), (x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                nx, ny = spot
                # the two doorways are outside the grid and never get snow
                if spot == start or spot == goal:
                    next_up.add(spot)
                elif 0 <= nx < width and 0 <= ny < height:
                    if not stormy(valley, nx, ny, minute):
                        next_up.add(spot)
        here = next_up
    return minute


def doors(valley):
    _, width, height = valley
    return (0, -1), (width - 1, height)


def crossing(valley):
    top, bottom = doors(valley)
    return walk(valley, top, bottom, 0)


def snack_run(valley):
    top, bottom = doors(valley)
    minute = walk(valley, top, bottom, 0)
    minute = walk(valley, bottom, top, minute)  # back for the snacks
    return walk(valley, top, bottom, minute)


example = parse("""
#.######
#>>.<^<#
#.<..<<#
#>v.><>#
#<^v^^>#
######.#
""")

assert crossing(example) == 18
assert snack_run(example) == 54

with open("input.txt") as f:
    valley = parse(f.read())

print("Part 1:", crossing(valley))
print("Part 2:", snack_run(valley))
