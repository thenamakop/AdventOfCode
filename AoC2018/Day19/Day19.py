# The device from day 16 again, now with six registers and one of them wired to
# the instruction pointer, so programs can jump. Just run the program until the
# pointer walks off the end and read register 0.
# Part 2 starts register 0 at 1 and would run for days. Reading the program, it
# builds one big number and then adds up all its divisors with two nested
# loops, so let it build the number and do the adding directly.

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

def run(bound, program, start=0, stop=None):
    r = [start, 0, 0, 0, 0, 0]
    ip = 0
    # run until we jump off the end of the program
    while 0 <= ip < len(program) and ip != stop:
        # one register keeps track of which line we are on
        r[bound] = ip
        op, a, b, c = program[ip]
        r[c] = op(r, a, b)
        ip = r[bound] + 1
    return r

assert run(*parse("""#ip 0
seti 5 0 1
seti 6 0 2
addi 0 1 0
addr 1 2 3
setr 1 0 0
seti 8 0 4
seti 9 0 5""")) == [6, 5, 6, 0, 0, 9]

def divisor_sum(n):
    total = 0
    for d in range(1, int(n ** 0.5) + 1):
        # divisors come in pairs, so we only need to check up to the square root
        if n % d == 0:
            total += sum({d, n // d})
    return total

assert divisor_sum(36) == 91

with open("input.txt") as f:
    bound, program = parse(f.read())

part1 = run(bound, program)[0]
print("Part 1:", part1)

# instruction 1 is where the loops begin; by then the number is the biggest
# thing in the registers
assert divisor_sum(max(run(bound, program, stop=1))) == part1
print("Part 2:", divisor_sum(max(run(bound, program, start=1, stop=1))))
