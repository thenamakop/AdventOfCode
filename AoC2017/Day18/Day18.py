# A tiny interpreter: registers in a dict, one branch per instruction. Part 1
# remembers the last sound and stops at the first rcv that actually fires.

from collections import defaultdict

def recovered(code):
    reg = defaultdict(int)
    value = lambda x: reg[x] if x.isalpha() else int(x)
    at = last = 0
    while 0 <= at < len(code):
        op, x, *y = code[at].split()
        if op == "snd":
            last = value(x)
        elif op == "set":
            reg[x] = value(y[0])
        elif op == "add":
            reg[x] += value(y[0])
        elif op == "mul":
            reg[x] *= value(y[0])
        elif op == "mod":
            reg[x] %= value(y[0])
        elif op == "rcv" and value(x):
            return last
        elif op == "jgz" and value(x) > 0:
            at += value(y[0])
            continue
        at += 1

example = """set a 1
add a 2
mul a a
mod a 5
snd a
set a 0
rcv a
jgz a -1
set a 1
jgz a -2"""
assert recovered(example.split("\n")) == 4

with open("input.txt") as f:
    code = f.read().strip().split("\n")

print("Part 1:", recovered(code))
