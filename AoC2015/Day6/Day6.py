# A 1000x1000 grid and a few hundred instructions is small enough to simply do
# what each line says, cell by cell.
# Both parts read the same instructions differently (on/off vs brightness), so
# keep two grids and update them in one pass.

import re

with open("input.txt") as f:
    lines = f.read().strip().splitlines()

lit = [[False] * 1000 for _ in range(1000)]
bright = [[0] * 1000 for _ in range(1000)]

for line in lines:
    x1, y1, x2, y2 = map(int, re.findall(r"\d+", line))
    # visit every light inside the rectangle
    for x in range(x1, x2 + 1):
        for y in range(y1, y2 + 1):
            # on, off or toggle: part 1 switches it, part 2 changes how bright it is
            if line.startswith("turn on"):
                lit[x][y] = True
                bright[x][y] += 1
            elif line.startswith("turn off"):
                lit[x][y] = False
                bright[x][y] = max(0, bright[x][y] - 1)
            else:
                lit[x][y] = not lit[x][y]
                bright[x][y] += 2

print("Part 1:", sum(row.count(True) for row in lit))
print("Part 2:", sum(sum(row) for row in bright))
