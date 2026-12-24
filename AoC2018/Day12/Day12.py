# A row of pots where each plant lives or dies each generation depending on
# itself and two neighbours on either side. Keep the set of pot numbers with
# plants, apply the rules, and add up the numbers after 20 generations.

def parse(text):
    lines = text.split("\n")
    state = lines[0].split()[-1]
    plants = {i for i, pot in enumerate(state) if pot == "#"}
    rules = {line[:5] for line in lines if line.endswith("=> #")}
    return plants, rules

def step(plants, rules):
    return {
        i for i in range(min(plants) - 2, max(plants) + 3)
        if "".join("#" if j in plants else "." for j in range(i - 2, i + 3)) in rules
    }

def total_after(plants, rules, generations):
    for _ in range(generations):
        plants = step(plants, rules)
    return sum(plants)

example = parse("""initial state: #..#.#..##......###...###

...## => #
..#.. => #
.#... => #
.#.#. => #
.#.## => #
.##.. => #
.#### => #
#.#.# => #
#.### => #
##.#. => #
##.## => #
###.. => #
###.# => #
####. => #""")
assert total_after(*example, 20) == 325

with open("input.txt") as f:
    plants, rules = parse(f.read())

print("Part 1:", total_after(plants, rules, 20))
