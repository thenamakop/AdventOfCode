# Conway's Game of Life. Store only the lights that are on, in a set, and build
# a whole new set each step so updates don't disturb each other.
# Off-grid neighbours are never in the set, so edges need no special case.
# Part 2: force the four corners back on at the start and after every step.

def parse(text):
    rows = text.split()
    on = {(r, c) for r, row in enumerate(rows) for c, ch in enumerate(row) if ch == "#"}
    return on, len(rows)

def step(on, size):
    nxt = set()
    for r in range(size):
        for c in range(size):
            # count how many of the eight neighbours are lit
            n = sum((r + dr, c + dc) in on for dr in (-1, 0, 1) for dc in (-1, 0, 1) if dr or dc)
            # the rule for whether a light is on next step
            if n == 3 or (n == 2 and (r, c) in on):
                nxt.add((r, c))
    return nxt

def run(on, size, steps, stuck=False):
    e = size - 1
    corners = {(0, 0), (0, e), (e, 0), (e, e)} if stuck else set()
    on = on | corners
    # play the rounds, keeping the stuck corners lit
    for _ in range(steps):
        on = step(on, size) | corners
    return len(on)

example = ".#.#.# ...##. #....# ..#... #.#..# ####.."
assert run(*parse(example), 4) == 4
assert run(*parse(example), 5, stuck=True) == 17

with open("input.txt") as f:
    on, size = parse(f.read())

print("Part 1:", run(on, size, 100))
print("Part 2:", run(on, size, 100, stuck=True))
