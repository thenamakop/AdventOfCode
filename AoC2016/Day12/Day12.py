# A tiny interpreter for the four instructions: run until the pointer falls off
# the end. Part 2 only changes the starting value of register c.

def run(lines, c=0):
    regs = {"a": 0, "b": 0, "c": c, "d": 0}
    code = [line.split() for line in lines]

    def value(x):
        return regs[x] if x in regs else int(x)

    i = 0
    # follow the instructions until we run past the last one
    while i < len(code):
        op, x, *y = code[i]
        # copy, add one, subtract one, or jump if not zero
        if op == "cpy":
            regs[y[0]] = value(x)
        elif op == "inc":
            regs[x] += 1
        elif op == "dec":
            regs[x] -= 1
        elif value(x):
            i += int(y[0])
            continue
        i += 1
    return regs["a"]

example = ["cpy 41 a", "inc a", "inc a", "dec a", "jnz a 2", "dec a"]
assert run(example) == 42

with open("input.txt") as f:
    lines = f.read().splitlines()

print("Part 1:", run(lines))
print("Part 2:", run(lines, c=1))
