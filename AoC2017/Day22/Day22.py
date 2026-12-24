# Keep only the infected nodes in a set, so the grid can grow forever. Positions
# are complex numbers (down is +1j), which makes turning a multiplication.

def parse(text):
    rows = text.split()
    mid = len(rows) // 2
    return {complex(c - mid, r - mid) for r, row in enumerate(rows)
            for c, ch in enumerate(row) if ch == "#"}

def infections(start, bursts):
    infected = set(start)
    at, facing = 0j, -1j
    count = 0
    for _ in range(bursts):
        if at in infected:
            facing *= 1j
            infected.remove(at)
        else:
            facing *= -1j
            infected.add(at)
            count += 1
        at += facing
    return count

example = parse("..#\n#..\n...")
assert infections(example, 7) == 5
assert infections(example, 70) == 41
assert infections(example, 10_000) == 5587

with open("input.txt") as f:
    start = parse(f.read())

print("Part 1:", infections(start, 10_000))
