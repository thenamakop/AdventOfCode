def parse(text):
    rows = text.split()
    on = {(r, c) for r, row in enumerate(rows) for c, ch in enumerate(row) if ch == "#"}
    return on, len(rows)

def step(on, size):
    nxt = set()
    for r in range(size):
        for c in range(size):
            n = sum((r + dr, c + dc) in on for dr in (-1, 0, 1) for dc in (-1, 0, 1) if dr or dc)
            if n == 3 or (n == 2 and (r, c) in on):
                nxt.add((r, c))
    return nxt

def run(on, size, steps):
    for _ in range(steps):
        on = step(on, size)
    return len(on)

assert run(*parse(".#.#.# ...##. #....# ..#... #.#..# ####.."), 4) == 4

with open("input.txt") as f:
    on, size = parse(f.read())

print("Part 1:", run(on, size, 100))
