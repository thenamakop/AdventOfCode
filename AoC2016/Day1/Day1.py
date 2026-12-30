# Walk the moves one block at a time, holding a heading (dx, dy) that turns
# with each R or L. Part 1 is the distance to the last block visited, part 2 to
# the first block that shows up a second time.

def walk(text):
    x = y = 0
    dx, dy = 0, 1
    for move in text.split(", "):
        # turn right or left before walking
        if move[0] == "R":
            dx, dy = dy, -dx
        else:
            dx, dy = -dy, dx
        for _ in range(int(move[1:])):
            x += dx
            y += dy
            yield x, y

def away(text):
    # where we ended up, counted in city blocks
    x, y = list(walk(text))[-1]
    return abs(x) + abs(y)

def twice(text):
    seen = {(0, 0)}
    for x, y in walk(text):
        # we have been on this corner before
        if (x, y) in seen:
            return abs(x) + abs(y)
        seen.add((x, y))

assert twice("R8, R4, R4, R8") == 4
assert away("R2, L3") == 5
assert away("R2, R2, R2") == 2
assert away("R5, L5, R5, R3") == 12

with open("input.txt") as f:
    moves = f.read().strip()

print("Part 1:", away(moves))
print("Part 2:", twice(moves))
