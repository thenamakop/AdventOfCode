with open("input.txt") as f:
    lines = f.read().strip().splitlines()

wires = {}
for line in lines:
    expr, name = line.split(" -> ")
    wires[name] = expr.split()


def run(wires):
    cache = {}

    def signal(x):
        if x.isdigit():
            return int(x)
        if x not in cache:
            cache[x] = evaluate(wires[x])
        return cache[x]

    def evaluate(parts):
        if len(parts) == 1:
            return signal(parts[0])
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
