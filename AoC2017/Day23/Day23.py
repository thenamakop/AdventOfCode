# Part 1 just runs the code and counts the muls. The loops try every d and e
# from 2 up to b - 1, so the count should come out as (b - 2) squared.

def run(code):
    reg = dict.fromkeys("abcdefgh", 0)
    value = lambda x: reg[x] if x.isalpha() else int(x)
    at = muls = 0
    while 0 <= at < len(code):
        op, x, y = code[at].split()
        if op == "set":
            reg[x] = value(y)
        elif op == "sub":
            reg[x] -= value(y)
        elif op == "mul":
            reg[x] *= value(y)
            muls += 1
        elif op == "jnz" and value(x):
            at += value(y)
            continue
        at += 1
    return muls

with open("input.txt") as f:
    code = f.read().strip().split("\n")

first_b = int(code[0].split()[2])
muls = run(code)
assert muls == (first_b - 2) ** 2

print("Part 1:", muls)
