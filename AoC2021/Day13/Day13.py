# A sheet of see-through paper with dots on it, folded along the lines given.
# Part 1 counts the dots still visible after the first fold.
# Folding mirrors anything past the line back over it: a coordinate v beyond the
# fold f ends up at 2f - v. Keeping the dots in a set merges the ones that land
# on top of each other.
# Part 2 does every fold, and the dots left over spell out eight letters, so
# draw them and read them off.

def parse(text):
    points, instructions = text.strip().split("\n\n")
    dots = {tuple(map(int, p.split(","))) for p in points.split("\n")}
    folds = []
    for row in instructions.split("\n"):
        axis, at = row.split()[-1].split("=")
        folds.append((axis, int(at)))
    return dots, folds

def fold(dots, axis, at):
    # a dot past the fold lands the same distance on the other side
    def back(v):
        return 2 * at - v if v > at else v
    if axis == "x":
        return {(back(x), y) for x, y in dots}
    return {(x, back(y)) for x, y in dots}

def draw(dots, folds):
    for axis, at in folds:
        dots = fold(dots, axis, at)
    # print the dots as a picture so the letters can be read
    width = max(x for x, y in dots) + 1
    height = max(y for x, y in dots) + 1
    return "\n".join("".join("#" if (x, y) in dots else " " for x in range(width))
                     for y in range(height))

example = """6,10
0,14
9,10
0,3
10,4
4,11
6,0
6,12
4,1
0,13
10,12
3,4
3,0
8,4
1,10
2,14
8,10
9,0

fold along y=7
fold along x=5"""
dots, folds = parse(example)
assert len(fold(dots, *folds[0])) == 17
assert draw(dots, folds) == "\n".join(["#####", "#   #", "#   #", "#   #", "#####"])

with open("input.txt") as f:
    dots, folds = parse(f.read())

print("Part 1:", len(fold(dots, *folds[0])))
print("Part 2:")
print(draw(dots, folds))
