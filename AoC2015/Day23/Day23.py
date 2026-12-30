# A tiny interpreter: keep an instruction pointer, do what each line says, and
# stop when the pointer leaves the program.
# Note that jio means "jump if one", not "jump if odd".
# Part 2 only changes the starting value of a.

def run(program, a=0):
    reg = {"a": a, "b": 0}
    i = 0
    while 0 <= i < len(program):
        # read the instruction and decide which line to go to next
        op, x, *rest = program[i].replace(",", "").split()
        step = 1
        # halve, triple or add one to a register; the rest are jumps
        if op == "hlf":
            reg[x] //= 2
        elif op == "tpl":
            reg[x] *= 3
        elif op == "inc":
            reg[x] += 1
        elif op == "jmp":
            step = int(x)
        elif op == "jie" and reg[x] % 2 == 0:
            step = int(rest[0])
        elif op == "jio" and reg[x] == 1:
            step = int(rest[0])
        i += step
    return reg

assert run(["inc a", "jio a, +2", "tpl a", "inc a"])["a"] == 2

with open("input.txt") as f:
    program = f.read().splitlines()

print("Part 1:", run(program)["b"])
print("Part 2:", run(program, a=1)["b"])
