def run(lines, a=0):
    regs = {"a": a, "b": 0, "c": 0, "d": 0}
    code = [line.split() for line in lines]

    def value(x):
        return regs[x] if x in regs else int(x)

    i = 0
    while i < len(code):
        op, x, *y = code[i]
        if op == "cpy":
            if y[0] in regs:
                regs[y[0]] = value(x)
        elif op == "inc":
            if x in regs:
                regs[x] += 1
        elif op == "dec":
            if x in regs:
                regs[x] -= 1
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
