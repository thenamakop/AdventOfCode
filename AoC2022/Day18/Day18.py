# Day 18: Boiling Boulders
#
# The lava drop is made of little 1x1x1 cubes. We want its surface area.
#
# Part 1: every cube has six faces. A face only counts if there is no other cube
# right next to it, so keep the cubes in a set and look at all six neighbours.
#
# Part 2: air trapped inside does not count. Start outside the drop and let the
# steam spread through a box slightly bigger than it. Every time the steam bumps
# into a lava cube, that is one face on the outside.


def parse(text):
    return {tuple(map(int, line.split(","))) for line in text.split()}


# the six spots that share a side with this cube
def neighbours(x, y, z):
    yield from ((x + 1, y, z), (x - 1, y, z), (x, y + 1, z),
                (x, y - 1, z), (x, y, z + 1), (x, y, z - 1))


def surface(cubes):
    # count every side with no cube up against it
    return sum(n not in cubes for c in cubes for n in neighbours(*c))


def outer_surface(cubes):
    # one empty layer all round, so the steam can get to every side
    low = min(min(c) for c in cubes) - 1
    high = max(max(c) for c in cubes) + 1

    start = (low, low, low)
    steam = {start}
    todo = [start]
    faces = 0

    # let the steam spread, counting each time it bumps into lava
    while todo:
        for n in neighbours(*todo.pop()):
            if n in cubes:
                faces += 1
            elif n not in steam and all(low <= v <= high for v in n):
                steam.add(n)
                todo.append(n)

    return faces


example = parse("""
2,2,2
1,2,2
3,2,2
2,1,2
2,3,2
2,2,1
2,2,3
2,2,4
2,2,6
1,2,5
3,2,5
2,1,5
2,3,5
""")

assert surface(example) == 64
assert outer_surface(example) == 58

with open("input.txt") as f:
    cubes = parse(f.read())

print("Part 1:", surface(cubes))
print("Part 2:", outer_surface(cubes))
