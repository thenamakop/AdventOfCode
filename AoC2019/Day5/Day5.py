# The day 2 computer grows input and output, and each operand can now be either a
# position or a plain value, picked by the hundreds and up digits of the opcode.
# Feed it 1 and the last thing it prints is the answer.
# Part 2 adds two jumps and two comparisons, and feeds it 5 instead.

def run(program, value):
    mem = list(program)
    at = 0
    printed = []
    # the mini computer: the last two digits of each instruction say what to do
    while (op := mem[at] % 100) != 99:
        # fetch a value: either the number itself, or whatever sits at that address
        def read(n):
            x = mem[at + n]
            return x if mem[at] // 10 ** (n + 1) % 10 else mem[x]

        # 3 takes in a number, 4 prints one out
        if op == 3:
            mem[mem[at + 1]] = value
            at += 2
        elif op == 4:
            printed.append(read(1))
            at += 2
        # 5 and 6 jump to another line if a value is, or isn't, zero
        elif op in (5, 6):
            at = read(2) if (read(1) != 0) == (op == 5) else at + 3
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
            mem[mem[at + 3]] = result
            at += 4
    return printed

assert run([3, 0, 4, 0, 99], 42) == [42]
assert run([1002, 4, 3, 4, 33], 0) == []

# says 999, 1000 or 1001 for an input below, equal to or above 8
compare = [3,21,1008,21,8,20,1005,20,22,107,8,21,20,1006,20,31,1106,0,36,98,0,0,
           1002,21,125,20,4,20,1105,1,46,104,999,1105,1,46,1101,1000,1,20,4,20,
           1105,1,46,98,99]
assert [run(compare, n) for n in (7, 8, 9)] == [[999], [1000], [1001]]

with open("input.txt") as f:
    program = [int(x) for x in f.read().split(",")]

# all outputs but the last are self tests and should be zero
*checks, code = run(program, 1)
assert not any(checks)
print("Part 1:", code)
print("Part 2:", run(program, 5)[-1])
