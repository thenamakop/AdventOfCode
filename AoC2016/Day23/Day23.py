# The day 12 machine plus tgl, which rewrites instructions while running.
# For 12 eggs the nested add-by-one loop takes ages, so spot that loop and do the
# multiplication in one go.

LOOP = "cpy b c,inc a,dec c,jnz c -2,dec d,jnz d -5"
MULTIPLY = [line.split() for line in LOOP.split(",")]

def run(lines, a=0):
    regs = {"a": a, "b": 0, "c": 0, "d": 0}
    code = [line.split() for line in lines]

    def value(x):
        return regs[x] if x in regs else int(x)

    i = 0
    while i < len(code):
        # "a += b * d" written as two nested counting loops, far too slow for 12 eggs
        # skip the slow counting loop and just multiply
        if code[i:i + 6] == MULTIPLY:
            regs["a"] += regs["b"] * regs["d"]
            regs["c"] = regs["d"] = 0
            i += 6
            continue
        op, x, *y = code[i]
        if op == "cpy":
            if y[0] in regs:
                regs[y[0]] = value(x)
        elif op == "inc":
            if x in regs:
                regs[x] += 1
        # counting down, ignored if it has been turned into nonsense
        elif op == "dec":
            if x in regs:
                regs[x] -= 1
        # change another instruction while the program is running
        elif op == "tgl":
            t = i + value(x)
            if 0 <= t < len(code):
                old = code[t][0]
                if len(code[t]) == 2:
                    code[t] = ["dec" if old == "inc" else "inc", *code[t][1:]]
                else:
                    code[t] = ["cpy" if old == "jnz" else "jnz", *code[t][1:]]
        elif value(x):
            i += value(y[0])
            continue
        i += 1
    return regs["a"]

example = ["cpy 2 a", "tgl a", "tgl a", "tgl a", "cpy 1 a", "dec a", "dec a"]
assert run(example) == 3

with open("input.txt") as f:
    lines = f.read().splitlines()

print("Part 1:", run(lines, a=7))
print("Part 2:", run(lines, a=12))
