# A map of cave floor heights, one digit per spot. A low point is lower than all
# of its up, down, left and right neighbours.
# Part 1 finds the low points and adds up one more than each height. Keep the
# map as a dict so that stepping off the edge is easy to check for.
# Part 2 wants the basins that drain into each low point, and multiplies the
# sizes of the three biggest. Basins are walled off by 9s, so flood outwards
# from each low point and stop at them.

def parse(rows):
    return {(x, y): int(c) for y, row in enumerate(rows) for x, c in enumerate(row)}

def around(heights, x, y):
    spots = [(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)]
    return [s for s in spots if s in heights]

def low_points(heights):
    # keep the spots that are lower than everything next to them
    return [p for p in heights
            if all(heights[p] < heights[n] for n in around(heights, *p))]

def risk(heights):
    return sum(heights[p] + 1 for p in low_points(heights))

def size(heights, start):
    # spread out from the low point like water, stopping at the 9s
    seen = {start}
    todo = [start]
    while todo:
        for n in around(heights, *todo.pop()):
            if heights[n] < 9 and n not in seen:
                seen.add(n)
                todo.append(n)
    return len(seen)

def basins(heights):
    sizes = sorted(size(heights, p) for p in low_points(heights))
    return sizes[-1] * sizes[-2] * sizes[-3]

example = parse("2199943210 3987894921 9856789892 8767896789 9899965678".split())
assert risk(example) == 15
assert basins(example) == 1134

with open("input.txt") as f:
    heights = parse(f.read().split())

print("Part 1:", risk(heights))
print("Part 2:", basins(heights))
