# A picture grows by swapping small squares for bigger ones from a rule book.
# Store every rotation and flip of each pattern up front, then each round is
# cut, look up and glue back.
# Part 2 is the same for 18 rounds, still quick enough.

def parse(text):
    rules = {}
    for line in text.strip().split("\n"):
        small, big = line.split(" => ")
        square = tuple(small.split("/"))
        for _ in range(4):
            # turn the pattern a quarter, and also keep its mirror image
            square = tuple("".join(col) for col in zip(*square[::-1]))
            rules[square] = rules[square[::-1]] = big.split("/")
    return rules

def pixels_on(rules, rounds):
    grid = [".#.", "..#", "###"]
    for _ in range(rounds):
        # cut into 2x2 pieces if we can, otherwise 3x3
        n = 2 if len(grid) % 2 == 0 else 3
        bigger = []
        for top in range(0, len(grid), n):
            blocks = [rules[tuple(row[left:left + n] for row in grid[top:top + n])]
                      for left in range(0, len(grid), n)]
            # glue the new pieces back side by side
            bigger += ["".join(parts) for parts in zip(*blocks)]
        grid = bigger
    return sum(row.count("#") for row in grid)

example = parse("../.# => ##./#../...\n.#./..#/### => #..#/..../..../#..#")
assert pixels_on(example, 2) == 12

with open("input.txt") as f:
    rules = parse(f.read())

print("Part 1:", pixels_on(rules, 5))
print("Part 2:", pixels_on(rules, 18))
