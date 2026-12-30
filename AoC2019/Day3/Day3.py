# Two wires run out from the same spot on a grid and we want where they cross.
# Walk each one square by square, noting how many steps it took to first get
# there. The squares in both are the crossings.
# Part 1 takes the crossing nearest the start by walking distance, part 2 the one
# where the two wires' step counts add up to the least.

MOVES = {"U": (0, -1), "D": (0, 1), "L": (-1, 0), "R": (1, 0)}

def trace(wire):
    steps = {}
    x = y = count = 0
    for move in wire.split(","):
        dx, dy = MOVES[move[0]]
        # step along one square at a time, counting as we go
        for _ in range(int(move[1:])):
            x, y, count = x + dx, y + dy, count + 1
            # remember only the first time the wire passes this spot
            steps.setdefault((x, y), count)
    return steps

def crossings(first, second):
    a, b = trace(first), trace(second)
    # spots that both wires go through
    both = a.keys() & b.keys()
    nearest = min(abs(x) + abs(y) for x, y in both)
    quickest = min(a[spot] + b[spot] for spot in both)
    return nearest, quickest

assert crossings("R8,U5,L5,D3", "U7,R6,D4,L4") == (6, 30)
assert crossings("R75,D30,R83,U83,L12,D49,R71,U7,L72",
                 "U62,R66,U55,R34,D71,R55,D58,R83") == (159, 610)
assert crossings("R98,U47,R26,D63,R33,U87,L62,D20,R33,U53,R51",
                 "U98,R91,D20,R16,D67,R40,U7,R15,U6,R7") == (135, 410)

with open("input.txt") as f:
    first, second = f.read().split()

part1, part2 = crossings(first, second)
print("Part 1:", part1)
print("Part 2:", part2)
