# Collect every key in a maze where each key opens the door of the same letter,
# in as few steps as possible. Only the keys, doors and entrance matter, so first
# shrink the maze to the step counts between neighbouring ones. Then run Dijkstra
# over where the robot stands plus which keys it holds.
# Part 2 walls off the entrance into four robots that share their keys. The same
# search works, moving one robot at a time.

from functools import lru_cache
from heapq import heappop, heappush

STEPS = [(1, 0), (-1, 0), (0, 1), (0, -1)]

def shrink(rows):
    spots = {}
    robots = ""
    for y, row in enumerate(rows):
        for x, mark in enumerate(row):
            if mark == "@":
                mark = str(len(robots))
                robots += mark
            if mark not in "#.":
                spots[x, y] = mark
    links = {}
    for start, name in spots.items():
        links[name] = []
        seen = {start}
        queue = [(start, 0)]
        for (x, y), steps in queue:
            for dx, dy in STEPS:
                ahead = x + dx, y + dy
                if ahead in seen or rows[ahead[1]][ahead[0]] == "#":
                    continue
                seen.add(ahead)
                if ahead in spots:
                    links[name].append((spots[ahead], steps + 1))
                else:
                    queue.append((ahead, steps + 1))
    return robots, links

def collect(rows):
    robots, links = shrink(rows)
    everything = frozenset(name for name in links if name.islower())

    @lru_cache(maxsize=None)
    def reachable(start, keys):
        best = {start: 0}
        heap = [(0, start)]
        found = []
        while heap:
            steps, spot = heappop(heap)
            if steps > best[spot]:
                continue
            if spot.islower() and spot not in keys:
                found.append((spot, steps))
                continue
            # a locked door stops us until we hold its key
            if spot.isupper() and spot.lower() not in keys:
                continue
            for other, more in links[spot]:
                if steps + more < best.get(other, float("inf")):
                    best[other] = steps + more
                    heappush(heap, (steps + more, other))
        return found

    start = (robots, frozenset())
    best = {start: 0}
    heap = [(0, 0, start)]
    pushed = 0
    # always carry on from the route with the fewest steps so far
    while heap:
        steps, _, state = heappop(heap)
        places, keys = state
        if keys == everything:
            return steps
        if steps > best[state]:
            continue
        for i, place in enumerate(places):
            # go and fetch each key we can currently reach
            for key, more in reachable(place, keys):
                after = (places[:i] + key + places[i + 1:], keys | {key})
                if steps + more < best.get(after, float("inf")):
                    best[after] = steps + more
                    pushed += 1
                    heappush(heap, (steps + more, pushed, after))

def split(rows):
    y, x = next((y, row.index("@")) for y, row in enumerate(rows) if "@" in row)
    grid = [list(row) for row in rows]
    for dy, line in enumerate(["@#@", "###", "@#@"]):
        # swap the middle 3 by 3 for four starting points and new walls
        grid[y - 1 + dy][x - 1:x + 2] = line
    return ["".join(row) for row in grid]

def lines(text):
    return text.split()

assert collect(lines("""
#########
#b.A.@.a#
#########""")) == 8

assert collect(lines("""
########################
#f.D.E.e.C.b.A.@.a.B.c.#
######################.#
#d.....................#
########################""")) == 86

assert collect(lines("""
########################
#...............b.C.D.f#
#.######################
#.....@.a.B.c.d.A.e.F.g#
########################""")) == 132

assert collect(lines("""
#################
#i.G..c...e..H.p#
########.########
#j.A..b...f..D.o#
########@########
#k.E..a...g..B.n#
########.########
#l.F..d...h..C.m#
#################""")) == 136

assert collect(lines("""
########################
#@..............ac.GI.b#
###d#e#f################
###A#B#C################
###g#h#i################
########################""")) == 81

assert collect(lines("""
#######
#a.#Cd#
##@#@##
#######
##@#@##
#cB#Ab#
#######""")) == 8

assert collect(lines("""
###############
#d.ABC.#.....a#
######@#@######
###############
######@#@######
#b.....#.....c#
###############""")) == 24

assert collect(lines("""
#############
#DcBa.#.GhKl#
#.###@#@#I###
#e#d#####j#k#
###C#@#@###J#
#fEbA.#.FgHi#
#############""")) == 32

assert collect(lines("""
#############
#g#f.D#..h#l#
#F###e#E###.#
#dCba@#@BcIJ#
#############
#nK.L@#@G...#
#M###N#H###.#
#o#m..#i#jk.#
#############""")) == 72

with open("input.txt") as f:
    rows = lines(f.read())

print("Part 1:", collect(rows))
print("Part 2:", collect(split(rows)))
