# A first little computer: a list of numbers where opcode 1 adds, 2 multiplies
# and 99 stops, with the operands given as positions in that same list. Run it
# on a copy, with 12 and 2 poked into slots 1 and 2.
# Part 2 asks which pair of pokes leaves 19690720 behind. Both are under 100, so
# just try all ten thousand.

def run(program):
    mem = list(program)
    at = 0
    # follow instructions, four numbers at a time, until told to stop
    while mem[at] != 99:
        op, a, b, c = mem[at:at + 4]
        assert op in (1, 2)
        mem[c] = mem[a] + mem[b] if op == 1 else mem[a] * mem[b]
        at += 4
    return mem

def output(program, noun, verb):
    # put our two chosen numbers into slots 1 and 2, then run
    return run([program[0], noun, verb] + program[3:])[0]

def find(program, target):
    for noun in range(100):
        for verb in range(100):
            if output(program, noun, verb) == target:
                return 100 * noun + verb

assert run([1, 9, 10, 3, 2, 3, 11, 0, 99, 30, 40, 50])[0] == 3500
assert run([2, 4, 4, 5, 99, 0])[5] == 9801
assert run([1, 1, 1, 4, 99, 5, 6, 0, 99])[0] == 30

with open("input.txt") as f:
    program = [int(x) for x in f.read().split(",")]

print("Part 1:", output(program, 12, 2))
print("Part 2:", find(program, 19690720))
