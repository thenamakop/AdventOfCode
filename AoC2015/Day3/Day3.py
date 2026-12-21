with open("input.txt") as f:
    moves = f.read().strip()

x = y = 0
visited = {(0, 0)}

for m in moves:
    if m == "^":
        y += 1
    elif m == "v":
        y -= 1
    elif m == ">":
        x += 1
    elif m == "<":
        x -= 1
    visited.add((x, y))

print("Part 1:", len(visited))
