# Scanners each list the beacons near them, measured from their own position, and
# we don't know where they are or which way they are turned (24 options). Two
# scanners that share at least 12 beacons can be lined up. Count all beacons.
# Start from scanner 0 and keep attaching scanners to it. The distances between
# beacons don't change when a scanner turns or moves, so use them to skip pairs
# that can't overlap (12 shared beacons means 66 shared distances). For the rest,
# try each turn and look for one shift that makes 12 beacons land on each other.
# Part 2: that shift is where the scanner sits, so keep it and find the two
# scanners furthest apart (adding up the x, y and z gaps).

from collections import Counter
from itertools import combinations, permutations, product

# (which axes, which signs), keeping only real turns and no mirror images
TURNS = [(axes, signs)
         for axes in permutations(range(3))
         for signs in product((1, -1), repeat=3)
         if signs[0] * signs[1] * signs[2] == (1 if axes in ((0, 1, 2), (1, 2, 0), (2, 0, 1)) else -1)]

def distances(beacons):
    return Counter(sum((p - q) ** 2 for p, q in zip(a, b))
                   for a, b in combinations(beacons, 2))

def line_up(known, loose):
    # try each way the scanner could be facing
    for axes, signs in TURNS:
        turned = [tuple(b[i] * s for i, s in zip(axes, signs)) for b in loose]
        shifts = Counter((a[0] - b[0], a[1] - b[1], a[2] - b[2])
                         for a in known for b in turned)
        # if 12 beacons agree on the same gap, the two scanners overlap
        shift, count = shifts.most_common(1)[0]
        if count >= 12:
            moved = [tuple(p + d for p, d in zip(b, shift)) for b in turned]
            return moved, shift
    return None

def assemble(scanners):
    prints = [distances(s) for s in scanners]
    placed = {0: scanners[0]}
    spots = [(0, 0, 0)]
    waiting = [0]
    # keep bolting scanners onto the ones already placed
    while waiting:
        a = waiting.pop()
        for b in range(len(scanners)):
            if b in placed or (prints[a] & prints[b]).total() < 66:
                continue
            found = line_up(placed[a], scanners[b])
            if found:
                placed[b] = found[0]
                spots.append(found[1])
                waiting.append(b)
    assert len(placed) == len(scanners)
    return {beacon for beacons in placed.values() for beacon in beacons}, spots

def furthest(spots):
    return max(sum(abs(p - q) for p, q in zip(a, b)) for a, b in combinations(spots, 2))

def read(name):
    with open(name) as f:
        blocks = f.read().strip().split("\n\n")
    return [[tuple(map(int, line.split(","))) for line in block.split("\n")[1:]]
            for block in blocks]

assert len(TURNS) == 24
beacons, spots = assemble(read("example.txt"))
assert len(beacons) == 79
assert furthest(spots) == 3621

beacons, spots = assemble(read("input.txt"))
print("Part 1:", len(beacons))
print("Part 2:", furthest(spots))
