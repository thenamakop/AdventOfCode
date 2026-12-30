# Each point owns the grid squares closer to it (walking distance) than to any
# other. Only the box around the points needs checking: whoever owns a square on
# its edge keeps owning outwards forever, so those areas are infinite.
# Part 2 counts the squares whose total distance to every point is under a limit.
# A square d steps outside the box totals at least d per point, so padding the
# box by limit / number of points can't miss any.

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
            # a square that is equally close to two points belongs to nobody
            nearest = min(away)
            # a tie, so skip it
            if away.count(nearest) > 1:
                continue
            owner = away.index(nearest)
            areas[owner] += 1
            # areas touching the edge go on forever
            if x in (xs[0], xs[-1]) or y in (ys[0], ys[-1]):
                infinite.add(owner)
    return max(size for owner, size in areas.items() if owner not in infinite)

def safe_region(points, limit):
    xs, ys = box(points)
    # look a bit beyond the outermost points
    pad = limit // len(points)
    return sum(sum(distances(points, x, y)) < limit
               for x in range(xs[0] - pad, xs[-1] + pad + 1)
               for y in range(ys[0] - pad, ys[-1] + pad + 1))

example = parse("1, 1\n1, 6\n8, 3\n3, 4\n5, 5\n8, 9")
assert largest_area(example) == 17
assert safe_region(example, 32) == 16

with open("input.txt") as f:
    points = parse(f.read())

print("Part 1:", largest_area(points))
print("Part 2:", safe_region(points, 10000))
