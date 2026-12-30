# Breadth first search over (elevator floor, where everything is), so the first
# time everything is on top is the fewest moves. Each element is a (chip floor,
# generator floor) pair, and the pairs are interchangeable, so sorting them cuts
# the search down enormously.
# Part 2 is the same search with two more pairs on the first floor.

import re
from itertools import combinations

def parse(lines):
    chips, gens = {}, {}
    for floor, line in enumerate(lines):
        for name in re.findall(r"(\w+)-compatible microchip", line):
            chips[name] = floor
        for name in re.findall(r"(\w+) generator", line):
            gens[name] = floor
    return [(chips[name], gens[name]) for name in chips]

def safe(pairs):
    # floors that have a generator on them
    powered = {gen for _, gen in pairs}
    # a chip is fried if another generator is around and its own is not
    return all(chip == gen or chip not in powered for chip, gen in pairs)

def moves(floor, pairs):
    here = [(i, j) for i, pair in enumerate(pairs) for j in (0, 1) if pair[j] == floor]
    # the lift goes one floor up or down
    for new in (floor - 1, floor + 1):
        if not 0 <= new <= 3:
            continue
        # the lift can carry one or two things at a time
        for load in [*combinations(here, 1), *combinations(here, 2)]:
            moved = [list(pair) for pair in pairs]
            for i, j in load:
                moved[i][j] = new
            # which element is which doesn't matter, so sort to skip lookalike states
            moved = tuple(sorted(map(tuple, moved)))
            if safe(moved):
                yield new, moved

def fewest(pairs):
    goal = (3, ((3, 3),) * len(pairs))
    start = (0, tuple(sorted(pairs)))
    seen = {start}
    todo = [start]
    steps = 0
    # try every possible one move further each time round
    while goal not in seen:
        steps += 1
        nxt = []
        for state in todo:
            for new in moves(*state):
                if new not in seen:
                    seen.add(new)
                    nxt.append(new)
        todo = nxt
    return steps

example = """The first floor contains a hydrogen-compatible microchip and a lithium-compatible microchip.
The second floor contains a hydrogen generator.
The third floor contains a lithium generator.
The fourth floor contains nothing relevant."""
assert fewest(parse(example.splitlines())) == 11

with open("input.txt") as f:
    pairs = parse(f.read().splitlines())

print("Part 1:", fewest(pairs))
# the elerium and dilithium pairs both sit on the first floor
print("Part 2:", fewest(pairs + [(0, 0), (0, 0)]))
