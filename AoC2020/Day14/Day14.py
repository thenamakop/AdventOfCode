# A program writes numbers to memory through a 36 bit mask; sum what is left.
# Part 1 masks the value: ones and zeros overwrite bits, X keeps them. Part 2
# masks the address instead, and each X means both 0 and 1, so one write lands on
# many addresses. A dict holds only the addresses actually written.

def values(program):
    memory = {}
    for line in program:
        target, value = line.split(" = ")
        if target == "mask":
            # one number for the bits to switch on, one for the bits to keep
            ones = int(value.replace("X", "0"), 2)
            keep = int(value.replace("1", "0").replace("X", "1"), 2)
        else:
            # force some bits to 1 or 0, leave the X ones alone
            memory[int(target[4:-1])] = int(value) & keep | ones
    return sum(memory.values())

def addresses(program):
    memory = {}
    for line in program:
        target, value = line.split(" = ")
        if target == "mask":
            mask = value
            continue
        base = int(target[4:-1]) | int(mask.replace("X", "0"), 2)
        spots = [base]
        for bit, mark in enumerate(reversed(mask)):
            # each X doubles the number of addresses: one with 0, one with 1
            if mark == "X":
                spots = [s & ~(1 << bit) for s in spots] + [s | 1 << bit for s in spots]
        for spot in spots:
            memory[spot] = int(value)
    return sum(memory.values())

first = [
    "mask = XXXXXXXXXXXXXXXXXXXXXXXXXXXXX1XXXX0X",
    "mem[8] = 11",
    "mem[7] = 101",
    "mem[8] = 0",
]
second = [
    "mask = 000000000000000000000000000000X1001X",
    "mem[42] = 100",
    "mask = 00000000000000000000000000000000X0XX",
    "mem[26] = 1",
]
assert values(first) == 165
assert addresses(second) == 208

with open("input.txt") as f:
    program = f.read().splitlines()

print("Part 1:", values(program))
print("Part 2:", addresses(program))
