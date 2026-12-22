def possible(sides):
    a, b, c = sorted(sides)
    return a + b > c

assert not possible((5, 10, 25))

with open("input.txt") as f:
    rows = [list(map(int, line.split())) for line in f]

print("Part 1:", sum(map(possible, rows)))
