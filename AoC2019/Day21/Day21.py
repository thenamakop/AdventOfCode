# Program a jumping droid to cross a hull full of holes. It sees the ground a few
# tiles ahead and a jump lands four tiles on, so jump when there is a hole among
# the next three and ground at D where we land. Part 2 sees up to nine tiles, so
# also ask that after landing we can step (E) or jump again straight away (H).

from collections import defaultdict
from itertools import product

WALK = """NOT A J
NOT B T
OR T J
NOT C T
OR T J
AND D J"""

RUN = WALK + """
NOT E T
NOT T T
OR H T
AND T J"""

def run(program, inputs):
    mem = defaultdict(int, enumerate(program))
    inputs = iter(inputs)
    at = base = 0
    # the mini computer: the last two digits of each instruction say what to do
    while (op := mem[at] % 100) != 99:
        # work out which memory slot a value lives in
        def where(n):
            mode = mem[at] // 10 ** (n + 1) % 10
            if mode == 1:
                return at + n
            return mem[at + n] + (base if mode == 2 else 0)

        def read(n):
            return mem[where(n)]

        if op == 3:
            mem[where(1)] = next(inputs)
            at += 2
        elif op == 4:
            value = read(1)
            at += 2
            yield value
        elif op in (5, 6):
            at = read(2) if (read(1) != 0) == (op == 5) else at + 3
        elif op == 9:
            base += read(1)
            at += 2
        else:
            # everything else takes two values: add, multiply or compare
            a, b = read(1), read(2)
            if op == 1:
                result = a + b
            elif op == 2:
                result = a * b
            elif op == 7:
                result = int(a < b)
            else:
                assert op == 8
                result = int(a == b)
            mem[where(3)] = result
            at += 4

def jumps(script, ground):
    # a to i are what the droid sees ahead; T and J start off false
    values = dict(zip("ABCDEFGHI", ground), T=False, J=False)
    for line in script.split("\n"):
        op, x, y = line.split()
        if op == "NOT":
            values[y] = not values[x]
        elif op == "AND":
            values[y] = values[x] and values[y]
        else:
            values[y] = values[x] or values[y]
    return values["J"]

def damage(program, script, start):
    # send our instructions to the droid as typed text
    typed = f"{script}\n{start}\n"
    output = list(run(program, map(ord, typed)))
    if output[-1] < 128:
        print("".join(map(chr, output)))
        raise SystemExit("the droid fell")
    return output[-1]

# the example script jumps a three wide hole with ground after it
gap = "NOT A J\nNOT B T\nAND T J\nNOT C T\nAND T J\nAND D J"
for a, b, c, d in product([False, True], repeat=4):
    assert jumps(gap, [a, b, c, d]) == (d and not (a or b or c))

for ground in product([False, True], repeat=9):
    a, b, c, d, e, f, g, h, i = ground
    hole = not (a and b and c)
    assert jumps(WALK, ground) == (hole and d)
    assert jumps(RUN, ground) == (hole and d and (e or h))

with open("input.txt") as f:
    program = [int(x) for x in f.read().split(",")]

print("Part 1:", damage(program, WALK, "WALK"))
print("Part 2:", damage(program, RUN, "RUN"))
