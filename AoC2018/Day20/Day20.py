# The input is a regex of compass moves that walks through every door in a
# building, and we want the room that takes the most doors to reach. Follow the
# regex with a stack, going back to where a group started at each | or ), and
# note every door. Then a breadth first search gives the distance to each room.
# This leans on the groups in the input being detours that lead back.
# Part 2 counts the rooms at least 1000 doors away, from the same distances.

MOVES = {"N": (0, -1), "S": (0, 1), "E": (1, 0), "W": (-1, 0)}

def doors(regex):
    links = {(0, 0): set()}
    starts = []
    here = (0, 0)
    for ch in regex.strip()[1:-1]:
        if ch == "(":
            # remember where the path forks so we can come back
            starts.append(here)
        elif ch == "|":
            here = starts[-1]
        elif ch == ")":
            here = starts.pop()
        else:
            dx, dy = MOVES[ch]
            room = (here[0] + dx, here[1] + dy)
            links[here].add(room)
            links.setdefault(room, set()).add(here)
            here = room
    return links

def distances(links):
    dist = {(0, 0): 0}
    queue = [(0, 0)]
    for room in queue:  # grows while we walk it
        # rooms we reach for the first time are one door further
        for other in links[room]:
            if other not in dist:
                dist[other] = dist[room] + 1
                queue.append(other)
    return dist

def furthest(regex):
    return max(distances(doors(regex)).values())

assert furthest("^WNE$") == 3
assert furthest("^ENWWW(NEEE|SSE(EE|N))$") == 10
assert furthest("^ENNWSWW(NEWS|)SSSEEN(WNSE|)EE(SWEN|)NNN$") == 18
assert furthest("^ESSWWN(E|NNENN(EESS(WNSE|)SSS|WWWSSSSE(SW|NNNE)))$") == 23
assert furthest("^WSSEESWWWNW(S|NENNEEEENN(ESSSSW(NWSW|SSEN)|WSWWN(E|WWS(E|SS))))$") == 31

with open("input.txt") as f:
    regex = f.read()

dist = distances(doors(regex))
print("Part 1:", max(dist.values()))
print("Part 2:", sum(d >= 1000 for d in dist.values()))
