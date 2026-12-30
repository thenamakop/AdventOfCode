# A list of reactions, each turning some chemicals into another in fixed batch
# sizes, and we want the ore needed for one fuel. Start by owing one fuel and
# keep paying off whatever is owed by running its reaction enough whole times.
# Overshooting leaves a negative debt, which is the leftover for later.
# Part 2 asks how much fuel a trillion ore makes. More fuel always costs more,
# so binary search on the amount.

TRILLION = 10 ** 12

def amount(text):
    count, name = text.split()
    return name, int(count)

def parse(text):
    reactions = {}
    for line in text.strip().split("\n"):
        inputs, output = line.split(" => ")
        name, makes = amount(output)
        reactions[name] = makes, [amount(part) for part in inputs.split(", ")]
    return reactions

def ore_for(reactions, fuel):
    owed = {"FUEL": fuel}
    ore = 0
    todo = ["FUEL"]
    while todo:
        name = todo.pop()
        # nothing owed, we have enough spare already
        if owed[name] <= 0:
            continue
        makes, inputs = reactions[name]
        # run the recipe enough whole times; spares are kept for later
        runs = -(-owed[name] // makes)
        owed[name] -= runs * makes
        for chemical, count in inputs:
            if chemical == "ORE":
                ore += runs * count
            else:
                owed[chemical] = owed.get(chemical, 0) + runs * count
                todo.append(chemical)
    return ore

def most_fuel(reactions, ore):
    low = ore // ore_for(reactions, 1)  # affordable even with no leftovers reused
    high = low * 2
    while ore_for(reactions, high) <= ore:
        low, high = high, high * 2
    while high - low > 1:
        # guess halfway, then throw away the half that can't be right
        middle = (low + high) // 2
        if ore_for(reactions, middle) <= ore:
            low = middle
        else:
            high = middle
    return low

small = parse("""10 ORE => 10 A
1 ORE => 1 B
7 A, 1 B => 1 C
7 A, 1 C => 1 D
7 A, 1 D => 1 E
7 A, 1 E => 1 FUEL""")
assert ore_for(small, 1) == 31

mixed = parse("""9 ORE => 2 A
8 ORE => 3 B
7 ORE => 5 C
3 A, 4 B => 1 AB
5 B, 7 C => 1 BC
4 C, 1 A => 1 CA
2 AB, 3 BC, 4 CA => 1 FUEL""")
assert ore_for(mixed, 1) == 165

larger = parse("""157 ORE => 5 NZVS
165 ORE => 6 DCFZ
44 XJWVT, 5 KHKGT, 1 QDVJ, 29 NZVS, 9 GPVTF, 48 HKGWZ => 1 FUEL
12 HKGWZ, 1 GPVTF, 8 PSHF => 9 QDVJ
179 ORE => 7 PSHF
177 ORE => 5 HKGWZ
7 DCFZ, 7 PSHF => 2 XJWVT
165 ORE => 2 GPVTF
3 DCFZ, 7 NZVS, 5 HKGWZ, 10 PSHF => 8 KHKGT""")
assert ore_for(larger, 1) == 13312
assert most_fuel(larger, TRILLION) == 82892753

with open("input.txt") as f:
    reactions = parse(f.read())

print("Part 1:", ore_for(reactions, 1))
print("Part 2:", most_fuel(reactions, TRILLION))
