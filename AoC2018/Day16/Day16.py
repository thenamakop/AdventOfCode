# A tiny computer with 16 operations, but we don't know which number means
# which. Each sample shows the registers before and after one instruction, so
# try every operation on it and count the ones that give the same result. Part 1
# wants the number of samples that fit three or more.
# For part 2 each sample narrows down what its number can mean. Whenever a
# number has one option left, cross that name off the others, then run the
# test program.

import re
from operator import add, mul, and_, or_, gt, eq

def operations():
    ops = {}
    for name, f in [("add", add), ("mul", mul), ("ban", and_), ("bor", or_)]:
        ops[name + "r"] = lambda r, a, b, f=f: f(r[a], r[b])
        ops[name + "i"] = lambda r, a, b, f=f: f(r[a], b)
    ops["setr"] = lambda r, a, b: r[a]
    ops["seti"] = lambda r, a, b: a
    for name, f in [("gt", gt), ("eq", eq)]:
        ops[name + "ir"] = lambda r, a, b, f=f: int(f(a, r[b]))
        ops[name + "ri"] = lambda r, a, b, f=f: int(f(r[a], b))
        ops[name + "rr"] = lambda r, a, b, f=f: int(f(r[a], r[b]))
    return ops

OPS = operations()

def run(name, registers, a, b, c):
    result = list(registers)
    result[c] = OPS[name](registers, a, b)
    return result

def matching(before, instruction, after):
    return {name for name in OPS if run(name, before, *instruction[1:]) == after}

def numbers(line):
    return [int(n) for n in re.findall(r"\d+", line)]

assert len(OPS) == 16
assert matching([3, 2, 1, 1], [9, 2, 1, 2], [3, 2, 2, 1]) == {"mulr", "addi", "seti"}

with open("input.txt") as f:
    first, second = f.read().split("\n\n\n\n")

samples = [[numbers(line) for line in block.split("\n")] for block in first.split("\n\n")]

print("Part 1:", sum(len(matching(*sample)) >= 3 for sample in samples))

options = {code: set(OPS) for code in range(16)}
for before, instruction, after in samples:
    # keep only the actions that explain every example of this number
    options[instruction[0]] &= matching(before, instruction, after)

codes = {}
while len(codes) < 16:
    # find a number with only one possible meaning left
    code = next(c for c in options if c not in codes and len(options[c]) == 1)
    codes[code] = name = options[code].pop()
    for others in options.values():
        others.discard(name)

registers = [0, 0, 0, 0]
for line in second.strip().split("\n"):
    code, a, b, c = numbers(line)
    registers = run(codes[code], registers, a, b, c)
print("Part 2:", registers[0])
