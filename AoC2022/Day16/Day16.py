# Day 16: Proboscidea Volcanium
#
# Rooms are joined by tunnels, some rooms have a valve, and we have limited
# minutes to open the valves that release the most pressure.
#
# Part 1: most valves release nothing, so only the few useful ones matter.
# First work out how many steps it takes to get between any two rooms. Then try
# every order of visiting the useful valves until time runs out. A valve's whole
# payout is known the moment it opens: flow rate times the minutes left.
#
# Part 2: two of us, 26 minutes each. We never want the same valve twice, so
# note the best score for every group of valves one person can open, then pick
# the two groups with nothing in common that add up to the most.

import re


def parse(text):
    flow, tunnels = {}, {}
    for line in text.strip().split("\n"):
        room, *others = re.findall(r"[A-Z]{2}", line)
        flow[room] = int(re.search(r"\d+", line).group())
        tunnels[room] = others
    return flow, tunnels


def walking_times(tunnels):
    far = 999
    # 1 minute between joined rooms, a silly big number for everything else
    dist = {a: {b: 1 if b in tunnels[a] else far for b in tunnels} for a in tunnels}

    # is it quicker to go from a to b by passing through m?
    for m in tunnels:
        for a in tunnels:
            for b in tunnels:
                dist[a][b] = min(dist[a][b], dist[a][m] + dist[m][b])
    return dist


def best_per_set(flow, tunnels, minutes):
    # for every group of valves we could open, the most pressure it can give
    dist = walking_times(tunnels)
    useful = [v for v in flow if flow[v] > 0]
    best = {}

    # opened is one number, each bit saying whether a valve is on
    def visit(room, left, opened, total):
        best[opened] = max(best.get(opened, 0), total)
        for bit, valve in enumerate(useful):
            if opened & (1 << bit):
                continue
            # walk there, then one more minute to turn it on
            after = left - dist[room][valve] - 1
            if after > 0:
                visit(valve, after, opened | (1 << bit), total + after * flow[valve])

    visit("AA", minutes, 0, 0)
    return best


def alone(flow, tunnels):
    # on our own we just take the best group there is
    return max(best_per_set(flow, tunnels, 30).values())


def with_elephant(flow, tunnels):
    # highest scores first, so we can give up early once nothing can improve
    groups = sorted(best_per_set(flow, tunnels, 26).items(), key=lambda g: -g[1])
    record = 0

    for i, (mine, my_score) in enumerate(groups):
        if my_score * 2 <= record:
            break
        for theirs, their_score in groups[i + 1:]:
            if my_score + their_score <= record:
                break
            # no shared bit means no valve was opened by both of us
            if not mine & theirs:
                record = my_score + their_score
    return record


example = parse("""
Valve AA has flow rate=0; tunnels lead to valves DD, II, BB
Valve BB has flow rate=13; tunnels lead to valves CC, AA
Valve CC has flow rate=2; tunnels lead to valves DD, BB
Valve DD has flow rate=20; tunnels lead to valves CC, AA, EE
Valve EE has flow rate=3; tunnels lead to valves FF, DD
Valve FF has flow rate=0; tunnels lead to valves EE, GG
Valve GG has flow rate=0; tunnels lead to valves FF, HH
Valve HH has flow rate=22; tunnel leads to valve GG
Valve II has flow rate=0; tunnels lead to valves AA, JJ
Valve JJ has flow rate=21; tunnel leads to valve II
""")

assert alone(*example) == 1651
assert with_elephant(*example) == 1707

with open("input.txt") as f:
    cave = parse(f.read())

print("Part 1:", alone(*cave))
print("Part 2:", with_elephant(*cave))
