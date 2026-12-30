# A row of pots where each plant lives or dies each generation depending on
# itself and two neighbours on either side. Keep the set of pot numbers with
# plants, apply the rules, and add up the numbers after 20 generations.
# Part 2 asks for fifty billion. The pattern settles into one shape that just
# slides along, so run until the shape repeats and work out the rest.

def parse(text):
    lines = text.split("\n")
    state = lines[0].split()[-1]
    plants = {i for i, pot in enumerate(state) if pot == "#"}
    rules = {line[:5] for line in lines if line.endswith("=> #")}
    return plants, rules

def step(plants, rules):
    return {
        i for i in range(min(plants) - 2, max(plants) + 3)
        # a pot has a plant if its five-pot neighbourhood is on the list
        if "".join("#" if j in plants else "." for j in range(i - 2, i + 3)) in rules
    }

def total_after(plants, rules, generations):
    for _ in range(generations):
        plants = step(plants, rules)
    return sum(plants)

def shape(plants):
    first = min(plants)
    return {i - first for i in plants}

# only handles a shape that repeats every single generation
def total_far(plants, rules, generations):
    for done in range(1, generations + 1):
        after = step(plants, rules)
        # same picture as last time, only shifted: jump to the end
        if shape(after) == shape(plants):
            # how far the pattern shifts each generation
            slide = min(after) - min(plants)
            return sum(after) + slide * len(after) * (generations - done)
        plants = after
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
assert total_far(*example, 500) == total_after(*example, 500)

with open("input.txt") as f:
    plants, rules = parse(f.read())

assert total_far(plants, rules, 1000) == total_after(plants, rules, 1000)

print("Part 1:", total_after(plants, rules, 20))
print("Part 2:", total_far(plants, rules, 50_000_000_000))
