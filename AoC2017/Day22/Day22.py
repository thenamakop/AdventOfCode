# A virus walks an endless grid, turning according to the node it stands on.
# Only touched nodes are stored, and complex numbers (down is +1j) make turning
# a multiplication.
# Nodes cycle clean, weakened, infected, flagged: part 2 moves one along per
# burst and part 1 moves two, so one loop does both.

def parse(text):
    rows = text.split()
    mid = len(rows) // 2
    return {complex(c - mid, r - mid) for r, row in enumerate(rows)
            for c, ch in enumerate(row) if ch == "#"}

def infections(start, bursts, step=2):
    turn = (-1j, 1, 1j, -1)
    state = dict.fromkeys(start, 2)
    at, facing = 0j, -1j
    count = 0
    for _ in range(bursts):
        # look at the square we are on, turn, change it, step forward
        now = state.get(at, 0)
        facing *= turn[now]
        # move this square on to its next condition
        state[at] = (now + step) % 4
        if state[at] == 2:
            count += 1
        at += facing
    return count

example = parse("..#\n#..\n...")
assert infections(example, 7) == 5
assert infections(example, 70) == 41
assert infections(example, 10_000) == 5587
assert infections(example, 100, 1) == 26
assert infections(example, 10_000_000, 1) == 2511944

with open("input.txt") as f:
    start = parse(f.read())

print("Part 1:", infections(start, 10_000))
print("Part 2:", infections(start, 10_000_000, 1))
