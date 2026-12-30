# A grid of sea cucumbers, some heading east (>) and some south (v). Each step
# all the east ones with a free spot ahead move at once, then all the south ones.
# Going off one side brings you back on the other. Find the first step where
# nothing moves.
# Keep each herd as a set of spots. A whole herd moves by looking at the board as
# it was before any of them moved; % handles the wrapping.

def settle(rows):
    height, width = len(rows), len(rows[0])
    east = {(x, y) for y, row in enumerate(rows) for x, c in enumerate(row) if c == ">"}
    south = {(x, y) for y, row in enumerate(rows) for x, c in enumerate(row) if c == "v"}
    step = 0
    while True:
        # one step: east-facing ones move first, then south-facing
        step += 1
        before = east, south
        taken = east | south
        east = {((x + 1) % width, y) if ((x + 1) % width, y) not in taken else (x, y)
                for x, y in east}
        taken = east | south
        south = {(x, (y + 1) % height) if (x, (y + 1) % height) not in taken else (x, y)
                 for x, y in south}
        # nobody moved, so we are done
        if (east, south) == before:
            return step

example = """v...>>.vv>
.vv>>.vv..
>>.>v>...v
>>v>>.>.v.
v>v.vv.v..
>.>>..v...
.vv..>.>v.
v.v..>>v.v
....v..v.>""".split("\n")
assert settle(example) == 58

with open("input.txt") as f:
    rows = f.read().split()

print("Part 1:", settle(rows))
