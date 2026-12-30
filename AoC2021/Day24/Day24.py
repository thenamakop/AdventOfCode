# A tiny computer with four variables runs a long program that checks a 14 digit
# number (digits 1 to 9); the number is valid if z ends at 0. Find the largest.
# Far too many numbers to try, so read the program. It is the same 18 lines 14
# times with three values changed, and it treats z as a stack in base 26:
#   "div z 1" blocks push (digit + an offset),
#   "div z 26" blocks pop, and z only stays small if this digit equals the
#   popped value plus the number on the "add x" line.
# So the digits come in pairs a fixed distance apart. Make each pair as big as
# it can be, then run the program on the answer to check it.
# Part 2 wants the smallest instead: the same pairs, each as small as it can be.

def run(program, inputs):
    store = {"w": 0, "x": 0, "y": 0, "z": 0}
    inputs = iter(inputs)
    # carry out the instructions one at a time
    for line in program:
        op, a, *b = line.split()
        if op == "inp":
            store[a] = next(inputs)
            continue
        value = store[b[0]] if b[0] in store else int(b[0])
        if op == "add":
            store[a] += value
        elif op == "mul":
            store[a] *= value
        elif op == "div":
            # rounds towards zero, which // does not for negative numbers
            sign = -1 if (store[a] < 0) != (value < 0) else 1
            store[a] = sign * (abs(store[a]) // abs(value))
        elif op == "mod":
            store[a] %= value
        else:
            store[a] = int(store[a] == value)
    return store

def pairs(program):
    # (i, j, gap) meaning digit j must be digit i + gap
    stack = []
    for i in range(14):
        block = program[i * 18:i * 18 + 18]
        pops, add_x, add_y = (int(block[n].split()[-1]) for n in (4, 5, 15))
        # save this digit for later, or match it with the saved one
        if pops == 1:
            stack.append((i, add_y))
        else:
            first, offset = stack.pop()
            yield first, i, offset + add_x

def largest(program):
    digits = [0] * 14
    for i, j, gap in pairs(program):
        # make the first digit of the pair as big as the gap allows
        digits[i] = min(9, 9 - gap)
        digits[j] = digits[i] + gap
    return digits

def smallest(program):
    digits = [0] * 14
    for i, j, gap in pairs(program):
        # make the first digit of the pair as small as the gap allows
        digits[i] = max(1, 1 - gap)
        digits[j] = digits[i] + gap
    return digits

def check(program, digits):
    assert all(1 <= d <= 9 for d in digits)
    assert run(program, digits)["z"] == 0
    return "".join(map(str, digits))

assert run(["inp x", "mul x -1"], [7])["x"] == -7
three = ["inp z", "inp x", "mul z 3", "eql z x"]
assert run(three, [2, 6])["z"] == 1 and run(three, [2, 7])["z"] == 0
binary = """inp w
add z w
mod z 2
div w 2
add y w
mod y 2
div w 2
add x w
mod x 2
div w 2
mod w 2""".split("\n")
assert run(binary, [13]) == {"w": 1, "x": 1, "y": 0, "z": 1}

with open("input.txt") as f:
    program = f.read().strip().split("\n")

print("Part 1:", check(program, largest(program)))
print("Part 2:", check(program, smallest(program)))
