# Day 15: Beacon Exclusion Zone
#
# Every sensor knows its closest beacon, so nothing else can be as near to it.
# "Near" means steps across plus steps down, which makes a diamond around each
# sensor where no other beacon can hide.
#
# Part 1: one row cuts each diamond into a simple left-to-right stretch. Merge
# the overlapping stretches, add up their lengths, then take away any beacon
# that already sits on that row.
#
# Part 2: exactly one spot in a big square is not covered. Go row by row with
# the same merged stretches until one row has a gap. It takes a little while
# (four million rows at most), but it is simple.

import re


def parse(text):
    sensors = []
    for line in text.strip().split("\n"):
        sx, sy, bx, by = map(int, re.findall(r"-?\d+", line))
        reach = abs(sx - bx) + abs(sy - by)
        sensors.append((sx, sy, reach, bx, by))
    return sensors


def covered(sensors, row):
    stretches = []
    for sx, sy, reach, bx, by in sensors:
        # the further the row is from the sensor, the narrower the diamond
        half = reach - abs(sy - row)
        if half >= 0:
            stretches.append((sx - half, sx + half))

    merged = []
    # glue together stretches that touch, so nothing is counted twice
    for left, right in sorted(stretches):
        if merged and left <= merged[-1][1] + 1:
            merged[-1][1] = max(merged[-1][1], right)
        else:
            merged.append([left, right])
    return merged


def no_beacon(sensors, row):
    total = sum(right - left + 1 for left, right in covered(sensors, row))
    # a set, because several sensors can point at the same beacon
    beacons = {bx for sx, sy, reach, bx, by in sensors if by == row}
    return total - len(beacons)


def frequency(sensors, size):
    # the hidden beacon is the one spot in the square no sensor reaches
    for row in range(size + 1):
        x = 0
        # walk along the row, jumping over each stretch that covers us
        for left, right in covered(sensors, row):
            if left <= x:
                x = max(x, right + 1)
        if x <= size:
            return x * 4000000 + row


example = parse("""
Sensor at x=2, y=18: closest beacon is at x=-2, y=15
Sensor at x=9, y=16: closest beacon is at x=10, y=16
Sensor at x=13, y=2: closest beacon is at x=15, y=3
Sensor at x=12, y=14: closest beacon is at x=10, y=16
Sensor at x=10, y=20: closest beacon is at x=10, y=16
Sensor at x=14, y=17: closest beacon is at x=10, y=16
Sensor at x=8, y=7: closest beacon is at x=2, y=10
Sensor at x=2, y=0: closest beacon is at x=2, y=10
Sensor at x=0, y=11: closest beacon is at x=2, y=10
Sensor at x=20, y=14: closest beacon is at x=25, y=17
Sensor at x=17, y=20: closest beacon is at x=21, y=22
Sensor at x=16, y=7: closest beacon is at x=15, y=3
Sensor at x=14, y=3: closest beacon is at x=15, y=3
Sensor at x=20, y=1: closest beacon is at x=15, y=3
""")

assert no_beacon(example, 10) == 26
assert frequency(example, 20) == 56000011

with open("input.txt") as f:
    sensors = parse(f.read())

print("Part 1:", no_beacon(sensors, 2000000))
print("Part 2:", frequency(sensors, 4000000))
