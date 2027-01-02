# Day 25: Snowverload
#
# A wiring diagram of hundreds of components. Cutting exactly three wires splits
# them into two groups. Multiply the sizes of the groups.
#
# Part 1: send "water" from one component to another, one wire-path at a time,
# never using a wire twice the same way. If they are on opposite sides, only three
# paths get through, because each has to use one of the three special wires. Then
# whatever can still be reached from the start is that start's whole group.
#
# There is no part 2 puzzle on day 25.


def parse(text):
    graph = {}
    for line in text.strip().split("\n"):
        name, others = line.split(": ")
        for other in others.split():
            # wires work both ways
            graph.setdefault(name, set()).add(other)
            graph.setdefault(other, set()).add(name)
    return graph


def explore(graph, start, used):
    # breadth first, remembering how we got to each component
    came_from = {start: None}
    queue = [start]
    for here in queue:
        for nxt in graph[here]:
            if nxt not in came_from and (here, nxt) not in used:
                came_from[nxt] = here
                queue.append(nxt)
    return came_from


def reachable_after_three_paths(graph, start, goal):
    used = set()
    for _ in range(3):
        came_from = explore(graph, start, used)
        here = goal
        while here != start:
            back = came_from[here]
            # going back along a used wire just frees it up again
            if (here, back) in used:
                used.remove((here, back))
            else:
                used.add((back, here))
            here = back
    return explore(graph, start, used)


def split_product(graph):
    start = next(iter(graph))
    # roughly half of all components are on the far side, so this is quick
    for goal in graph:
        if goal == start:
            continue
        group = reachable_after_three_paths(graph, start, goal)
        if goal not in group:
            return len(group) * (len(graph) - len(group))


example = """
jqt: rhn xhk nvd
rsh: frs pzl lsr
xhk: hfx
cmg: qnr nvd lhk bvb
rhn: xhk bvb hfx
bvb: xhk hfx
pzl: lsr hfx nvd
qnr: nvd
ntq: jqt hfx bvb xhk
nvd: lhk
lsr: lhk
rzs: qnr cmg lsr rsh
frs: qnr lhk lsr
"""

assert split_product(parse(example)) == 54

with open("input.txt") as f:
    graph = parse(f.read())

print("Part 1:", split_product(graph))
