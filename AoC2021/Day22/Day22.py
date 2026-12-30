# A huge 3D grid of cubes, all off. Each step switches every cube inside a box on
# or off. Count the cubes left on. Part 1 only cares about -50 to 50.
# Too many cubes to set one by one, so keep a tally of boxes that each count +1
# or -1. A new box first cancels whatever it overlaps (add the overlap with the
# opposite sign), then counts itself if it turns things on. Total the volumes.
# Part 2 drops the limit and runs every step, which the box tally handles.

import re
from collections import Counter

def overlap(a, b):
    # the part the two boxes share, if there is any
    box = (max(a[0], b[0]), min(a[1], b[1]),
           max(a[2], b[2]), min(a[3], b[3]),
           max(a[4], b[4]), min(a[5], b[5]))
    if box[0] <= box[1] and box[2] <= box[3] and box[4] <= box[5]:
        return box
    return None

def reboot(steps, limit=None):
    boxes = Counter()
    for on, box in steps:
        if limit:
            box = overlap(box, (-limit, limit) * 3)
            if not box:
                continue
        changes = Counter()
        # cancel anything already counted inside the new box
        for other, sign in boxes.items():
            shared = overlap(box, other)
            if shared and sign:
                changes[shared] -= sign
        if on:
            changes[box] += 1
        boxes.update(changes)
    # add up the size of every box, taking away the negative ones
    return sum(sign * (x2 - x1 + 1) * (y2 - y1 + 1) * (z2 - z1 + 1)
               for (x1, x2, y1, y2, z1, z2), sign in boxes.items())

def parse(text):
    return [(line.startswith("on"), tuple(map(int, re.findall(r"-?\d+", line))))
            for line in text.strip().split("\n")]

def read(name):
    with open(name) as f:
        return parse(f.read())

small = parse("""
on x=10..12,y=10..12,z=10..12
on x=11..13,y=11..13,z=11..13
off x=9..11,y=9..11,z=9..11
on x=10..10,y=10..10,z=10..10
""")
assert reboot(small) == 39
assert reboot(read("example.txt"), 50) == 590784
assert reboot(read("example2.txt")) == 2758514936282235

steps = read("input.txt")
print("Part 1:", reboot(steps, 50))
print("Part 2:", reboot(steps))
