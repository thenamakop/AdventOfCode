# Each keypad is just a set of (row, col) spots that have a key. Move only if the
# target spot exists, so the edges take care of themselves.
# Part 2 is the same walk on the diamond shaped pad.

moves = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}

def code(lines, pad):
    keys = {(r, c): k for r, row in enumerate(pad) for c, k in enumerate(row) if k != " "}
    # begin on the 5 button
    r, c = next(pos for pos, k in keys.items() if k == "5")
    out = ""
    for line in lines:
        for m in line:
            dr, dc = moves[m]
            # ignore a move that would slide off the keypad
            if (r + dr, c + dc) in keys:
                r, c = r + dr, c + dc
        out += keys[r, c]
    return out

square = ["123", "456", "789"]
diamond = ["  1  ", " 234 ", "56789", " ABC ", "  D  "]

example = ["ULL", "RRDDD", "LURDL", "UUUUD"]
assert code(example, square) == "1985"
assert code(example, diamond) == "5DB3"

with open("input.txt") as f:
    lines = f.read().split()

print("Part 1:", code(lines, square))
print("Part 2:", code(lines, diamond))
