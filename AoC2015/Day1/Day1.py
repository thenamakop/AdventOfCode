with open("input.txt") as f:
    steps = f.read().strip()

floor = 0
basement = None

for pos, ch in enumerate(steps, start=1):
    floor += 1 if ch == "(" else -1
    if basement is None and floor < 0:
        basement = pos

print("Part 1:", floor)
print("Part 2:", basement)
