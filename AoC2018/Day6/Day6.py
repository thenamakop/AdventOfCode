# Each point owns the grid squares closer to it (walking distance) than to any
# other. Only the box around the points needs checking: whoever owns a square on
# its edge keeps owning outwards forever, so those areas are infinite.

from collections import Counter

def parse(text):
    return [tuple(map(int, line.split(","))) for line in text.strip().split("\n")]

def box(points):
    xs, ys = zip(*points)
    return range(min(xs), max(xs) + 1), range(min(ys), max(ys) + 1)

def distances(points, x, y):
    return [abs(x - a) + abs(y - b) for a, b in points]

def largest_area(points):
    xs, ys = box(points)
    areas = Counter()
    infinite = set()
    for x in xs:
        for y in ys:
            away = distances(points, x, y)
            nearest = min(away)
            if away.count(nearest) > 1:
                continue
            owner = away.index(nearest)
            areas[owner] += 1
            if x in (xs[0], xs[-1]) or y in (ys[0], ys[-1]):
                infinite.add(owner)
    return max(size for owner, size in areas.items() if owner not in infinite)

example = parse("1, 1\n1, 6\n8, 3\n3, 4\n5, 5\n8, 9")
assert largest_area(example) == 17

with open("input.txt") as f:
    points = parse(f.read())

print("Part 1:", largest_area(points))
