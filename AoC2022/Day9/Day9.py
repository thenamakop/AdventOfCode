# The input moves the head of a rope around a grid, and every knot behind it
# follows the one in front. Count the squares the last knot ever visits.
# A knot only moves when the one ahead is more than one square away, and then it
# takes one step towards it, diagonally if needed.
# Part 1 is a rope of 2 knots and Part 2 is a rope of 10, so the same code does
# both.

STEPS = {"U": (0, 1), "D": (0, -1), "L": (-1, 0), "R": (1, 0)}

def sign(n):
    # -1, 0 or 1, the direction to step
    return (n > 0) - (n < 0)

def visited(moves, length):
    knots = [(0, 0)] * length
    seen = {(0, 0)}
    for line in moves.strip().split("\n"):
        way, count = line.split()
        dx, dy = STEPS[way]
        for _ in range(int(count)):
            x, y = knots[0]
            knots[0] = (x + dx, y + dy)
            # let each knot catch up with the one before it
            for i in range(1, length):
                (ax, ay), (x, y) = knots[i - 1], knots[i]
                if abs(ax - x) > 1 or abs(ay - y) > 1:
                    knots[i] = (x + sign(ax - x), y + sign(ay - y))
            seen.add(knots[-1])
    return len(seen)

example = "R 4\nU 4\nL 3\nD 1\nR 4\nD 1\nL 5\nR 2"
larger = "R 5\nU 8\nL 8\nD 3\nR 17\nD 10\nL 25\nU 20"
assert visited(example, 2) == 13
assert visited(example, 10) == 1
assert visited(larger, 10) == 36

with open("input.txt") as f:
    moves = f.read()

print("Part 1:", visited(moves, 2))
print("Part 2:", visited(moves, 10))
