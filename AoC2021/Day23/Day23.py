# Amphipods of four kinds sit in four side rooms off a corridor and must all end
# up in their own room. Each moves only twice: out into the corridor, and later
# from there into its room. A step costs 1, 10, 100 or 1000 by kind. Find the
# cheapest way.
# Every arrangement is a point and every allowed move a priced road between
# them, so this is a shortest path search (Dijkstra). Going straight from room to
# room is just the two moves back to back, so it needs no special case.
# The corridor is a string of 11 spots; each room is a string, top first.
# Part 2 unfolds two more rows into the middle of the rooms, making them four
# deep. The search is the same.

import heapq

KINDS = "ABCD"
PRICE = {"A": 1, "B": 10, "C": 100, "D": 1000}
DOORS = [2, 4, 6, 8]
STOPS = [0, 1, 3, 5, 7, 9, 10]

def clear(hall, start, end):
    # everything between the two spots, and the far one, is empty
    step = 1 if end > start else -1
    return all(hall[i] == "." for i in range(start + step, end + step, step))

def moves(hall, rooms):
    # first: anyone waiting in the corridor who can now go home
    for spot, kind in enumerate(hall):
        if kind == ".":
            continue
        r = KINDS.index(kind)
        room = rooms[r]
        if room.strip("." + kind) or not clear(hall, spot, DOORS[r]):
            continue
        down = room.count(".")
        cost = (abs(spot - DOORS[r]) + down) * PRICE[kind]
        filled = "." * (down - 1) + kind + room[down:]
        yield cost, hall[:spot] + "." + hall[spot + 1:], rooms[:r] + (filled,) + rooms[r + 1:]

    # second: the top one in a room that still needs emptying steps out
    for r, room in enumerate(rooms):
        if not room.strip("." + KINDS[r]):
            continue
        top = room.count(".")
        kind = room[top]
        left = rooms[:r] + ("." * (top + 1) + room[top + 1:],) + rooms[r + 1:]
        for spot in STOPS:
            if clear(hall, DOORS[r], spot):
                cost = (abs(spot - DOORS[r]) + top + 1) * PRICE[kind]
                yield cost, hall[:spot] + kind + hall[spot + 1:], left

def cheapest(rows):
    rooms = tuple("".join(row[i] for row in rows) for i in range(4))
    goal = ("." * 11, tuple(k * len(rows) for k in KINDS))
    start = ("." * 11, rooms)
    best = {start: 0}
    queue = [(0, start)]
    while queue:
        # always continue from the cheapest arrangement so far
        cost, state = heapq.heappop(queue)
        if state == goal:
            return cost
        if cost > best[state]:
            continue
        for extra, hall, after in moves(*state):
            total = cost + extra
            if total < best.get((hall, after), total + 1):
                best[hall, after] = total
                heapq.heappush(queue, (total, (hall, after)))

def unfold(rows):
    return [rows[0], "DCBA", "DBAC", rows[1]]

def parse(text):
    # one string of four letters for each row of the rooms
    return [line.replace("#", "").strip() for line in text.split("\n") if set(line) & set(KINDS)]

example = """#############
#...........#
###B#C#B#D###
  #A#D#C#A#
  #########"""
assert cheapest(parse(example)) == 12521
assert cheapest(unfold(parse(example))) == 44169

with open("input.txt") as f:
    rows = parse(f.read())

print("Part 1:", cheapest(rows))
print("Part 2:", cheapest(unfold(rows)))
