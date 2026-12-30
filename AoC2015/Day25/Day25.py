# Two steps: turn (row, column) into the position in the diagonal order (that is
# triangle numbers), then jump straight to that code.
# Each code is the last one times a constant, mod a number, so three-argument pow
# does millions of steps at once.

import re

def code(row, col):
    d = row + col - 1
    # how many codes come before this square, counting along the diagonals
    n = d * (d - 1) // 2 + col
    # jump straight to that code instead of working out every one before it
    return 20151125 * pow(252533, n - 1, 33554393) % 33554393

assert code(2, 1) == 31916031
assert code(4, 2) == 32451966
assert code(1, 5) == 10071777
assert code(6, 6) == 27995004

with open("input.txt") as f:
    row, col = map(int, re.findall(r"\d+", f.read()))

print("Part 1:", code(row, col))
