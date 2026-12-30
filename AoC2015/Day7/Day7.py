# Each wire is defined once, in terms of other wires, so this is a dependency
# tree. Ask for "a" and recurse down to the plain numbers.
# Without a cache the same wires get recomputed an enormous number of times.
# Signals are 16 bit, hence the & 0xFFFF after NOT and LSHIFT.
# Part 2: feed the answer into b and solve again with a fresh cache.

with open("input.txt") as f:
    lines = f.read().strip().splitlines()

wires = {}
for line in lines:
    expr, name = line.split(" -> ")
    wires[name] = expr.split()


def run(wires):
    cache = {}

    def signal(x):
        # a plain number is already the answer
        if x.isdigit():
            return int(x)
        # work each wire out only once and remember it
        if x not in cache:
            cache[x] = evaluate(wires[x])
        return cache[x]

    def evaluate(parts):
        # the wire is just fed by a number or another wire
        if len(parts) == 1:
            return signal(parts[0])
        # only one two-word form exists: NOT, which flips all the bits
        if len(parts) == 2:
            return ~signal(parts[1]) & 0xFFFF
        a, op, b = parts
        a, b = signal(a), signal(b)
        if op == "AND":
            return a & b
        if op == "OR":
            return a | b
        if op == "LSHIFT":
            return a << b & 0xFFFF
        return a >> b

    return signal


a = run(wires)("a")
print("Part 1:", a)

# run() starts with an empty cache, so every other wire gets recomputed
wires["b"] = [str(a)]
print("Part 2:", run(wires)("a"))
