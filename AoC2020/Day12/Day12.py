# Follow ship directions and report the Manhattan distance travelled. Complex
# numbers hold positions, so a quarter turn is just multiplying by 1j or -1j.
# Part 1 moves the ship itself along a heading. Part 2 moves a waypoint instead,
# turns it around the ship, and F jumps the ship toward it.

COMPASS = {"N": 1j, "S": -1j, "E": 1, "W": -1}

def sail(moves, heading, waypoint):
    ship = 0
    for move in moves:
        action, value = move[0], int(move[1:])
        if action == "F":
            # move forward towards wherever we are pointing
            ship += heading * value
        elif action == "L":
            # turning is just a multiplication with these "imaginary" numbers
            heading *= 1j ** (value // 90)
        elif action == "R":
            heading *= (-1j) ** (value // 90)
        elif waypoint:
            heading += COMPASS[action] * value
        else:
            ship += COMPASS[action] * value
    return round(abs(ship.real) + abs(ship.imag))

example = ["F10", "N3", "F7", "R90", "F11"]
assert sail(example, 1, False) == 25
assert sail(example, 10 + 1j, True) == 286

with open("input.txt") as f:
    moves = f.read().split()

print("Part 1:", sail(moves, 1, False))
print("Part 2:", sail(moves, 10 + 1j, True))
