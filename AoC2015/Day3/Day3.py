# "How many houses at least once" means counting distinct points, and a set does
# that for free. Each arrow is a small (dx, dy) step.
# Part 2 is the same walk with two walkers taking turns, so i % 2 picks who moves.

with open("input.txt") as f:
    moves = f.read().strip()

dirs = {"^": (0, 1), "v": (0, -1), ">": (1, 0), "<": (-1, 0)}

# start at the first house and note every house we stand on
x = y = 0
visited = {(0, 0)}
for m in moves:
    dx, dy = dirs[m]
    x += dx
    y += dy
    visited.add((x, y))

# santa and robo-santa alternate moves
pos = [[0, 0], [0, 0]]
visited2 = {(0, 0)}
for i, m in enumerate(moves):
    dx, dy = dirs[m]
    # even moves are Santa's, odd moves are the robot's
    p = pos[i % 2]
    p[0] += dx
    p[1] += dy
    visited2.add(tuple(p))

print("Part 1:", len(visited))
print("Part 2:", len(visited2))
