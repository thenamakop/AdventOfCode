# Store every rotation and flip of each rule's pattern up front, so growing the
# picture is just cutting it into blocks, looking each one up and gluing the
# results back together row by row.
# Part 2 is the same thing for 18 rounds, which is still quick enough.

def parse(text):
    rules = {}
    for line in text.strip().split("\n"):
        small, big = line.split(" => ")
        square = tuple(small.split("/"))
        for _ in range(4):
            square = tuple("".join(col) for col in zip(*square[::-1]))
            rules[square] = rules[square[::-1]] = big.split("/")
    return rules

def pixels_on(rules, rounds):
    grid = [".#.", "..#", "###"]
    for _ in range(rounds):
        n = 2 if len(grid) % 2 == 0 else 3
        bigger = []
        for top in range(0, len(grid), n):
            blocks = [rules[tuple(row[left:left + n] for row in grid[top:top + n])]
                      for left in range(0, len(grid), n)]
            bigger += ["".join(parts) for parts in zip(*blocks)]
        grid = bigger
    return sum(row.count("#") for row in grid)

example = parse("../.# => ##./#../...\n.#./..#/### => #..#/..../..../#..#")
assert pixels_on(example, 2) == 12

with open("input.txt") as f:
    rules = parse(f.read())

print("Part 1:", pixels_on(rules, 5))
print("Part 2:", pixels_on(rules, 18))
