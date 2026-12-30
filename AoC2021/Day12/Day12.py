# A cave map given as pairs of connected caves. Count the different ways from
# start to end. Big caves (capitals) can be visited as often as you like, small
# ones only once.
# Depth first search, remembering which caves are used up along the way. It
# always finishes because no two big caves are joined to each other.
# Part 2 allows one small cave, other than start and end, to be visited a second
# time, so the search also carries whether that spare visit is still unused.

from collections import defaultdict

def parse(rows):
    links = defaultdict(list)
    # tunnels work both ways, so note each one from both ends
    for row in rows:
        a, b = row.split("-")
        links[a].append(b)
        links[b].append(a)
    return links

def paths(links, spare=False, cave="start", seen=frozenset()):
    if cave == "end":
        return 1
    # remember small caves so we don't wander into them again
    if cave.islower():
        seen = seen | {cave}
    total = 0
    for n in links[cave]:
        if n not in seen:
            total += paths(links, spare, n, seen)
        # use up the one allowed second visit
        elif spare and n != "start":
            total += paths(links, False, n, seen)
    return total

first = parse("start-A start-b A-c A-b b-d A-end b-end".split())
second = parse("""dc-end HN-start start-kj dc-start dc-HN LN-dc HN-end
kj-sa kj-HN kj-dc""".split())
third = parse("""fs-end he-DX fs-he start-DX pj-DX end-zg zg-sl zg-pj pj-he
RW-he fs-DX pj-RW zg-RW start-pj he-WI zg-he pj-fs start-RW""".split())
assert paths(first) == 10
assert paths(second) == 19
assert paths(third) == 226
assert paths(first, True) == 36
assert paths(second, True) == 103
assert paths(third, True) == 3509

with open("input.txt") as f:
    caves = parse(f.read().split())

print("Part 1:", paths(caves))
print("Part 2:", paths(caves, True))
