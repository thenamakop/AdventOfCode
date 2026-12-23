# The buffer stays small for part 1, so just build it: step round, insert, and
# read whatever sits after the last value.

def after_last(step, last=2017):
    ring = [0]
    pos = 0
    for n in range(1, last + 1):
        pos = (pos + step) % len(ring) + 1
        ring.insert(pos, n)
    return ring[(pos + 1) % len(ring)]

assert after_last(3) == 638

with open("input.txt") as f:
    step = int(f.read())

print("Part 1:", after_last(step))
