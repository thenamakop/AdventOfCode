# A program on the day 19 device that only stops when one of its numbers equals
# register 0, and we pick register 0. Read by hand it is a little hash: mix the
# bytes of a number into another one, then compare that with register 0. So the
# quickest halt is the first number it ever compares, worked out here directly.
# The page has no example, so the real program is run as a check.
# Part 2 wants the halt that takes longest. The numbers start repeating in the
# end, so it is the last new one before the first repeat.

def values(program):
    seed = program[7][1]
    mult = program[11][2]
    last = 0
    while True:
        # blend the number one byte at a time, as the program does
        rest = last | 65536
        last = seed
        while rest:
            last = (((last + (rest & 255)) & 0xFFFFFF) * mult) & 0xFFFFFF
            rest //= 256
        yield last

def last_new(numbers):
    seen = set()
    for n in numbers:
        # the numbers have started repeating
        if n in seen:
            return last
        seen.add(n)
        last = n

# the real thing, giving each number it compares against register 0
def compares(bound, program):
    ops = {
        "addr": lambda r, a, b: r[a] + r[b],
        "addi": lambda r, a, b: r[a] + b,
        "muli": lambda r, a, b: r[a] * b,
        "bani": lambda r, a, b: r[a] & b,
        "bori": lambda r, a, b: r[a] | b,
        "setr": lambda r, a, b: r[a],
        "seti": lambda r, a, b: a,
        "gtir": lambda r, a, b: int(a > r[b]),
        "gtrr": lambda r, a, b: int(r[a] > r[b]),
        "eqri": lambda r, a, b: int(r[a] == b),
        "eqrr": lambda r, a, b: int(r[a] == r[b]),
    }
    r = [0] * 6
    ip = 0
    while True:
        name, a, b, c = program[ip]
        if name == "eqrr" and b == 0:
            yield r[a]
        r[bound] = ip
        r[c] = ops[name](r, a, b)
        ip = r[bound] + 1

with open("input.txt") as f:
    first, *lines = f.read().strip().split("\n")

bound = int(first.split()[1])
program = []
for line in lines:
    name, *args = line.split()
    program.append((name, *map(int, args)))

part1 = next(values(program))
for mine, real, _ in zip(values(program), compares(bound, program), range(3)):
    assert mine == real
print("Part 1:", part1)

assert last_new([5, 7, 9, 7]) == 9
print("Part 2:", last_new(values(program)))
