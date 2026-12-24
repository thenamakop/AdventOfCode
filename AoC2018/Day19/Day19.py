# The device from day 16 again, now with six registers and one of them wired to
# the instruction pointer, so programs can jump. Just run the program until the
# pointer walks off the end and read register 0.

OPS = {
    "addr": lambda r, a, b: r[a] + r[b],
    "addi": lambda r, a, b: r[a] + b,
    "mulr": lambda r, a, b: r[a] * r[b],
    "muli": lambda r, a, b: r[a] * b,
    "banr": lambda r, a, b: r[a] & r[b],
    "bani": lambda r, a, b: r[a] & b,
    "borr": lambda r, a, b: r[a] | r[b],
    "bori": lambda r, a, b: r[a] | b,
    "setr": lambda r, a, b: r[a],
    "seti": lambda r, a, b: a,
    "gtir": lambda r, a, b: int(a > r[b]),
    "gtri": lambda r, a, b: int(r[a] > b),
    "gtrr": lambda r, a, b: int(r[a] > r[b]),
    "eqir": lambda r, a, b: int(a == r[b]),
    "eqri": lambda r, a, b: int(r[a] == b),
    "eqrr": lambda r, a, b: int(r[a] == r[b]),
}

def parse(text):
    first, *lines = text.strip().split("\n")
    program = []
    for line in lines:
        name, *args = line.split()
        program.append((OPS[name], *map(int, args)))
    return int(first.split()[1]), program

def run(bound, program):
    r = [0] * 6
    ip = 0
    while 0 <= ip < len(program):
        r[bound] = ip
        op, a, b, c = program[ip]
        r[c] = op(r, a, b)
        ip = r[bound] + 1
    return r[0]

assert run(*parse("""#ip 0
seti 5 0 1
seti 6 0 2
addi 0 1 0
addr 1 2 3
setr 1 0 0
seti 8 0 4
seti 9 0 5""")) == 6

with open("input.txt") as f:
    bound, program = parse(f.read())

print("Part 1:", run(bound, program))
