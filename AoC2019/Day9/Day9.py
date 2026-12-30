# The finished Intcode computer: operands can also count from a movable base,
# opcode 9 moves that base, and memory carries on past the program filled with
# zeros. Keeping memory in a defaultdict covers the last part for free, and
# Python numbers are already as big as they need to be.
# Part 1 feeds the program 1, part 2 feeds it 2, and each prints one number.

from collections import defaultdict

def run(program, value=0):
    mem = defaultdict(int, enumerate(program))
    at = base = 0
    printed = []
    # the mini computer: the last two digits of each instruction say what to do
    while (op := mem[at] % 100) != 99:
        # work out which memory slot this instruction is talking about
        def where(n):
            mode = mem[at] // 10 ** (n + 1) % 10
            if mode == 1:
                return at + n
            return mem[at + n] + (base if mode == 2 else 0)

        def read(n):
            return mem[where(n)]

        if op == 3:
            mem[where(1)] = value
            at += 2
        elif op == 4:
            printed.append(read(1))
            at += 2
        elif op in (5, 6):
            at = read(2) if (read(1) != 0) == (op == 5) else at + 3
        # move the starting point for "relative" addresses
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
    return printed

quine = [109,1,204,-1,1001,100,1,100,1008,100,16,101,1006,101,0,99]
assert run(quine) == quine
assert len(str(run([1102,34915192,34915192,7,4,7,99,0])[0])) == 16
assert run([104,1125899906842624,99]) == [1125899906842624]

with open("input.txt") as f:
    program = [int(x) for x in f.read().split(",")]

# anything printed besides the keycode names a broken opcode
[keycode] = run(program, 1)
[spot] = run(program, 2)
print("Part 1:", keycode)
print("Part 2:", spot)
