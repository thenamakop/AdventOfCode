# Day 23: A Long Walk
#
# Find the longest hike from the gap in the top row to the gap in the bottom row,
# never stepping on the same tile twice.
#
# Part 1: most of the map is narrow corridor with nothing to decide, so boil it
# down to the forks and how far apart they are. Slopes (^ > v <) only let you
# leave them one way. Then try every route between the forks and keep the longest.
#
# Part 2: the slopes can be climbed after all, so do the same ignoring them. Lots
# more routes to try, but there are only a few dozen forks so it still finishes.


def parse(text):
    return text.strip().split("\n")


# the only way off each kind of slope
SLOPES = {">": (0, 1), "<": (0, -1), "v": (1, 0), "^": (-1, 0)}
ALL_WAYS = list(SLOPES.values())


def neighbours(grid, r, c, slippery):
    tile = grid[r][c]
    ways = [SLOPES[tile]] if slippery and tile in SLOPES else ALL_WAYS
    for dr, dc in ways:
        nr, nc = r + dr, c + dc
        if 0 <= nr < len(grid) and grid[nr][nc] != "#":
            yield nr, nc


def build_graph(grid, slippery):
    start = (0, grid[0].index("."))
    end = (len(grid) - 1, grid[-1].index("."))
    # a fork is any open tile with more than two ways out
    forks = {start, end}
    for r, row in enumerate(grid):
        for c, tile in enumerate(row):
            if tile != "#" and len(list(neighbours(grid, r, c, False))) > 2:
                forks.add((r, c))

    graph = {fork: {} for fork in forks}
    for fork in forks:
        for here in neighbours(grid, *fork, slippery):
            previous, length = fork, 1
            # follow the corridor until it reaches another fork
            while here not in forks:
                ahead = [n for n in neighbours(grid, *here, slippery)
                         if n != previous]
                if not ahead:
                    # dead end, or we tried to climb a slope
                    break
                previous, here = here, ahead[0]
                length += 1
            else:
                graph[fork][here] = max(length, graph[fork].get(here, 0))
    return graph, start, end


def longest(graph, here, end, seen):
    if here == end:
        return 0
    # stays hugely negative if there is no way to the end from here
    best = float("-inf")
    for fork, length in graph[here].items():
        if fork not in seen:
            seen.add(fork)
            best = max(best, length + longest(graph, fork, end, seen))
            seen.remove(fork)
    return best


def longest_hike(grid, slippery):
    graph, start, end = build_graph(grid, slippery)
    return longest(graph, start, end, {start})


example = """
#.#####################
#.......#########...###
#######.#########.#.###
###.....#.>.>.###.#.###
###v#####.#v#.###.#.###
###.>...#.#.#.....#...#
###v###.#.#.#########.#
###...#.#.#.......#...#
#####.#.#.#######.#.###
#.....#.#.#.......#...#
#.#####.#.#.#########v#
#.#...#...#...###...>.#
#.#.#v#######v###.###v#
#...#.>.#...>.>.#.###.#
#####v#.#.###v#.#.###.#
#.....#...#...#.#.#...#
#.#########.###.#.#.###
#...###...#...#...#.###
###.###.#.###v#####v###
#...#...#.#.>.>.#.>.###
#.###.###.#.###.#.#v###
#.....###...###...#...#
#####################.#
"""

assert longest_hike(parse(example), True) == 94
assert longest_hike(parse(example), False) == 154

with open("input.txt") as f:
    grid = parse(f.read())

print("Part 1:", longest_hike(grid, True))
# takes a little while
print("Part 2:", longest_hike(grid, False))
