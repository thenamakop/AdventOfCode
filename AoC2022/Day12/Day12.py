# Day 12: Hill Climbing Algorithm
#
# The map is a grid of heights. We can step up, down, left or right, and only
# climb one letter at a time (dropping down is fine). We want the fewest steps
# from S to E.
#
# Part 1: flood outwards from S one step at a time. The first time the flood
# touches E, the number of steps taken is the answer.
#
# Part 2: any "a" square can be the start. No need to try them one by one,
# just begin the flood from all of them at the same time.


def height(c):
    # S and E are only labels, underneath they are a low and a high square
    return ord({"S": "a", "E": "z"}.get(c, c))


def steps(grid, starts):
    seen = set(starts)
    edge = list(starts)
    count = 0

    # spread out one step at a time, so the first touch of E is the shortest way
    while edge:
        count += 1
        further = []

        for r, c in edge:
            for nr, nc in (r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1):
                # off the map, or somewhere we have already been
                if not (0 <= nr < len(grid) and 0 <= nc < len(grid[0])):
                    continue
                if (nr, nc) in seen or height(grid[nr][nc]) > height(grid[r][c]) + 1:
                    continue
                if grid[nr][nc] == "E":
                    return count
                seen.add((nr, nc))
                further.append((nr, nc))

        edge = further


def find(grid, letters):
    # every square carrying one of these letters
    return [(r, c) for r, row in enumerate(grid) for c, x in enumerate(row) if x in letters]


example = """Sabqponm
abcryxxl
accszExk
acctuvwj
abdefghi""".split("\n")

assert steps(example, find(example, "S")) == 31
assert steps(example, find(example, "Sa")) == 29

with open("input.txt") as f:
    grid = f.read().split()

print("Part 1:", steps(grid, find(grid, "S")))
print("Part 2:", steps(grid, find(grid, "Sa")))
