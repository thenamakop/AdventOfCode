# Hash door id + 0, 1, 2... and keep the hashes that start with five zeros.
# Part 1 takes the sixth character in the order found.
# Part 2 treats the sixth as a position and the seventh as the letter.

from hashlib import md5
from itertools import count

def interesting(door):
    for n in count():
        h = md5(f"{door}{n}".encode()).hexdigest()
        # only hashes starting with five zeros count
        if h.startswith("00000"):
            yield h

def password(door):
    out = ""
    for h in interesting(door):
        out += h[5]
        if len(out) == 8:
            return out

def by_position(door):
    out = [None] * 8
    for h in interesting(door):
        # only positions 0 to 7 exist, and the first letter to land there stays
        pos = int(h[5], 16)
        if pos < 8 and out[pos] is None:
            out[pos] = h[6]
            if None not in out:
                return "".join(out)

assert password("abc") == "18f47a30"
assert by_position("abc") == "05ace8e3"

with open("input.txt") as f:
    door = f.read().strip()

print("Part 1:", password(door))
print("Part 2:", by_position(door))
