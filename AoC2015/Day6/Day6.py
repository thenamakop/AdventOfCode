import re

with open("input.txt") as f:
    lines = f.read().strip().splitlines()

lit = [[False] * 1000 for _ in range(1000)]

for line in lines:
    x1, y1, x2, y2 = map(int, re.findall(r"\d+", line))
    for x in range(x1, x2 + 1):
        for y in range(y1, y2 + 1):
            if line.startswith("turn on"):
                lit[x][y] = True
            elif line.startswith("turn off"):
                lit[x][y] = False
            else:
                lit[x][y] = not lit[x][y]

print("Part 1:", sum(row.count(True) for row in lit))
