# A spring drips water into a slice of ground with veins of clay, and we count
# every tile the water reaches. Keep a stack of places water is falling from:
# drop until it lands, then spread sideways. A row closed in by clay at both
# ends settles and the row above gets another go; an open end falls again.
# Part 2 only counts the settled water, what stays once the spring runs dry.

import re

def parse(text):
    clay = set()
    for line in text.strip().split("\n"):
        a, b, c = map(int, re.findall(r"\d+", line))
        for n in range(b, c + 1):
            clay.add((a, n) if line[0] == "x" else (n, a))
    return clay

def pour(clay):
    top = min(y for _, y in clay)
    bottom = max(y for _, y in clay)
    solid = set(clay)  # clay plus settled water
    wet = set()
    stack = [(500, 0)]
    while stack:
        x, y = stack.pop()
        if (x, y) in solid:
            continue
        # water falls until something stops it
        while y < bottom and (x, y + 1) not in solid:
            y += 1
            wet.add((x, y))
        if y == bottom:
            continue

        row, falls = [x], []
        # spread left and right until hitting a wall or a drop
        for side in (-1, 1):
            end = x
            while (end + side, y) not in solid:
                end += side
                row.append(end)
                if (end, y + 1) not in solid:
                    falls.append(end)
                    break
        spots = [(i, y) for i in row]
        wet.update(spots)
        # it spills over an edge; if not, the row fills up and stays
        if falls:
            stack += [(i, y) for i in falls if (i, y + 1) not in wet]
        else:
            solid.update(spots)
            stack.append((x, y - 1))

    reached = sum(top <= y <= bottom for _, y in wet)
    return reached, len(solid - clay)

example = parse("""x=495, y=2..7
y=7, x=495..501
x=501, y=3..7
x=498, y=2..4
x=506, y=1..2
x=498, y=10..13
x=504, y=10..13
y=13, x=498..504""")
assert pour(example) == (57, 29)

with open("input.txt") as f:
    clay = parse(f.read())

reached, kept = pour(clay)
print("Part 1:", reached)
print("Part 2:", kept)
