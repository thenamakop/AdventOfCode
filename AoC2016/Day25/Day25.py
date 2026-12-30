# The program prints the binary digits of a plus a fixed number, lowest first,
# forever. No need to work that number out: try a = 1, 2, 3... and take the first
# whose output keeps going 0, 1, 0, 1.

from itertools import count, islice

# same machine as days 12 and 23, but it hands out whatever "out" sends
def signal(lines, a):
    # a is the number we are testing
    regs = {"a": a, "b": 0, "c": 0, "d": 0}
    code = [line.split() for line in lines]

    def value(x):
        return regs[x] if x in regs else int(x)

    i = 0
    while i < len(code):
        op, x, *y = code[i]
        if op == "cpy":
            regs[y[0]] = value(x)
        elif op == "inc":
            regs[x] += 1
        elif op == "dec":
            regs[x] -= 1
        # send one digit out and wait until the next is asked for
        elif op == "out":
            yield value(x)
        elif value(x):
            i += value(y[0])
            continue
        i += 1

# the program repeats every 12 bits or so, 40 matching ones is plenty
def is_clock(bits):
    return list(islice(bits, 40)) == [0, 1] * 20

# no example in the puzzle, so check the checker
assert is_clock(signal(["out 0", "out 1", "jnz 1 -2"], 0))
assert not is_clock(signal(["out 0", "out 0", "jnz 1 -2"], 0))

with open("input.txt") as f:
    lines = f.read().splitlines()

print("Part 1:", next(a for a in count(1) if is_clock(signal(lines, a))))
