# Carts drive around a map of tracks, turning at curves and intersections, and
# we want where the first crash happens. Just simulate it: each tick moves the
# carts one at a time in reading order, checking for a crash after every move.
# In part 2 both carts are removed when they hit, and we want where the last
# one is left once its tick is over.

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
    # corners change which way the cart is heading
    if piece == "/":
        dx, dy = -dy, -dx
    elif piece == "\\":
        dx, dy = dy, dx
    elif piece == "+":
        # at crossroads: left, straight, right, then repeat
        choice = cart["turns"] % 3
        if choice == 0:  # left
            dx, dy = dy, -dx
        elif choice == 2:  # right
            dx, dy = -dy, dx
        cart["turns"] += 1
    cart["dx"], cart["dy"] = dx, dy

def run(text):
    track, carts = load(text)
    first = None
    while len(carts) > 1:
        # top row first, then left to right
        for cart in sorted(carts, key=lambda c: (c["y"], c["x"])):
            if cart.get("dead"):
                continue
            move(cart, track)
            spot = cart["x"], cart["y"]
            hit = [c for c in carts if (c["x"], c["y"]) == spot and not c.get("dead")]
            # two carts on one spot is a crash
            if len(hit) > 1:
                first = first or spot
                for c in hit:
                    c["dead"] = True
        carts = [c for c in carts if not c.get("dead")]
    last = (carts[0]["x"], carts[0]["y"]) if carts else None
    return first, last

assert run("|\nv\n|\n|\n|\n^\n|")[0] == (0, 3)
assert run(r"""/->-\
|   |  /----\
| /-+--+-\  |
| | |  | v  |
\-+-/  \-+--/
  \------/   """)[0] == (7, 3)
assert run(r"""/>-<\  
|   |  
| /<+-\
| | | v
\>+</ |
  |   ^
  \<->/""")[1] == (6, 4)

with open("input.txt") as f:
    text = f.read()

first, last = run(text)
print(f"Part 1: {first[0]},{first[1]}")
print(f"Part 2: {last[0]},{last[1]}")
