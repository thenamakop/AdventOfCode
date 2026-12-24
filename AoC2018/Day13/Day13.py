# Carts drive around a map of tracks, turning at curves and intersections, and
# we want where the first crash happens. Just simulate it: each tick moves the
# carts one at a time in reading order, checking for a crash after every move.

HEADINGS = {"^": (0, -1), "v": (0, 1), "<": (-1, 0), ">": (1, 0)}

def load(text):
    track = text.split("\n")
    carts = []
    for y, line in enumerate(track):
        for x, c in enumerate(line):
            if c in HEADINGS:
                dx, dy = HEADINGS[c]
                carts.append({"x": x, "y": y, "dx": dx, "dy": dy, "turns": 0})
    return track, carts

def move(cart, track):
    cart["x"] += cart["dx"]
    cart["y"] += cart["dy"]
    piece = track[cart["y"]][cart["x"]]
    dx, dy = cart["dx"], cart["dy"]
    if piece == "/":
        dx, dy = -dy, -dx
    elif piece == "\\":
        dx, dy = dy, dx
    elif piece == "+":
        choice = cart["turns"] % 3
        if choice == 0:  # left
            dx, dy = dy, -dx
        elif choice == 2:  # right
            dx, dy = -dy, dx
        cart["turns"] += 1
    cart["dx"], cart["dy"] = dx, dy

def first_crash(text):
    track, carts = load(text)
    while True:
        for cart in sorted(carts, key=lambda c: (c["y"], c["x"])):
            move(cart, track)
            spot = cart["x"], cart["y"]
            if sum((c["x"], c["y"]) == spot for c in carts) > 1:
                return spot

assert first_crash("|\nv\n|\n|\n|\n^\n|") == (0, 3)
assert first_crash(r"""/->-\
|   |  /----\
| /-+--+-\  |
| | |  | v  |
\-+-/  \-+--/
  \------/   """) == (7, 3)

with open("input.txt") as f:
    text = f.read()

x, y = first_crash(text)
print(f"Part 1: {x},{y}")
