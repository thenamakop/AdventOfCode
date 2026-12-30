# A 10 by 10 grid of octopuses, each with an energy level. Every step all gain
# one, anything over 9 flashes and gives its eight neighbours one more, which can
# set them off too. Whoever flashed goes back to 0.
# Just simulate it. A stack holds the ones about to flash, and an octopus is only
# added as it hits exactly 10, so none flashes twice. Part 1 counts the flashes
# over 100 steps, and Part 2 waits for the first step where all of them flash.

def parse(rows):
    return {(x, y): int(c) for y, row in enumerate(rows) for x, c in enumerate(row)}

def step(grid):
    ready = []
    # every octopus gains one energy
    for spot in grid:
        grid[spot] += 1
        if grid[spot] == 10:
            ready.append(spot)
    # each flash gives the neighbours a boost, which can start more flashes
    while ready:
        x, y = ready.pop()
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                near = (x + dx, y + dy)
                if near in grid:
                    grid[near] += 1
                    if grid[near] == 10:
                        ready.append(near)
    # whoever flashed is tired out and drops to 0
    flashed = [spot for spot in grid if grid[spot] > 9]
    for spot in flashed:
        grid[spot] = 0
    return len(flashed)

def flashes(rows, steps):
    grid = parse(rows)
    return sum(step(grid) for _ in range(steps))

def all_flash(rows):
    grid = parse(rows)
    count = 1
    while step(grid) < len(grid):
        count += 1
    return count

example = """5483143223 2745854711 5264556173 6141336146 6357385478
4167524645 2176841721 6882881134 4846848554 5283751526""".split()
assert flashes(example, 10) == 204
assert flashes(example, 100) == 1656
assert all_flash(example) == 195

with open("input.txt") as f:
    rows = f.read().split()

print("Part 1:", flashes(rows, 100))
print("Part 2:", all_flash(rows))
