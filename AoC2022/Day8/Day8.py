# The input is a grid of tree heights. From each tree, look in all four
# directions out to the edge. For Part 1 a tree is visible if any one of those
# lines holds only shorter trees. For Part 2 count how far you can see along
# each line before a tree at least as tall blocks you, and multiply the four.
# The grid is small (99 by 99), so checking every tree one by one is plenty.

def views(grid, r, c):
    # the trees left, right, up and down, each listed from nearest to farthest
    row = grid[r]
    column = [line[c] for line in grid]
    return row[:c][::-1], row[c + 1:], column[:r][::-1], column[r + 1:]

def visible(grid):
    return sum(
        # all() of an empty view is True, so edge trees count on their own
        any(all(t < height for t in view) for view in views(grid, r, c))
        for r, row in enumerate(grid)
        for c, height in enumerate(row)
    )

def distance(view, height):
    for seen, tree in enumerate(view, 1):
        # the blocking tree is still one you can see
        if tree >= height:
            return seen
    return len(view)

def best_view(grid):
    best = 0
    for r, row in enumerate(grid):
        for c, height in enumerate(row):
            score = 1
            for view in views(grid, r, c):
                score *= distance(view, height)
            best = max(best, score)
    return best

# heights are single digits, so comparing them as characters works fine
example = "30373\n25512\n65332\n33549\n35390".split()
assert visible(example) == 21
assert best_view(example) == 8

with open("input.txt") as f:
    grid = f.read().split()

print("Part 1:", visible(grid))
print("Part 2:", best_view(grid))
