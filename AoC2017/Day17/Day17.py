# A spinning lock: step round a circular buffer, insert the next number,
# repeat. Part 1 is small enough to build for real.
# Part 2 is far too big for that, but 0 never leaves the front, so only the
# position and length are needed: remember whatever last landed just after it.

def after_last(step, last=2017):
    ring = [0]
    pos = 0
    for n in range(1, last + 1):
        # walk forward round the circle, then put the new number after that spot
        pos = (pos + step) % len(ring) + 1
        # slot the new number in
        ring.insert(pos, n)
    return ring[(pos + 1) % len(ring)]

assert after_last(3) == 638

def after_zero(step, last):
    pos = found = 0
    for n in range(1, last + 1):
        pos = (pos + step) % n + 1
        # only care about what lands right after zero
        if pos == 1:
            found = n
    return found

assert after_zero(3, 8) == 5
assert after_zero(3, 9) == 9

with open("input.txt") as f:
    step = int(f.read())

print("Part 1:", after_last(step))
print("Part 2:", after_zero(step, 50_000_000))
