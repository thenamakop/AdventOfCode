from hashlib import md5
from itertools import count

def interesting(door):
    for n in count():
        h = md5(f"{door}{n}".encode()).hexdigest()
        if h.startswith("00000"):
            yield h

def password(door):
    out = ""
    for h in interesting(door):
        out += h[5]
        if len(out) == 8:
            return out

assert password("abc") == "18f47a30"

with open("input.txt") as f:
    door = f.read().strip()

print("Part 1:", password(door))
