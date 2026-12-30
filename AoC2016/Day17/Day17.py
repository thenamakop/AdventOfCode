# The open doors depend on the whole path taken, so every path is its own state.
# Breadth first search hands out the winning paths shortest first: part 1 takes
# the first one, part 2 runs them all and keeps the length of the last.

from hashlib import md5

DOORS = (("U", 0, -1), ("D", 0, 1), ("L", -1, 0), ("R", 1, 0))

# every path that ends at the vault, shortest ones first
def paths(code):
    todo = [(0, 0, "")]
    while todo:
        nxt = []
        for x, y, path in todo:
            # reached the vault in the bottom right
            if (x, y) == (3, 3):
                yield path
                continue
            locks = md5((code + path).encode()).hexdigest()
            # a door is open if its letter is b to f and there is a room behind it
            for (step, dx, dy), lock in zip(DOORS, locks):
                if lock in "bcdef" and 0 <= x + dx <= 3 and 0 <= y + dy <= 3:
                    nxt.append((x + dx, y + dy, path + step))
        todo = nxt

def shortest(code):
    return next(paths(code))

def longest(code):
    for path in paths(code):
        pass
    return len(path)

assert shortest("ihgpwlah") == "DDRRRD"
assert shortest("kglvqrro") == "DDUDRLRRUDRD"
assert shortest("ulqzkmiv") == "DRURDRUDDLLDLUURRDULRLDUUDDDRR"
assert longest("ihgpwlah") == 370
assert longest("kglvqrro") == 492
assert longest("ulqzkmiv") == 830

with open("input.txt") as f:
    code = f.read().strip()

print("Part 1:", shortest(code))
print("Part 2:", longest(code))
