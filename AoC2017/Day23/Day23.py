# An assembly program to run and then understand. Part 1 just runs it and
# counts the muls; its loops try every d and e from 2 up to b - 1, so the count
# should be (b - 2) squared.
# Part 2 would never finish if run. Reading the code shows h counts the
# composite numbers from b to c in steps of 17, so count those directly.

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
    return muls, reg["h"]

with open("input.txt") as f:
    code = f.read().strip().split("\n")

first_b = int(code[0].split()[2])
muls, _ = run(code)
assert muls == (first_b - 2) ** 2

# the inner loops really are a "is b composite" test
assert run(["set b 9"] + code[1:])[1] == 1
assert run(["set b 7"] + code[1:])[1] == 0

def composites(low, high, step):
    # count the numbers that something else divides into
    return sum(any(n % d == 0 for d in range(2, int(n ** 0.5) + 1))
               for n in range(low, high + 1, step))

number = lambda line: int(code[line].split()[2])
# read the start, end and step straight from the program
low = first_b * number(4) - number(5)
high = low - number(7)

print("Part 1:", muls)
print("Part 2:", composites(low, high, -number(30)))
